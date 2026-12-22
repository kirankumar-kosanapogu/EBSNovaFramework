"""
Siebel assertion keywords.
UFT originals: VerifySalesorderinfo_Seibel, GetOrderStatusAndOrderNumber
"""

from __future__ import annotations
import logging
from runner.keyword_runner import ExecutionContext
from keywords.siebel.base import SEL, get_page, wait_siebel

logger = logging.getLogger(__name__)


def verify_sales_order_info(ctx: ExecutionContext) -> str:
    """
    VerifySalesorderinfo_Seibel
    Asserts that the current order's header fields match expected values in ctx.

    Checks (if set in ctx):
      expected_order_status  — e.g. 'Booked'
      expected_account       — account name
      expected_order_number  — order number string
    """
    try:
        page = get_page(ctx)
        failures = []

        def _read_field(selector: str) -> str:
            try:
                val = page.locator(selector).input_value(timeout=3_000)
                return val.strip()
            except Exception:
                try:
                    return page.locator(selector).inner_text(timeout=3_000).strip()
                except Exception:
                    return ""

        # Read actual values from the page
        actual_status  = _read_field(SEL["field_order_status"])
        actual_account = _read_field(SEL["field_account"])
        actual_order   = _read_field(SEL["field_order_number"])

        # Store for downstream keywords regardless of assertions
        ctx.set("order_status",  actual_status)
        ctx.set("order_account", actual_account)
        if actual_order:
            ctx.set("order_number", actual_order)

        # Assert expected values when provided
        exp_status = ctx.get("expected_order_status", "")
        exp_account = ctx.get("expected_account", "")
        exp_order   = ctx.get("expected_order_number", "")

        if exp_status and actual_status.lower() != exp_status.lower():
            failures.append(
                f"Order Status: expected={exp_status!r}, actual={actual_status!r}"
            )
        if exp_account and exp_account.lower() not in actual_account.lower():
            failures.append(
                f"Account: expected={exp_account!r}, actual={actual_account!r}"
            )
        if exp_order and actual_order != exp_order:
            failures.append(
                f"Order #: expected={exp_order!r}, actual={actual_order!r}"
            )

        if failures:
            for f in failures:
                logger.error("VerifySalesorderinfo_Seibel MISMATCH — %s", f)
            return "FAIL"

        logger.info(
            "VerifySalesorderinfo_Seibel: PASS (order=%r, status=%r, account=%r)",
            actual_order, actual_status, actual_account,
        )
        return "PASS"

    except Exception as e:
        logger.error("verify_sales_order_info failed: %s", e, exc_info=True)
        return "FAIL"


def get_order_status_and_number(ctx: ExecutionContext) -> str:
    """
    GetOrderStatusAndOrderNumber
    Reads the order number and status from the current order view
    and stores them in ctx for downstream assertions.
    """
    try:
        page = get_page(ctx)

        order_number = ""
        order_status = ""

        try:
            order_number = page.locator(SEL["field_order_number"]).input_value(timeout=5_000).strip()
        except Exception:
            try:
                order_number = page.locator(SEL["field_order_number"]).inner_text(timeout=3_000).strip()
            except Exception:
                pass

        try:
            order_status = page.locator(SEL["field_order_status"]).input_value(timeout=5_000).strip()
        except Exception:
            try:
                order_status = page.locator(SEL["field_order_status"]).inner_text(timeout=3_000).strip()
            except Exception:
                pass

        ctx.set("order_number", order_number)
        ctx.set("order_status", order_status)

        logger.info(
            "GetOrderStatusAndOrderNumber: order=%r, status=%r",
            order_number, order_status,
        )
        return "PASS"

    except Exception as e:
        logger.error("get_order_status_and_number failed: %s", e, exc_info=True)
        return "FAIL"
