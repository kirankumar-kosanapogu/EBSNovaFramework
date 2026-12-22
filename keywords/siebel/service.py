"""
Siebel service request keywords.
UFT originals: CreateSerivceRequest, EnterTechInstructionsAndClickNext,
               GetServiceOrderNumberAndStatus
"""

from __future__ import annotations
import logging
from runner.keyword_runner import ExecutionContext
from keywords.siebel.base import SEL, get_page, wait_siebel, wait_for_applet

logger = logging.getLogger(__name__)


def create_service_request(ctx: ExecutionContext) -> str:
    """
    CreateSerivceRequest  (UFT spelling preserved)
    Creates a new Service Request from the Contact 360 view.

    Reads from ctx:
      sr_type     — SR Type dropdown value
      sr_area     — SR Area dropdown value
      sr_subarea  — SR Sub Area dropdown value
      sr_desc     — SR description text
    """
    try:
        page = get_page(ctx)

        # Navigate to SR creation — either via Site Map or New SR button on Contact 360
        try:
            # Try the Contact 360 "New SR" element first (faster path)
            page.click("xpath=//button[@title[contains(.,'New Service Request')]]", timeout=5_000)
        except Exception:
            # Fallback: Site Map → Service → Service Requests → New
            page.click(SEL["nav_sitemap"])
            wait_siebel(page)
            page.click(SEL["smap_service_sr"])
            wait_siebel(page)
            page.click(SEL["btn_new"])

        wait_siebel(page)

        sr_type    = ctx.get("sr_type", "")
        sr_area    = ctx.get("sr_area", "")
        sr_subarea = ctx.get("sr_subarea", "")
        sr_desc    = ctx.get("sr_desc", "")

        if sr_type:
            page.select_option(SEL["sr_type"], label=sr_type)
            wait_siebel(page, timeout=5_000)
        if sr_area:
            page.select_option(SEL["sr_area"], label=sr_area)
            wait_siebel(page, timeout=5_000)
        if sr_subarea:
            page.select_option(SEL["sr_subarea"], label=sr_subarea)
            wait_siebel(page, timeout=5_000)
        if sr_desc:
            page.fill(SEL["sr_desc"], sr_desc)

        # Submit / Save
        try:
            page.click(SEL["sr_btn_save"], timeout=5_000)
        except Exception:
            page.click(SEL["btn_save"])
        wait_siebel(page)

        # Capture SR number
        try:
            sr_num = page.locator(SEL["sr_number_field"]).input_value(timeout=5_000)
            if sr_num:
                ctx.set("sr_number", sr_num)
                logger.info("CreateServiceRequest: SR %s created", sr_num)
        except Exception:
            pass

        return "PASS"

    except Exception as e:
        logger.error("create_service_request failed: %s", e, exc_info=True)
        return "FAIL"


def enter_tech_instructions(ctx: ExecutionContext) -> str:
    """
    EnterTechInstructionsAndClickNext
    Fills in technician instructions on the SR and advances to the next step.
    Reads ctx['tech_instructions'] for the text to enter.
    """
    try:
        page = get_page(ctx)
        instructions = ctx.get("tech_instructions", "")

        if instructions:
            field = page.locator(SEL["field_tech_inst"])
            field.click()
            field.fill(instructions)
            wait_siebel(page, timeout=5_000)

        # Click the Next button to advance the SR wizard step
        try:
            page.click("xpath=//button[normalize-space()='Next']", timeout=10_000)
        except Exception:
            # Some SR flows use 'Save' instead of 'Next'
            page.click(SEL["btn_save"])
        wait_siebel(page)

        logger.info("EnterTechInstructionsAndClickNext: instructions entered and advanced")
        return "PASS"

    except Exception as e:
        logger.error("enter_tech_instructions failed: %s", e, exc_info=True)
        return "FAIL"


def get_service_order_number_and_status(ctx: ExecutionContext) -> str:
    """
    GetServiceOrderNumberAndStatus
    Reads the service order number and current status from the SR header.
    Stores results in ctx: 'service_order_number', 'service_order_status'.
    """
    try:
        page = get_page(ctx)

        order_num = ""
        order_status = ""

        try:
            order_num = page.locator(SEL["field_service_order_num"]).input_value(timeout=5_000)
        except Exception:
            # Try innerText fallback for read-only fields
            try:
                order_num = page.locator(
                    "xpath=//*[@aria-label='Service Order #']"
                ).inner_text(timeout=3_000).strip()
            except Exception:
                pass

        try:
            order_status = page.locator(SEL["field_service_order_status"]).input_value(timeout=5_000)
        except Exception:
            try:
                order_status = page.locator(
                    "xpath=//*[@aria-label='Status']"
                ).inner_text(timeout=3_000).strip()
            except Exception:
                pass

        ctx.set("service_order_number", order_num)
        ctx.set("service_order_status", order_status)
        logger.info(
            "GetServiceOrderNumberAndStatus: order=%r, status=%r",
            order_num, order_status,
        )
        return "PASS"

    except Exception as e:
        logger.error("get_service_order_number_and_status failed: %s", e, exc_info=True)
        return "FAIL"
