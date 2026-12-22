"""
Framework context keywords.
UFT originals: Clear_EnvVariables
"""

from __future__ import annotations
import logging
from runner.keyword_runner import ExecutionContext

logger = logging.getLogger(__name__)


def clear_env_variables(ctx: ExecutionContext) -> str:
    """
    Clear_EnvVariables
    Resets all variables in the execution context — mirrors UFT teardown.
    This one is IMPLEMENTED (no Playwright needed, pure Python).
    """
    ctx.variables.clear()
    logger.debug(f"[{ctx.tc_name}] ExecutionContext variables cleared")
    return "PASS"
