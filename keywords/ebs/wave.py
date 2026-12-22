"""
EBS wave keywords.
UFT originals: TCEBSCreateWave
"""

from __future__ import annotations
import logging
from runner.keyword_runner import ExecutionContext

logger = logging.getLogger(__name__)


def create_wave(ctx: ExecutionContext) -> str:
    """
    TCEBSCreateWave  (Phase 0 POC TC)
    Creates a new wave in EBS Order Management.

    TODO Phase 1:
      - Use EBSNova wave module to create a wave
      - ctx.set("wave_id", wave_id)
    """
    logger.warning("create_wave — not yet implemented (Phase 1 TODO)")
    return "FAIL"
