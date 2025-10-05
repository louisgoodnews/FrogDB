# Contributing to FrogDB

Thanks for your interest in contributing! This guide explains how to set up your environment, propose changes, and follow project conventions.

---

## Getting Started
- **Fork and clone** the repository.
- **Create a virtualenv** and install dependencies:
  ```bash
  python -m venv .venv
  source .venv/bin/activate
  pip install -r requirements.txt
  pip install -e .
  ```
- Optional: install and configure your preferred linters/formatters (e.g., `ruff`, `black`, `mypy`).

---

## Branching and Pull Requests
- **Create a feature branch** from `main`:
  - `feat/<short-description>` for features
  - `fix/<short-description>` for bug fixes
  - `docs/<short-description>` for documentation
  - `chore/<short-description>` for maintenance
- **Keep PRs small and focused**. Link related issues and reference any items from `NEXT_STEPS.md`.
- **Describe changes clearly** in the PR description: motivation, approach, and any trade-offs.
- **Add tests** for new functionality or bug fixes.

---

## Coding Standards
- **Type hints**: Use Python typing consistently.
- **Docstrings**: Write clear docstrings for public classes/functions (Google or NumPy style).
- **Style**: Follow PEP 8. Consistent formatting via `black` is encouraged.
- **Imports**: Keep imports at the top of files and organized.

---

## Testing
- Place tests in `tests/` mirroring the source layout under `src/`.
- Ensure tests are deterministic and isolated.
- Run tests locally before opening a PR.
- Consider property/fuzz tests where appropriate (see `NEXT_STEPS.md` > Testing).

---

## Commit Messages
- Use clear, imperative subject lines:
  - `feat: add TableLoader usage example`
  - `fix: guard Database.__getitem__ for non-numeric keys`
- Reference issues when applicable: `Fixes #123` or `Refs #123`.

---

## Documentation
- Update `README.md` and `docs/` for user-facing changes.
- Keep `NEXT_STEPS.md` in sync when altering scope or milestones.

---

## Issue Reporting
- Use the issue template (`ISSUE_TEMPLATE.md`) where possible.
- Include:
  - Steps to reproduce
  - Expected vs actual behavior
  - Environment (OS, Python version)
  - Minimal code sample or failing test

---

## Code of Conduct
- Please read and follow `CODE_OF_CONDUCT.md`.

---

## Contact
- For questions or clarifications about contributing, reach out to: `louisgoodnews95@gmail.com`.

---

## License
- By contributing, you agree your contributions will be licensed under the repository's MIT License (`LICENSE`).

