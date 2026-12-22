"""
EBS order keywords.
UFT originals: TCEBSOrderStatus
"""

from __future__ import annotations
import logging
from runner.keyword_runner import ExecutionContext

logger = logging.getLogger(__name__)


def get_order_status(ctx: ExecutionContext) -> str:
    """
    TCEBSOrderStatus  (Phase 0 POC TC)
    Retrieves the current status of an EBS order.

    TODO Phase 1:
      - order_number = ctx.get("order_number")
      - Use EBSNova order module to fetch status
      - ctx.set("ebs_order_status", status)
    """
    logger.warning("get_order_status — not yet implemented (Phase 1 TODO)")
    return "FAIL"
