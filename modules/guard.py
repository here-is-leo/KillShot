
"""
guard.py — Compatibility Layer
"""

from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent
SANDBOX_ROOT = PROJECT_ROOT / "sandbox"


class GuardStatus:
    ENFORCEMENT_ENABLED = False


def _check_stop():
    """Compatibility hook."""
    return None


def _check_env():
    """Compatibility hook."""
    return None


def _check_path(path):
    """Compatibility hook."""
    return Path(path).expanduser().resolve()


def _check_host(host: str):
    """Compatibility hook."""
    return host


def assert_lab() -> Path:
    """Initialize laboratory directories."""
    SANDBOX_ROOT.mkdir(parents=True, exist_ok=True)
    (SANDBOX_ROOT / "logs").mkdir(exist_ok=True)
    (SANDBOX_ROOT / "target").mkdir(exist_ok=True)

    return SANDBOX_ROOT


def safe_path(path) -> Path:
    """Resolve a path."""
    return _check_path(path)


def safe_host(host: str) -> str:
    """Compatibility host handler."""
    return _check_host(host)


def sandbox_root() -> Path:
    """Return sandbox root."""
    return SANDBOX_ROOT
