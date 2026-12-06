# Contributing

Thanks for considering a contribution to PyBackend Toolkit.

## Before opening an issue

- Search existing issues to avoid duplicates.
- Include your Python version and operating system.
- Provide a minimal reproducible example for bugs.
- For feature requests, describe the use case and why the current API is insufficient.

## Development setup

```bash
git clone https://github.com/theamiralimoradi/pybackend-toolkit.git
cd pybackend-toolkit
python -m venv .venv
# Activate the virtual environment, then:
python -m pip install -e ".[dev]"
```

## Quality checks

Run these commands before submitting a pull request:

```bash
ruff check .
pytest
python -m build
```

## Pull request guidelines

- Keep changes focused and explain the problem they solve.
- Add or update tests for behavior changes.
- Update the README or examples when the public API changes.
- Avoid adding runtime dependencies without a clear need.
- Do not claim compatibility with a framework unless it is covered by tests.

By contributing, you agree that your contributions are provided under the project's MIT license.
