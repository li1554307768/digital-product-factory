# AGENTS.md

## Project Goal

Maintain a simple, safe, and reusable open-source tool for generating digital-product starter packs.

## Development Rules

- Prefer Python standard-library solutions.
- Keep public APIs small and documented.
- Write a failing test before changing behavior.
- Never commit credentials, customer data, generated paid content, or local `.env` files.
- Run `python -m unittest discover -s tests -v` before proposing completion.
- Update `README.md` and `CHANGELOG.md` when user-visible behavior changes.
