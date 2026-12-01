# Project guidance

- Keep the package under `src/agent_ai_starter/` and tests under `tests/`.
- Use Python 3.10-compatible syntax, type annotations, and the existing Ruff
  and mypy settings.
- For behavior changes, add or update focused pytest coverage.
- Before proposing completion, run `ruff check .`, `ruff format --check .`,
  `mypy src`, and `pytest`.
- Prefer small, reviewable changes. Explain assumptions and risks when they
  matter; do not claim checks passed unless they were run.
- Treat AI-generated changes as suggestions that still require human review.
