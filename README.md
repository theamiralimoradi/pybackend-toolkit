# PyBackend Toolkit

![Project overview](docs/PROJECT_VISUAL.svg)

[![CI](https://github.com/theamiralimoradi/pybackend-toolkit/actions/workflows/ci.yml/badge.svg)](https://github.com/theamiralimoradi/pybackend-toolkit/actions/workflows/ci.yml)
[![Python](https://img.shields.io/badge/python-3.10%2B-blue)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Status: Alpha](https://img.shields.io/badge/status-alpha-orange)](CHANGELOG.md)

Small, framework-neutral building blocks for Python backend services. The project currently focuses on configuration, pagination, and consistent operation results without adding runtime dependencies.

## Why this project?

Backend projects repeatedly need small utilities that should be predictable and easy to test. PyBackend Toolkit collects a few of those primitives in one lightweight package while staying independent of Django, FastAPI, Flask, or any other web framework.

## Current features

| Component | Purpose |
| --- | --- |
| `Settings` | Load immutable settings from `APP_NAME`, `APP_ENV`, and `DEBUG` |
| `paginate()` | Paginate an in-memory sequence with validated, one-based page numbers |
| `ok()` / `fail()` | Represent operation outcomes as framework-neutral result objects |

## Requirements

- Python 3.10 or newer
- No third-party runtime dependencies

## Install from source

The package is not published to PyPI yet.

```bash
git clone https://github.com/theamiralimoradi/pybackend-toolkit.git
cd pybackend-toolkit
python -m venv .venv
# Activate the virtual environment, then:
python -m pip install -e .
```

For development tools:

```bash
python -m pip install -e ".[dev]"
```

## 60-second example

```python
import os

from pybackend_toolkit.config import Settings
from pybackend_toolkit.pagination import paginate
from pybackend_toolkit.responses import fail, ok

os.environ["APP_NAME"] = "catalog-api"
os.environ["APP_ENV"] = "local"
os.environ["DEBUG"] = "true"

settings = Settings.from_env()
products = ["keyboard", "mouse", "monitor"]
page = paginate(products, page=1, page_size=2)

result = ok({"items": list(page.items), "total": page.total})
not_found = fail("product_not_found")

print(settings)
print(result.to_dict())
print(not_found.to_dict())
```

Run the same example from the repository:

```bash
python examples/quickstart.py
```

## API reference

### Settings

`Settings.from_env()` reads:

- `APP_NAME` (default: `python-service`)
- `APP_ENV` (default: `development`)
- `DEBUG` (true for `1`, `true`, or `yes`, case-insensitive)

The returned dataclass is immutable.

### Pagination

`paginate(items, page=1, page_size=20)` returns a `Page` with `items`, `page`, `page_size`, `total`, and `total_pages`. Page numbers and page sizes must be positive integers. This helper paginates an in-memory sequence; it is not a database queryset paginator.

### Operation results

- `ok(data=None)` creates a successful `Result`.
- `fail(error, data=None)` creates a failed `Result` and requires a non-empty error string.
- `Result.to_dict()` returns a plain dictionary.

These objects do not choose HTTP status codes or serialize framework-specific responses for you.

## Development

```bash
python -m pip install -e ".[dev]"
ruff check .
pytest
python -m build
```

GitHub Actions runs linting, tests, and a package build for pushes and pull requests. Check the Actions tab for the latest run; do not assume a local test result from the workflow definition alone.

## Project status and roadmap

This is an early alpha (0.1.0). APIs may change before a stable release.

- [x] Environment-backed settings
- [x] In-memory pagination
- [x] Framework-neutral operation results
- [ ] More integration examples
- [ ] Database/queryset pagination adapters
- [ ] Stable release after broader testing and feedback

Feature requests and bug reports are welcome through GitHub Issues. See [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request.

## License

MIT. See [LICENSE](LICENSE).
