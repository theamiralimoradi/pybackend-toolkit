"""Small environment-backed application settings."""

import os
from dataclasses import dataclass


@dataclass(frozen=True)
class Settings:
    """Immutable settings loaded from conventional environment variables."""

    app_name: str = "python-service"
    environment: str = "development"
    debug: bool = False

    @classmethod
    def from_env(cls) -> "Settings":
        """Build settings from APP_NAME, APP_ENV, and DEBUG environment variables."""
        return cls(
            app_name=os.getenv("APP_NAME", "python-service"),
            environment=os.getenv("APP_ENV", "development"),
            debug=os.getenv("DEBUG", "false").strip().lower() in {"1", "true", "yes"},
        )
