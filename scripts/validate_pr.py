"""Validate contributor PRs using GitHub metadata and immutable Git objects."""

import base64
import json
import os
import re
import sys
from pathlib import Path, PurePosixPath
from urllib.error import HTTPError, URLError
from urllib.parse import quote
from urllib.request import HTTPRedirectHandler, Request, build_opener


ISSUE_LINE = re.compile(r"[ \t]*Issue[ \t]*:[ \t]*#[ \t]*([1-9][0-9]*)[ \t]*")
TASK_ID = r"(0[1-9]|1[0-5])"
TASK_NUMBER = re.compile(rf"Task {TASK_ID}")
ISSUE_TITLE = re.compile(rf"^\[Task {TASK_ID}\](?:\s|$)")
ROLL_NUMBER = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]*")
REPO_URL = re.compile(
    r"https://github\.com/([A-Za-z0-9-]+)/([A-Za-z0-9_.-]+)/?", re.IGNORECASE
)
NO_CODE = re.compile(
    r"(?:n/a|not applicable)(?:\s*[–—-]\s*.+)?\.?", re.IGNORECASE
)
PLACEHOLDER = re.compile(
    r"(?:[-_\s?.]+|xxx+|tbd|todo|placeholder|replace me|none|null|example(?: name)?|"
    r"your (?:actual |official |full )?(?:name|college(?: name)?|(?:college )?roll number|"
    r"task number|report|(?:github )?repository(?: url)?))",
    re.IGNORECASE,
)
FIELDS = (
    "Name",
    "College Name",
    "College Roll Number",
    "Task Number",
    "Implementation Repository",
)
PR_FIELDS = FIELDS + ("Submitted Report",)
REPORT_FIELDS = FIELDS + ("GitHub Issue",)
FIELD_LINE = re.compile(
    rf"^ {{0,3}}(?:[-+*][ \t]+)?(?:\*\*)?({'|'.join(PR_FIELDS + ('GitHub Issue',))})"
    r"(?:\*\*)?:[ \t]*(?:\*\*)?[ \t]*(.*)$",
    re.IGNORECASE,
)
HTML_COMMENT = re.compile(r"<!--[\s\S]*?(?:-->|\Z)")
FENCE = re.compile(r"^ {0,3}(\x60{3,}|~{3,})(.*)$")

LOCAL_DATA_DIRECTORIES = {
    "ncert_rag_data",
    "raw_pdfs",
    "textbooks",
    "raw_textbooks",
    "textbook_downloads",
    "dataset_downloads",
    "extracted_text",
    "textbook_dumps",
}
DUMP_FILENAME = re.compile(
    r"(?:^|[\s_.-])(?:full[\s_-]?textbooks?|textbook[\s_-]?dumps?|"
    r"extracted[\s_-]?text|ncert[\s_-](?:full[\s_-])?text)(?:[\s_.-]|$)",
    re.IGNORECASE,
)
LARGE_FILE_BYTES = 5 * 1024 * 1024
MAX_CHANGED_FILES = 3000


class CheckUnavailable(Exception):
    """The check could not collect enough GitHub data to pass."""


class ApiError(CheckUnavailable):
    def __init__(self, status, route):
        self.status = status
        super().__init__(f"GitHub returned HTTP {status} for {route}.")


class NoRedirects(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        # Keep the installation token on the configured GitHub API origin.
        return None


class GitHubApi:
    def __init__(self, api_url, token, repository):
        self.api_url = api_url.rstrip("/")
        self.base = "/repos/" + quote(repository, safe="/")
        self.token = token
        self.opener = build_opener(NoRedirects())

    def get(self, route):
        request = Request(
            self.api_url + route,
            headers={
                "Accept": "application/vnd.github+json",
                "Authorization": "Bearer " + self.token,
                "X-GitHub-Api-Version": "2022-11-28",
            },
        )
        try:
            with self.opener.open(request, timeout=20) as response:
                return json.load(response)
        except HTTPError as error:
            raise ApiError(error.code, route) from error
        except (URLError, TimeoutError, ValueError) as error:
            raise CheckUnavailable(f"Could not read GitHub data for {route}.") from error

    def issue(self, number):
        try:
            return self.get(f"{self.base}/issues/{number}")
        except ApiError as error:
            if error.status == 404:
                return None
            raise

    def head_tree(self, pr):
        head = pr["head"]
        commit_route = f"/git/commits/{head['sha']}"
        repo = self.base
        try:
            commit = self.get(repo + commit_route)
        except ApiError as error:
            fork = head.get("repo")
            if error.status != 404 or not fork:
                raise
            repo = "/repos/" + quote(fork["full_name"], safe="/")
            if repo.casefold() == self.base.casefold():
                raise
            commit = self.get(repo + commit_route)

        tree = self.get(f"{repo}/git/trees/{commit['tree']['sha']}?recursive=1")
        if tree["truncated"]:
            raise CheckUnavailable("GitHub truncated the PR tree. Ask a maintainer to review it.")
        return repo, {item["path"]: item for item in tree["tree"]}

    def report(self, repo, sha):
        blob = self.get(f"{repo}/git/blobs/{sha}")
        try:
            if blob["encoding"] != "base64":
                raise ValueError("unexpected encoding")
            encoded = "".join(blob["content"].split())
            content = base64.b64decode(encoded, validate=True).decode("utf-8-sig")
            if "\0" in content:
                raise ValueError("binary content")
            return content
        except ValueError as error:
            raise CheckUnavailable("Save the report as a UTF-8 Markdown file.") from error


def visible_lines(markdown):
    """Skip template hints and fenced examples when checking a submission."""
    fence = None
    for line in HTML_COMMENT.sub("", markdown).splitlines():
        marker = FENCE.fullmatch(line)
        if fence is not None:
            if marker and marker[1].startswith(fence) and not marker[2].strip():
                fence = None
            continue
        if marker:
            fence = marker[1]
            continue
        yield line


def metadata(markdown, fields, source, errors):
    labels = {name.casefold(): name for name in fields}
    found = {name: [] for name in fields}
    for line in visible_lines(markdown):
        entry = FIELD_LINE.fullmatch(line)
        if entry and (name := labels.get(entry[1].casefold())):
            found[name].append(entry[2].strip(" \t\x60*"))

    values = {}
    for name, entries in found.items():
        if len(entries) > 1:
            errors.append(f"{source}: keep exactly one '{name}' field.")
            continue
        value = entries[0] if entries else ""
        placeholder = (
            not value
            or PLACEHOLDER.fullmatch(value.removeprefix("[").removesuffix("]"))
            or (value.startswith("<") and not value.startswith("<https://"))
            or (name != "Implementation Repository" and NO_CODE.fullmatch(value))
        )
        if placeholder:
            errors.append(f"{source}: fill in '{name}' with your submission details.")
        else:
            values[name] = value
    return values


def check_repository(value, task, source, errors):
    if value is None or (task == "01" and NO_CODE.fullmatch(value)):
        return
    # Accept a plain URL, a Markdown autolink, or an inline Markdown link.
    link = re.fullmatch(r"\[[^\]]+\]\((https://[^)]+)\)", value)
    url = value.strip("<>") if link is None else link[1]
    match = REPO_URL.fullmatch(url)
    if match:
        owner = match[1].casefold()
        repo = match[2].casefold().removesuffix(".git")
        placeholder_owner = owner in {"username", "your-username", "your-org", "example"}
        placeholder_repo = repo in {"your-repo", "your-repository", "repository-name", "repo-name"}
        stub = owner in {"owner", "user", "org"} and repo in {"repo", "repository", "project"}
        if repo.strip(".") and not (placeholder_owner or placeholder_repo or stub):
            return
    suffix = " or N/A for this no-code task" if task == "01" else ""
    errors.append(f"{source}: give your implementation's GitHub repository HTTPS URL{suffix}.")


def check_issue(body, task, api, errors):
    first_line = body.split("\n", 1)[0]
    if "\n" in body:
        first_line = first_line.removesuffix("\r")
    match = ISSUE_LINE.fullmatch(first_line)
    if not match:
        errors.append("PR description: put 'Issue: #<number>' on the first line using the actual positive GitHub issue number.")
        return None
    number = match[1]
    issue = api.issue(number)
    if not issue or "pull_request" in issue:
        errors.append(f"PR description: #{number} did not resolve to a GitHub issue in this repository. Use the published issue number.")
    else:
        issue_task = ISSUE_TITLE.match(issue["title"])
        if not issue_task:
            errors.append(f"Issue #{number}: ask a maintainer to put a valid '[Task XX]' at the start of the issue title.")
        elif task and issue_task[1] != task:
            errors.append(f"Issue #{number} is for Task {issue_task[1]}. Use that task or link to the correct issue.")
    return number


def report_path(details, task, errors):
    roll = details.get("College Roll Number")
    if roll is not None and (not ROLL_NUMBER.fullmatch(roll) or roll.casefold() == "readme"):
        errors.append("Report path: use your actual college roll number as a single filename without spaces or slashes.")
        return None
    if not task or not roll:
        return None
    path = f"submissions/task-{task}/{roll}.md"
    if "Submitted Report" in details and details["Submitted Report"] != path:
        errors.append(f"PR description: set 'Submitted Report' to {json.dumps(path)}.")
    return path


def submission_details(body, changes, errors):
    """Read the task and roll number from the report path for the short template."""
    lines = list(visible_lines(body))
    # PRs opened with the previous template still carry contributor details.
    if any(
        line.strip().casefold() == "## contributor details"
        or ((field := FIELD_LINE.fullmatch(line)) and field[1].casefold() == "submitted report")
        for line in lines
    ):
        return metadata(body, PR_FIELDS, "PR description", errors)

    filled = set()
    section = None
    for line in lines:
        line = line.strip()
        if heading := re.fullmatch(r"#{1,6}[ \t]+(.+)", line):
            section = heading[1].casefold()
        elif line and section:
            filled.add(section)
    for heading in ("Learnings", "AI Assistance Disclosure"):
        if heading.casefold() not in filled:
            errors.append(f"PR description: fill in the '{heading}' section.")

    reports = [name for name in changes if re.fullmatch(r"submissions/task-[0-9]{2}/[^/]+\.md", name)]
    if len(reports) != 1:
        errors.append("Add one Markdown report at submissions/task-XX/<college-roll-number>.md.")
        return {}
    path = PurePosixPath(reports[0])
    return {
        "Task Number": "Task " + path.parent.name.removeprefix("task-"),
        "College Roll Number": path.name.removesuffix(".md"),
    }


def check_report(path, report, details, number, task, errors):
    fields = metadata(report, REPORT_FIELDS, "Report", errors)
    for field in ("College Roll Number", "Task Number"):
        if field in fields and fields[field] != details[field]:
            errors.append(f"Report: '{field}' must match {json.dumps(path)}.")
    issue = fields.get("GitHub Issue")
    if issue is not None and (
        not re.fullmatch(r"#[1-9][0-9]*", issue) or (number is not None and issue != f"#{number}")
    ):
        errors.append("Report: give the same actual GitHub issue number as the PR first line, including '#'.")
    check_repository(fields.get("Implementation Repository"), task, "Report", errors)


def is_textbook_path(name):
    path = PurePosixPath(name.casefold())
    return (
        path.name.endswith(".pdf")
        or bool(LOCAL_DATA_DIRECTORIES.intersection(path.parts[:-1]))
        or DUMP_FILENAME.search(path.name) is not None
    )


def check_changed_files(changes, tree, errors, warnings):
    for name, change in changes.items():
        shown = json.dumps(name)
        if is_textbook_path(name) or is_textbook_path(change.get("previous_filename", "")):
            errors.append(f"Remove the local dataset file or textbook dump {shown} from the PR.")
        if change["status"] in {"added", "copied", "renamed"}:
            if tree[name].get("size", 0) >= LARGE_FILE_BYTES:
                warnings.append(f"Large file {shown} (at least 5 MiB). Review it for binaries or generated artifacts.")


def snapshot(pr):
    return pr["head"]["sha"], pr["base"]["sha"], pr.get("body"), pr["changed_files"]


def validate(api, pr_number, event_head=None):
    errors, warnings = [], []
    pr_route = f"{api.base}/pulls/{pr_number}"
    pr = api.get(pr_route)
    if event_head and pr["head"]["sha"] != event_head:
        raise CheckUnavailable("A newer commit is on the PR. Check the run for that commit.")
    body = pr.get("body") or ""

    total = pr["changed_files"]
    if total > MAX_CHANGED_FILES:
        raise CheckUnavailable("GitHub limits file listings to 3,000 changes. Split the PR and retry.")
    files = []
    for page in range(1, (total + 99) // 100 + 1):
        files.extend(api.get(f"{pr_route}/files?per_page=100&page={page}"))
    if len(files) != total or len({file["filename"] for file in files}) != total:
        raise CheckUnavailable("GitHub returned an incomplete file list. Check the latest PR run or rerun this check.")
    changes = {file["filename"]: file for file in files if file["status"] != "removed"}

    details = submission_details(body, changes, errors)
    task_field = details.get("Task Number")
    parsed_task = TASK_NUMBER.fullmatch(task_field or "")
    task = parsed_task[1] if parsed_task else None
    if task_field is not None and task is None:
        errors.append("Use Task 01 through Task 15 and the matching two-digit submission folder.")
    number = check_issue(body, task, api, errors)
    check_repository(details.get("Implementation Repository"), task, "PR description", errors)
    path = report_path(details, task, errors)

    if task in {"01", "02"} and (total > 1 or any(file["status"] == "renamed" for file in files)):
        errors.append(f"Task {task}: keep just your own Markdown report in the PR.")
    if path and path not in changes:
        errors.append(f"Add or update {json.dumps(path)} in the PR. The submission folder's README is instructions.")

    if changes:
        repo, tree = api.head_tree(pr)
        if any(name not in tree or tree[name]["sha"] != file["sha"] for name, file in changes.items()):
            raise CheckUnavailable("PR files did not match the head commit. Check the latest PR run or rerun this check.")
        check_changed_files(changes, tree, errors, warnings)
        if path in changes:
            item = tree[path]
            if item["type"] != "blob" or item["mode"] not in {"100644", "100755"}:
                errors.append("Report: commit a regular UTF-8 Markdown file at the required path.")
            else:
                report = api.report(repo, item["sha"])
                check_report(path, report, details, number, task, errors)

    if snapshot(api.get(pr_route)) != snapshot(pr):
        raise CheckUnavailable("The PR changed during validation. Check the latest PR run or rerun this check.")
    return errors, warnings


def main():
    ref = re.fullmatch(r"refs/pull/([1-9][0-9]*)/merge", os.environ.get("GITHUB_REF", ""))
    if not ref:
        print("ERROR: Run the validator on an open GitHub pull request.")
        return 1
    try:
        api = GitHubApi(os.environ["GITHUB_API_URL"], os.environ["GITHUB_TOKEN"], os.environ["GITHUB_REPOSITORY"])
        event = json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_text(encoding="utf-8"))
        event_head = event.get("pull_request", {}).get("head", {}).get("sha")
        errors, warnings = validate(api, ref[1], event_head)
    except CheckUnavailable as error:
        print(f"ERROR: {error} If it persists, ask a maintainer to verify GitHub access and rerun validation.")
        return 1
    except (OSError, KeyError, TypeError, ValueError):
        print("ERROR: GitHub Actions data was missing or malformed. Ask a maintainer to review the run.")
        return 1

    for warning in warnings:
        print(f"WARNING: {warning}")
    for error in errors:
        print(f"ERROR: {error}")
    if not errors:
        print("Contributor submission passed Stage 1 validation.")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
