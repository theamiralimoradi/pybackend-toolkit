"""Runnable end-to-end example for PyBackend Toolkit."""

import os

from pybackend_toolkit.config import Settings
from pybackend_toolkit.pagination import paginate
from pybackend_toolkit.responses import fail, ok


def main() -> None:
    os.environ.setdefault("APP_NAME", "catalog-api")
    os.environ.setdefault("APP_ENV", "local")
    os.environ.setdefault("DEBUG", "true")

    settings = Settings.from_env()
    products = ["keyboard", "mouse", "monitor"]
    page = paginate(products, page=1, page_size=2)

    success = ok({"items": list(page.items), "total": page.total})
    failure = fail("product_not_found")

    print(f"Application: {settings.app_name} ({settings.environment})")
    print(f"Debug: {settings.debug}")
    print(f"Page {page.page}/{page.total_pages}: {list(page.items)}")
    print(f"Success result: {success.to_dict()}")
    print(f"Failure result: {failure.to_dict()}")


if __name__ == "__main__":
    main()
