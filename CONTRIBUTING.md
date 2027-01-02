# Contributing to RAG Under Pressure

**Starting with [Task 01](docs/issues/task-01.md)?** Follow the [onboarding report guide](submissions/task-01/README.md). You can skip Python setup and the separate implementation repository. Enter `N/A` for the implementation link.

**Exploring the dataset in [Task 02](docs/issues/task-02.md)?** Use the [Task 02 report template](submissions/task-02/README.md). Keep your Python script in your own repository and submit just the report here.

For coding tasks, use Git, a GitHub account and basic Python skills. Follow the [Starter Pack tutorial](starter/README.md) with Python **3.12.10** and the dependencies for your task.

## Submit your work

1. Fork this repository on GitHub. Read the technical requirements in the published task.
2. If the task requires code, develop your implementation in your own GitHub repository. Keep the project submission separate from your code.
3. Use the report template for your task. If the task has no template, use the [general report template](docs/templates/submission-report.md). Describe your approach, setup, exact run commands, required results, observations and failure cases. Disclose AI tools and how they helped, or write `None`.
4. On a branch of your fork, add **one UTF-8 Markdown report** at `submissions/task-XX/<college-roll-number>.md`. Commit only your report and push the branch to your fork.
5. Open a pull request to this project using the [PR template](.github/PULL_REQUEST_TEMPLATE.md). Check the changed files and preview your description before submitting.

## Match the issue, report and PR

Use the two-digit task number from the published issue. Use your official roll or enrollment number as the filename, including its original capitalization. Start with a letter or digit. The remaining characters can be letters, digits, dots, underscores or hyphens. Spaces, slashes and the reserved name `README` are invalid.

Start your PR title with `[Task XX]` followed by a short description. This is the project convention. The automated check verifies this prefix on the **linked issue title** and compares it with your task number.

Put the GitHub issue reference on the **first line of the PR description**.

```text
Issue : #<actual-issue-number>
```

For issue 37, `Issue : #37`, `Issue: #37` and `Issue:#37` all work. Extra spaces or tabs around the punctuation or at either end of the line are fine. Keep the digits together and omit leading zeros. Put nothing above this line, including blank lines or comments.

Below the issue number, keep the two headings in the PR template.

- **Learnings** — Share one thing you learned.
- **AI Assistance Disclosure** — Say which tools helped and how, or write `None`.

Put your contributor details in the **Markdown report**. Include `Name`, `College Name`, `College Roll Number`, `Task Number` (write `Task XX`), `GitHub Issue` (e.g. `#37`) and `Implementation Repository`. Write each field once on its own line as `Label: value`. Replace all placeholders. Give the HTTPS link to your GitHub repository root. Use `N/A` only when the published issue explicitly allows it.

## Keep the submission focused

- Leave other contributors' reports unchanged. Keep PDFs, extracted textbook copies, model weights, large outputs, unrelated binaries and secrets out of Git.
- Follow the [retrieval contract](docs/retrieval-contract.md) where applicable. Preserve source Page IDs, report honest results and never hardcode answers or rank with gold labels.
- Be ready to explain your work. Address review feedback within five days or request an extension.
