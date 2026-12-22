"""
Siebel product catalog keywords.
UFT originals: AddSku_ProductBase_OtherBases, ClickProductCatalogNextButton
"""

from __future__ import annotations
import logging
from runner.keyword_runner import ExecutionContext
from keywords.siebel.base import SEL, get_page, wait_siebel

logger = logging.getLogger(__name__)


def add_sku(ctx: ExecutionContext) -> str:
    """
    AddSku_ProductBase_OtherBases
    Adds a SKU (product base + other bases) from the product catalog.
    Reads ctx['sku'] for the part number to add.
    """
    try:
        page = get_page(ctx)
        sku = ctx.get("sku", "")

        # Open the catalog — usually via a "Catalog" button/tab on the order
        try:
            page.click("xpath=//button[@title[contains(.,'Catalog')]]", timeout=5_000)
            wait_siebel(page)
        except Exception:
            # Already on catalog view
            pass

        if sku:
            # Search for the SKU in the catalog search field
            page.fill(SEL["input_sku_search"], sku)
            page.keyboard.press("Enter")
            wait_siebel(page)

            # Select the first matching product row
            page.click(
                f"xpath=//table[@role='grid']//td[normalize-space()='{sku}']",
                timeout=10_000,
            )
            wait_siebel(page)

            # Click Add to order
            try:
                page.click("xpath=//button[normalize-space()='Add']", timeout=5_000)
                wait_siebel(page)
            except Exception:
                # Some catalog UIs use a checkbox + confirm pattern
                page.click("xpath=//input[@type='checkbox' and @title[contains(.,'Select')]]")
                page.click("xpath=//button[normalize-space()='Add Selected']", timeout=5_000)
                wait_siebel(page)

        logger.info("add_sku: SKU %r added to order", sku)
        return "PASS"

    except Exception as e:
        logger.error("add_sku failed: %s", e, exc_info=True)
        return "FAIL"


def click_catalog_next(ctx: ExecutionContext) -> str:
    """
    ClickProductCatalogNextButton
    Clicks the Next button in the product catalog wizard step.
    """
    try:
        page = get_page(ctx)
        page.click(SEL["btn_catalog_next"])
        wait_siebel(page)
        logger.info("click_catalog_next: advanced catalog wizard")
        return "PASS"

    except Exception as e:
        logger.error("click_catalog_next failed: %s", e, exc_info=True)
        return "FAIL"
