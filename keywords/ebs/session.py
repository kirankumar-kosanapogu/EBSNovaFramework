"""
EBS session keywords.
UFT originals: Launch_EBSApp, Logout_EBSApp, TCEBSLogin

These wrap HarmonyAI's EBSNova thick-client launcher (JAB / pywinauto).
"""

from __future__ import annotations
import logging
from runner.keyword_runner import ExecutionContext

logger = logging.getLogger(__name__)


def launch(ctx: ExecutionContext) -> str:
    """
    Launch_EBSApp
    Launches the EBS thick-client application via JAB.

    TODO Phase 1:
      - Import from EBSNova: from core.phase3.runners.ebs_nova.session import launch as ebs_launch
      - Call ebs_launch(env=ctx.env)
    """
    logger.warning("ebs launch — not yet implemented (Phase 1 TODO)")
    return "FAIL"


def logout(ctx: ExecutionContext) -> str:
    """
    Logout_EBSApp
    Logs out of the EBS thick-client application.
    """
    logger.warning("ebs logout — not yet implemented (Phase 1 TODO)")
    return "FAIL"


def login(ctx: ExecutionContext) -> str:
    """
    TCEBSLogin  (Phase 0 POC TC)
    Full EBS login: launch + authenticate.
    """
    logger.warning("ebs login — not yet implemented (Phase 1 TODO)")
    return "FAIL"
