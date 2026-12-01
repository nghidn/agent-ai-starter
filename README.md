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
