"""
Siebel general action keywords.
UFT originals: ClickLineItemsNext, ClickShippingNext, ClickVerify, GenerateReceiptYes
"""

from __future__ import annotations
import logging
from runner.keyword_runner import ExecutionContext
from keywords.siebel.base import SEL, get_page, wait_siebel

logger = logging.getLogger(__name__)


def click_line_items_next(ctx: ExecutionContext) -> str:
    """
    ClickLineItemsNext
    Clicks the Next button on the Line Items step of the order wizard.
    """
    try:
        page = get_page(ctx)
        # Siebel order wizard Next button — try wizard-specific selector first,
        # then fall back to any visible Next button
        try:
            page.click(SEL["btn_line_items_next"], timeout=5_000)
        except Exception:
            page.click("xpath=//button[normalize-space()='Next']")
        wait_siebel(page)
        logger.info("ClickLineItemsNext: clicked Next on Line Items step")
        return "PASS"

    except Exception as e:
        logger.error("click_line_items_next failed: %s", e, exc_info=True)
        return "FAIL"


def click_shipping_next(ctx: ExecutionContext) -> str:
    """
    ClickShippingNext
    Clicks the Next button on the Shipping step of the order wizard.
    """
    try:
        page = get_page(ctx)
        try:
            page.click(SEL["btn_shipping_next"], timeout=5_000)
        except Exception:
            page.click("xpath=//button[normalize-space()='Next']")
        wait_siebel(page)
        logger.info("ClickShippingNext: clicked Next on Shipping step")
        return "PASS"

    except Exception as e:
        logger.error("click_shipping_next failed: %s", e, exc_info=True)
        return "FAIL"


def click_verify(ctx: ExecutionContext) -> str:
    """
    ClickVerify
    Clicks the Verify button to validate the sales order configuration.
    """
    try:
        page = get_page(ctx)
        page.click(SEL["btn_verify"])
        wait_siebel(page)
        # Check for any error messages after verify
        error_visible = page.locator(
            "xpath=//div[contains(@class,'siebui-err') or contains(@class,'error-msg')]"
        ).is_visible()
        if error_visible:
            error_text = page.locator(
                "xpath=//div[contains(@class,'siebui-err') or contains(@class,'error-msg')]"
            ).inner_text()
            logger.error("Verify returned error: %s", error_text)
            return "FAIL"
        logger.info("ClickVerify: verification successful")
        return "PASS"

    except Exception as e:
        logger.error("click_verify failed: %s", e, exc_info=True)
        return "FAIL"


def generate_receipt_yes(ctx: ExecutionContext) -> str:
    """
    GenerateReceiptYes
    Answers Yes to the Generate Receipt confirmation dialog.
    """
    try:
        page = get_page(ctx)
        # Wait for the dialog to appear
        page.wait_for_selector(SEL["btn_receipt_yes"], state="visible", timeout=10_000)
        page.click(SEL["btn_receipt_yes"])
        wait_siebel(page)
        logger.info("GenerateReceiptYes: confirmed receipt dialog")
        return "PASS"

    except Exception as e:
        logger.error("generate_receipt_yes failed: %s", e, exc_info=True)
        return "FAIL"
