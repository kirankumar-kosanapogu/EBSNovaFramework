"""
Siebel assets keywords.
UFT originals: AddAsset, AssetSelection, SelectAsset
"""

from __future__ import annotations
import logging
from runner.keyword_runner import ExecutionContext
from keywords.siebel.base import SEL, get_page, wait_siebel, wait_for_applet

logger = logging.getLogger(__name__)

# Siebel assets applet selectors
_ASSET_APPLET   = "SC Asset List Applet"
_BTN_ASSET_NEW  = "xpath=//button[@title[contains(.,'New')] and ancestor::*[contains(@aria-label,'Asset')]]"
_FIELD_ASSET_ID = "[aria-label='Asset #']"
_FIELD_ASSET_SN = "[aria-label='Serial #']"
_BTN_ASSET_OK   = "xpath=//button[normalize-space()='OK' and ancestor::*[contains(@class,'popup')]]"
_ASSET_ROW      = "xpath=//table[@role='grid']//tr[@role='row']"


def add_asset(ctx: ExecutionContext) -> str:
    """
    AddAsset
    Adds a new asset record to the current service request or order.
    Reads ctx['asset_id'] or ctx['serial_number'] for field values.
    """
    try:
        page = get_page(ctx)

        # Click New in the Assets applet
        try:
            page.click(_BTN_ASSET_NEW, timeout=5_000)
        except Exception:
            page.click(SEL["btn_assets_new"])
        wait_siebel(page)

        asset_id = ctx.get("asset_id", "")
        serial_number = ctx.get("serial_number", "")

        if asset_id:
            page.fill(_FIELD_ASSET_ID, asset_id)
        if serial_number:
            page.fill(_FIELD_ASSET_SN, serial_number)

        # Save the new asset row
        page.click(SEL["btn_save"])
        wait_siebel(page)

        logger.info("AddAsset: asset added (id=%r, sn=%r)", asset_id, serial_number)
        return "PASS"

    except Exception as e:
        logger.error("add_asset failed: %s", e, exc_info=True)
        return "FAIL"


def asset_selection(ctx: ExecutionContext) -> str:
    """
    AssetSelection
    Opens and interacts with the asset selection popup picklist.
    Searches by ctx['asset_search'] or ctx['serial_number'].
    """
    try:
        page = get_page(ctx)
        search_term = ctx.get("asset_search", ctx.get("serial_number", ""))

        # Click the asset selection field's F2 / picklist button
        page.click("xpath=//span[@aria-label='Press F2 for Selection Field' and ancestor::*[contains(@aria-label,'Asset')]]")
        wait_siebel(page)

        # In the popup, search for the asset
        if search_term:
            search_input = page.locator("xpath=//input[@title='Starting with' or @title='Find']").first
            search_input.fill(search_term)
            page.click("xpath=//button[@title[contains(.,'Go')]]", timeout=5_000)
            wait_siebel(page)

        # Select the first result row
        page.click(f"{_ASSET_ROW}[2]")  # row[1] is header, row[2] is first data row
        wait_siebel(page)

        try:
            page.click(_BTN_ASSET_OK, timeout=3_000)
            wait_siebel(page)
        except Exception:
            pass  # popup may auto-close on row selection

        logger.info("AssetSelection: asset selected (search=%r)", search_term)
        return "PASS"

    except Exception as e:
        logger.error("asset_selection failed: %s", e, exc_info=True)
        return "FAIL"


def select_asset(ctx: ExecutionContext) -> str:
    """
    SelectAsset
    Selects a specific asset from the assets grid by asset ID or serial number.
    """
    try:
        page = get_page(ctx)
        asset_id = ctx.get("asset_id", "")
        serial_number = ctx.get("serial_number", "")

        # Build a locator for the target row
        if asset_id:
            row_sel = f"xpath=//table[@role='grid']//td[normalize-space()='{asset_id}']"
        elif serial_number:
            row_sel = f"xpath=//table[@role='grid']//td[normalize-space()='{serial_number}']"
        else:
            # Select first asset row if no specific identifier
            row_sel = f"{_ASSET_ROW}[2]"

        page.click(row_sel, timeout=10_000)
        wait_siebel(page)

        logger.info("SelectAsset: selected asset (id=%r, sn=%r)", asset_id, serial_number)
        return "PASS"

    except Exception as e:
        logger.error("select_asset failed: %s", e, exc_info=True)
        return "FAIL"
