"""
EBSNovaFramework — KeywordRunner
Central dispatcher that maps UFT keyword names → Python functions.

Usage inside a test:
    runner = KeywordRunner()
    ctx    = ExecutionContext(tc_name="TC_001", env="Test1")
    result = runner.run("Launch_SeibelApplication", ctx)
    assert result == "PASS"
"""

from __future__ import annotations

import logging
from dataclasses import dataclass, field
from typing import Any, Callable

logger = logging.getLogger(__name__)


# ── Execution context (replaces UFT Environment variables) ────────────────────

@dataclass
class ExecutionContext:
    """
    Carries all test-level state between keyword calls.
    Maps directly to UFT's global Environment variable store.
    """
    tc_name:    str = ""
    tc_id:      str = ""
    env:        str = "Test1"
    variables:  dict[str, Any] = field(default_factory=dict)

    # Convenience helpers — mirror UFT Environment.Value("key")
    def set(self, key: str, value: Any) -> None:
        self.variables[key] = value
        logger.debug(f"ctx.set({key!r}, {value!r})")

    def get(self, key: str, default: Any = None) -> Any:
        return self.variables.get(key, default)


# ── Keyword registry ──────────────────────────────────────────────────────────

KeywordFn = Callable[[ExecutionContext], str]  # returns "PASS" or "FAIL"


class KeywordRunner:
    """
    Loads all keyword modules lazily and exposes a unified registry.

    Adding a new keyword:
      1.  Implement the Python function in the relevant keywords/<domain>/ module.
      2.  Register it here with the UFT function name as the key.
    """

    def __init__(self):
        self.registry: dict[str, KeywordFn] = {}
        self._register_all()

    # ── Registration ─────────────────────────────────────────────────────────

    def _register(self, uft_name: str, fn: KeywordFn) -> None:
        self.registry[uft_name] = fn
        # Also register lowercase variant to match UFT capitalisation quirks
        self.registry[uft_name.lower()] = fn

    def _register_all(self) -> None:
        """Register every implemented keyword from all domain modules."""
        self._register_siebel()
        self._register_ebs()
        self._register_apex()
        self._register_soa()
        self._register_framework()

    def _register_siebel(self) -> None:
        try:
            from keywords.siebel import session, navigation, actions, sales_order, catalog, assets, service, payment, contacts, assertions
            self._register("Launch_SeibelApplication",             session.launch)
            self._register("Logout_SeibelApplication",             session.logout)
            self._register("LogoutSiebelNativeScreen",             session.logout_native_screen)
            self._register("NavigateToContact360",                 navigation.navigate_to_contact_360)
            self._register("NavigateToSR",                         navigation.navigate_to_sr)
            self._register("ClickLineItemsNext",                   actions.click_line_items_next)
            self._register("ClickShippingNext",                    actions.click_shipping_next)
            self._register("ClickVerify",                          actions.click_verify)
            self._register("GenerateReceiptYes",                   actions.generate_receipt_yes)
            self._register("ClickNewSalesOrder",                   sales_order.click_new_sales_order)
            self._register("CalculateFreightCharges",              sales_order.calculate_freight_charges)
            self._register("selectSalesRep",                       sales_order.select_sales_rep)
            self._register("setClosedSalesOrder",                  sales_order.set_closed_sales_order)
            self._register("AddSku_ProductBase_OtherBases",        catalog.add_sku)
            self._register("ClickProductCatalogNextButton",        catalog.click_catalog_next)
            self._register("AddAsset",                             assets.add_asset)
            self._register("AssetSelection",                       assets.asset_selection)
            self._register("SelectAsset",                          assets.select_asset)
            self._register("CreateSerivceRequest",                 service.create_service_request)
            self._register("EnterTechInstructionsAndClickNext",    service.enter_tech_instructions)
            self._register("GetServiceOrderNumberAndStatus",       service.get_service_order_number_and_status)
            self._register("makePaymentWithCash",                  payment.make_payment_with_cash)
            self._register("GenerateRefund",                       payment.generate_refund)
            self._register("CreateContact",                        contacts.create_contact)
            self._register("VerifySalesorderinfo_Seibel",          assertions.verify_sales_order_info)
            self._register("GetOrderStatusAndOrderNumber",         assertions.get_order_status_and_number)
            logger.debug("Siebel keywords registered")
        except ImportError as e:
            logger.warning(f"Siebel keywords not yet implemented: {e}")

    def _register_ebs(self) -> None:
        try:
            from keywords.ebs import session, navigation, order, wave
            self._register("Launch_EBSApp",            session.launch)
            self._register("Logout_EBSApp",            session.logout)
            self._register("TCEBSLogin",               session.login)
            self._register("Navigate_OrderOrganizer",  navigation.navigate_order_organizer)
            self._register("TCEBSOrderStatus",         order.get_order_status)
            self._register("TCEBSCreateWave",          wave.create_wave)
            logger.debug("EBS keywords registered")
        except ImportError as e:
            logger.warning(f"EBS keywords not yet implemented: {e}")

    def _register_apex(self) -> None:
        try:
            from keywords.apex import session as apex_session
            logger.debug("APEX keywords registered")
        except ImportError as e:
            logger.warning(f"APEX keywords not yet implemented: {e}")

    def _register_soa(self) -> None:
        try:
            from keywords.soa import api as soa_api
            logger.debug("SOA keywords registered")
        except ImportError as e:
            logger.warning(f"SOA keywords not yet implemented: {e}")

    def _register_framework(self) -> None:
        from keywords.framework import context as fw_context
        self._register("Clear_EnvVariables", fw_context.clear_env_variables)
        logger.debug("Framework keywords registered")

    # ── Dispatch ─────────────────────────────────────────────────────────────

    def run(self, keyword_name: str, ctx: ExecutionContext) -> str:
        """
        Execute a single keyword and return "PASS" or "FAIL".
        Unknown keywords return "FAIL" with a warning log.
        """
        fn = self.registry.get(keyword_name) or self.registry.get(keyword_name.lower())
        if fn is None:
            logger.warning(f"Keyword not registered: {keyword_name!r}")
            return "FAIL"
        try:
            result = fn(ctx)
            return result if result in ("PASS", "FAIL") else "PASS"
        except Exception as e:
            logger.error(f"Keyword {keyword_name!r} raised: {e}", exc_info=True)
            return "FAIL"

    def run_flow(self, steps: list[dict], ctx: ExecutionContext) -> dict:
        """
        Execute an ordered list of keyword steps.
        Each step: {function_name, execute, ...}
        Returns: {passed, failed, skipped, total}
        """
        counts = {"passed": 0, "failed": 0, "skipped": 0, "total": len(steps)}
        for step in steps:
            fn_name = step.get("function_name", "")
            if not step.get("execute", True):
                counts["skipped"] += 1
                logger.debug(f"SKIP  {fn_name}")
                continue
            result = self.run(fn_name, ctx)
            if result == "PASS":
                counts["passed"] += 1
                logger.info(f"PASS  {fn_name}")
            else:
                counts["failed"] += 1
                logger.error(f"FAIL  {fn_name}")
        return counts
