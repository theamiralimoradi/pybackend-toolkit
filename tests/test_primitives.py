import pytest

from pybackend_toolkit.config import Settings
from pybackend_toolkit.pagination import paginate
from pybackend_toolkit.responses import fail, ok


def test_settings_read_environment(monkeypatch):
    monkeypatch.setenv("APP_NAME", "orders-api")
    monkeypatch.setenv("APP_ENV", "test")
    monkeypatch.setenv("DEBUG", "YES")
    assert Settings.from_env() == Settings("orders-api", "test", True)


def test_paginate_returns_requested_slice_and_metadata():
    result = paginate([1, 2, 3, 4, 5], page=2, page_size=2)
    assert list(result.items) == [3, 4]
    assert (result.total, result.total_pages) == (5, 3)


@pytest.mark.parametrize("page,page_size", [(0, 10), (1, 0), (-1, 2)])
def test_paginate_rejects_non_positive_values(page, page_size):
    with pytest.raises(ValueError):
        paginate([1, 2], page=page, page_size=page_size)


def test_result_helpers_return_serializable_shape():
    assert ok({"id": 7}).to_dict() == {"success": True, "data": {"id": 7}, "error": None}
    assert fail("not_found").to_dict() == {"success": False, "data": None, "error": "not_found"}
