# PyBackend Toolkit

Reusable, dependency-free backend primitives for Python services.

PyBackend Toolkit provides a small set of predictable building blocks for application configuration, paginated in-memory collections, and framework-neutral operation results. It does not impose a web framework or runtime dependency.

> **Status:** early alpha (0.1.0). Review operational and security requirements before production use.

## Features

- Environment-backed immutable settings.
- Generic pagination with validated page parameters.
- Framework-neutral success/error result objects.
- Python 3.10+; no runtime third-party dependencies.

## Installation

Clone the repository and install it in editable mode:

```bash
git clone https://github.com/theamiralimoradi/pybackend-toolkit.git
cd pybackend-toolkit
python -m pip install -e ".[dev]"
```

The package is not yet published to PyPI.

## Quick start

```python
from pybackend_toolkit.config import Settings
from pybackend_toolkit.pagination import paginate
from pybackend_toolkit.responses import fail, ok

settings = Settings.from_env()
page = paginate(["alpha", "beta", "gamma"], page=1, page_size=2)

success = ok({"items": list(page.items), "total": page.total})
error = fail("resource_not_found")

print(settings.app_name)
print(success.to_dict())
print(error.to_dict())
```

Set `APP_NAME`, `APP_ENV`, and `DEBUG` in the process environment to configure `Settings.from_env()`.

## API overview

### Settings

`Settings` is a frozen dataclass with `app_name`, `environment`, and `debug` fields. `Settings.from_env()` reads `APP_NAME`, `APP_ENV`, and `DEBUG`; debug accepts `1`, `true`, or `yes` (case-insensitive).

### Pagination

`paginate(items, page=1, page_size=20)` returns a `Page` containing the selected slice, requested page, page size, and total number of input items. Page and page size must be positive integers.

### Operation results

`ok(data=None)` and `fail(error, data=None)` return an immutable `Result`. Call `to_dict()` to get a serialization-friendly dictionary. The toolkit does not prescribe an HTTP status code or web framework.

## Development

```bash
python -m venv .venv
# Activate the virtual environment, then:
python -m pip install -e ".[dev]"
ruff check .
pytest
python -m build
```

GitHub Actions runs linting, tests, and a package build on pushes and pull requests.

## Project layout

- `src/pybackend_toolkit/` — library source.
- `tests/` — automated tests.
- `examples/` — usage examples.
- `.github/workflows/ci.yml` — CI workflow.

## License

MIT. See [LICENSE](LICENSE).
