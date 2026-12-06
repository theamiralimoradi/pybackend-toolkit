"""Framework-neutral result objects for application operations."""

from dataclasses import asdict, dataclass
from typing import Any


@dataclass(frozen=True)
class Result:
    """Represent an operation outcome without coupling it to HTTP."""

    success: bool
    data: Any = None
    error: str | None = None

    def to_dict(self) -> dict[str, Any]:
        """Return a plain dictionary suitable for further serialization."""
        return asdict(self)


def ok(data: Any = None) -> Result:
    """Create a successful result."""
    return Result(success=True, data=data)


def fail(error: str, data: Any = None) -> Result:
    """Create a failed result with a machine-readable or human-readable error."""
    if not error:
        raise ValueError("error must be a non-empty string")
    return Result(success=False, data=data, error=error)
