"""
Siebel payment keywords.
UFT originals: makePaymentWithCash, GenerateRefund
"""

from __future__ import annotations
import logging
from runner.keyword_runner import ExecutionContext
from keywords.siebel.base import SEL, get_page, wait_siebel

logger = logging.getLogger(__name__)

_BTN_PAYMENT_TAB    = "xpath=//a[normalize-space()='Payments' or normalize-space()='Payment']"
_DROPDOWN_PAY_METHOD = "[aria-label='Payment Method']"
_FIELD_PAY_AMOUNT    = "[aria-label='Amount']"
_BTN_SUBMIT          = "xpath=//button[@title[contains(.,'Submit')]]"
_BTN_CONFIRM_REFUND  = "xpath=//button[normalize-space()='OK']"


def make_payment_with_cash(ctx: ExecutionContext) -> str:
    """
    makePaymentWithCash
    Records a cash payment against the current order.

    Reads from ctx:
      payment_amount  — amount to pay (string, e.g. '100.00')
    """
    try:
        page = get_page(ctx)
        amount = ctx.get("payment_amount", "")

        # Navigate to Payments tab on the order
        try:
            page.click(_BTN_PAYMENT_TAB, timeout=5_000)
            wait_siebel(page)
        except Exception:
            pass  # may already be on payments view

        # Click New in the Payment Lines applet
        try:
            page.click(
                "xpath=//button[@aria-label='Payment Lines List:New' or @title[contains(.,'New')]]",
                timeout=5_000,
            )
        except Exception:
            # Fallback: use the generated locator key
            from keywords.siebel.base import loc
            page.click(loc("Btn_PaymentLines_Add"))
        wait_siebel(page)

        # Set payment method to Cash
        page.select_option(_DROPDOWN_PAY_METHOD, label="Cash")
        wait_siebel(page, timeout=3_000)

        # Enter amount
        if amount:
            page.fill(_FIELD_PAY_AMOUNT, amount)

        # Submit payment
        try:
            page.click(_BTN_SUBMIT, timeout=5_000)
            wait_siebel(page)
        except Exception:
            page.click(SEL["btn_save"])
            wait_siebel(page)

        logger.info("makePaymentWithCash: cash payment of %r submitted", amount)
        return "PASS"

    except Exception as e:
        logger.error("make_payment_with_cash failed: %s", e, exc_info=True)
        return "FAIL"


def generate_refund(ctx: ExecutionContext) -> str:
    """
    GenerateRefund
    Generates a refund for the current order via the Payments tab.
    """
    try:
        page = get_page(ctx)

        # Navigate to Payments tab
        try:
            page.click(_BTN_PAYMENT_TAB, timeout=5_000)
            wait_siebel(page)
        except Exception:
            pass

        # Click Generate Refund button
        page.click(SEL["btn_generate_refund"], timeout=10_000)
        wait_siebel(page)

        # Confirm the refund dialog
        try:
            page.click(_BTN_CONFIRM_REFUND, timeout=5_000)
            wait_siebel(page)
        except Exception:
            pass  # no confirmation dialog for all environments

        logger.info("GenerateRefund: refund generated")
        return "PASS"

    except Exception as e:
        logger.error("generate_refund failed: %s", e, exc_info=True)
        return "FAIL"
