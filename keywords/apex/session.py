"""
APEX session keywords.
Placeholder — APEX keywords to be mapped in Phase 2.
"""

from __future__ import annotations
import logging
from runner.keyword_runner import ExecutionContext

logger = logging.getLogger(__name__)


def launch(ctx: ExecutionContext) -> str:
    """Launch the Oracle APEX application. TODO Phase 2."""
    logger.warning("apex launch — not yet implemented (Phase 2 TODO)")
    return "FAIL"


def logout(ctx: ExecutionContext) -> str:
    """Logout of the Oracle APEX application. TODO Phase 2."""
    logger.warning("apex logout — not yet implemented (Phase 2 TODO)")
    return "FAIL"
