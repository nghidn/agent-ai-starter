# Agent AI Starter

A small, installable Python CLI project with GitHub Actions, quality checks, and
GitHub Copilot guidance for an AI-assisted software development lifecycle.

## Get started

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
python -m agent_ai_starter Ada
```

Run the checks locally:

```powershell
ruff check .
ruff format --check .
mypy src
pytest
```

Or install [uv](https://docs.astral.sh/uv/) and use `uv sync --extra dev`,
`uv run agent-ai-starter Ada`, and `uv run pytest`.

## VS Code sandbox (Dev Container)

The `.devcontainer/` configuration runs the project in an isolated Python 3.14
container, installs the development dependencies and GitHub CLI, and recommends
Python, Pylance, Ruff, GitHub Copilot, and Copilot Chat extensions.

Requirements: Docker Desktop, VS Code, and the
[Dev Containers extension](https://marketplace.visualstudio.com/items?itemName=ms-vscode-remote.remote-containers).
Open the repository in VS Code and run **Dev Containers: Reopen in Container**
from the Command Palette. On first start, VS Code downloads the container image
and installs the project dependencies. The repository is mounted into the
container, so edits and Git commits remain in this project folder.

Sign into GitHub and Copilot from VS Code when prompted. Do not put access
tokens in the repository or container configuration.

## GitHub setup

The repository includes a CI workflow, Dependabot updates, issue templates,
a pull request template, and Copilot instructions/prompts under `.github/`.
To publish this local project:

1. Create an empty repository on GitHub (do not add a README or license there).
2. Set its remote and push:

   ```powershell
   git remote add origin https://github.com/<OWNER>/<REPOSITORY>.git
   git branch -M main
   git push -u origin main
   ```

## AI-assisted workflow

Use the prompt files in `.github/prompts/` to plan a feature, add tests, review
a change, or prepare a release. Keep human review and the CI checks as required
gates; AI suggestions are not a substitute for either.
