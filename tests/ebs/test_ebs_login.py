"""
Auto-generated test: TCEBSLogin
TC ID:    TC_EBS_001
Domain:   ebs
Generated: Phase 0 POC — HarmonyAI Migration Agent

Steps:    3 total
  Known:    3
  Partial:  0
  Unknown:  0
"""

import pytest
from runner.keyword_runner import KeywordRunner, ExecutionContext


@pytest.mark.ebs
@pytest.mark.smoke
def test_ebs_login(ctx):
    """TCEBSLogin — migrated from UFT keyword flow."""
    runner = KeywordRunner()
    keyword_registry = runner.registry

    # Launch_EBSApp
    result = keyword_registry["Launch_EBSApp"](ctx)
    assert result != "FAIL", "Step failed: Launch_EBSApp"

    # TCEBSLogin
    result = keyword_registry["TCEBSLogin"](ctx)
    assert result != "FAIL", "Step failed: TCEBSLogin"

    # Clear_EnvVariables
    result = keyword_registry["Clear_EnvVariables"](ctx)
    assert result != "FAIL", "Step failed: Clear_EnvVariables"
