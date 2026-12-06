"""Framework-neutral pagination for in-memory sequences."""

from dataclasses import dataclass
from typing import Generic, Sequence, TypeVar

T = TypeVar("T")


@dataclass(frozen=True)
class Page(Generic[T]):
    """A single page and its position in the complete collection."""

    items: Sequence[T]
    page: int
    page_size: int
    total: int

    @property
    def total_pages(self) -> int:
        """Return the number of pages, rounded up (zero for an empty collection)."""
        return (self.total + self.page_size - 1) // self.page_size


def paginate(items: Sequence[T], page: int = 1, page_size: int = 20) -> Page[T]:
    """Slice a sequence into a page; page and page_size are one-based/positive."""
    if not isinstance(page, int) or isinstance(page, bool) or page < 1:
        raise ValueError("page must be a positive integer")
    if not isinstance(page_size, int) or isinstance(page_size, bool) or page_size < 1:
        raise ValueError("page_size must be a positive integer")
    start = (page - 1) * page_size
    return Page(items=items[start : start + page_size], page=page, page_size=page_size, total=len(items))
