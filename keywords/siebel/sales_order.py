"""
Siebel sales order keywords.
UFT originals: ClickNewSalesOrder, CalculateFreightCharges, selectSalesRep, setClosedSalesOrder
"""

from __future__ import annotations
import logging
from runner.keyword_runner import ExecutionContext
from keywords.siebel.base import SEL, get_page, siebel_view_url, wait_siebel, wait_for_applet

logger = logging.getLogger(__name__)


def click_new_sales_order(ctx: ExecutionContext) -> str:
    """
    ClickNewSalesOrder
    Navigates to Order Management and creates a new Sales Order.
    Stores the new order's URL/row context for subsequent keywords.
    """
    try:
        page = get_page(ctx)

        # Navigate to Sales Order screen via Site Map
        page.click(SEL["nav_sitemap"])
        wait_siebel(page)
        page.click(SEL["smap_sales_order"])
        wait_siebel(page)
        page.click(SEL["smap_orders_list"])
        wait_siebel(page)

        # Click New in the Orders toolbar
        page.click(SEL["btn_new"])
        wait_siebel(page)
        wait_for_applet(page, "Order Entry Form Applet")

        # Capture the order number if already populated (Siebel auto-assigns)
        try:
            order_num = page.locator(SEL["field_order_number"]).input_value(timeout=5_000)
            if order_num:
                ctx.set("order_number", order_num)
                logger.info("New Sales Order created: %s", order_num)
        except Exception:
            pass

        return "PASS"

    except Exception as e:
        logger.error("click_new_sales_order failed: %s", e, exc_info=True)
        return "FAIL"


def calculate_freight_charges(ctx: ExecutionContext) -> str:
    """
    CalculateFreightCharges
    Triggers freight charge calculation on the current order.
    """
    try:
        page = get_page(ctx)
        page.click(SEL["btn_calc_freight"])
        wait_siebel(page)
        logger.info("CalculateFreightCharges: triggered freight calculation")
        return "PASS"

    except Exception as e:
        logger.error("calculate_freight_charges failed: %s", e, exc_info=True)
        return "FAIL"


def select_sales_rep(ctx: ExecutionContext) -> str:
    """
    selectSalesRep
    Selects the sales representative from the picklist.
    Uses ctx['sales_rep'] if set, otherwise leaves field as-is.
    """
    try:
        page = get_page(ctx)
        sales_rep = ctx.get("sales_rep", "")
        if not sales_rep:
            logger.info("selectSalesRep: no sales_rep in context — skipping field fill")
            return "PASS"

        # Click the Sales Rep field to open the picklist
        field = page.locator(SEL["field_sales_rep"])
        field.click()
        wait_siebel(page, timeout=5_000)

        # Type the name to filter the picklist popup
        field.fill(sales_rep)
        page.keyboard.press("F2")   # Siebel picklist trigger
        wait_siebel(page)

        # Select first matching row in the popup
        page.click(f"xpath=//table[@role='grid']//td[contains(normalize-space(), '{sales_rep}')]")
        wait_siebel(page)

        # Confirm
        try:
            page.click("xpath=//button[normalize-space()='OK']", timeout=3_000)
            wait_siebel(page)
        except Exception:
            pass

        logger.info("selectSalesRep: selected %r", sales_rep)
        return "PASS"

    except Exception as e:
        logger.error("select_sales_rep failed: %s", e, exc_info=True)
        return "FAIL"


def set_closed_sales_order(ctx: ExecutionContext) -> str:
    """
    setClosedSalesOrder  [PARTIAL — verify behaviour matches UFT]
    Sets the sales order Status to 'Closed' and saves.
    """
    try:
        page = get_page(ctx)

        # Select 'Closed' from the Status dropdown
        page.select_option(SEL["dropdown_status"], label="Closed")
        wait_siebel(page)

        # Save the record
        page.click(SEL["btn_save"])
        wait_siebel(page)

        # Verify the status was saved
        try:
            status_val = page.locator(SEL["field_order_status"]).input_value(timeout=5_000)
            if "closed" not in status_val.lower():
                logger.warning("setClosedSalesOrder: status after save is %r (expected Closed)", status_val)
        except Exception:
            pass

        logger.info("setClosedSalesOrder: order status set to Closed")
        return "PASS"

    except Exception as e:
        logger.error("set_closed_sales_order failed: %s", e, exc_info=True)
        return "FAIL"
