"""Standalone Alpha entrypoint (alias to app.alpha_main:app)."""

from .alpha_main import app  # noqa: F401


async def _background_refresh_loop() -> None:
    """No-op legacy compatibility hook for Alpha test fixtures."""
    return None
