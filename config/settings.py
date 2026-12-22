"""
EBSNovaFramework — settings.py
Loads environment URLs from the migrated config (env_config.py).
Falls back to empty strings if the generated file doesn't exist yet.
"""

from __future__ import annotations
import logging
from pathlib import Path

logger = logging.getLogger(__name__)

LOCATORS_DIR = Path(__file__).parent.parent / "locators"


def _load_environments() -> dict:
    """Load ENVIRONMENTS dict from generated locators/env_config.py."""
    env_config_path = LOCATORS_DIR / "env_config.py"
    if not env_config_path.exists():
        logger.warning(
            f"env_config.py not found at {env_config_path}. "
            "Run the Migration Agent Phase 0 (Config Migrate step) to generate it."
        )
        return {}
    ns: dict = {}
    exec(env_config_path.read_text(encoding="utf-8"), ns)
    return ns.get("ENVIRONMENTS", {})


ENVIRONMENTS: dict = _load_environments()


def get_url(app: str, env: str = "Test1") -> str:
    """
    Return the URL for a given app + environment combination.

    Example:
        get_url("siebel", "Test1")  → "https://siebel-test1.example.com"
        get_url("ebs",    "Stage1") → "https://ebs-stage.example.com"
    """
    env_data = ENVIRONMENTS.get(env, {})
    if not env_data:
        logger.warning(f"Environment not found: {env!r}. Available: {list(ENVIRONMENTS)}")
        return ""
    url = env_data.get(app, "")
    if not url:
        logger.warning(f"App URL not found: {app!r} in env {env!r}")
    return url


def get_credentials(env: str = "Test1") -> dict:
    """
    Return login credentials for the given environment.
    Read from environment variables or a local secrets file (never hard-code).

    Returns: {username, password}
    """
    import os
    return {
        "username": os.getenv(f"SN_{env.upper()}_USERNAME", ""),
        "password": os.getenv(f"SN_{env.upper()}_PASSWORD", ""),
    }
