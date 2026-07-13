# Contributing to Digital Product Factory

Thank you for helping improve the project. Small, focused contributions are easiest to review and maintain.

## Before You Start

1. Search existing issues before opening a new one.
2. For a significant feature, open an issue describing the user problem first.
3. Never include API keys, customer data, paid templates, or content you do not have permission to share.

## Local Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -e .
python -m unittest discover -s tests -v
```

## Pull Requests

- Keep the change focused on one problem.
- Add or update tests for behavior changes.
- Update documentation when commands or output change.
- Use clear commit messages.
- Confirm all tests pass before opening the pull request.

By contributing, you agree that your contribution will be licensed under the MIT License.
