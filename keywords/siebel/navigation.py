"""
Siebel navigation keywords.
UFT originals: NavigateToContact360, NavigateToSR
"""

from __future__ import annotations
import logging
from runner.keyword_runner import ExecutionContext
from keywords.siebel.base import SEL, get_page, siebel_view_url, wait_siebel, wait_for_applet

logger = logging.getLogger(__name__)


def navigate_to_contact_360(ctx: ExecutionContext) -> str:
    """
    NavigateToContact360
    Navigates to the SC Contact 360 Degree View for the contact in context.
    Uses SWECmd=GotoView for reliable deep navigation.
    """
    try:
        page = get_page(ctx)

        contact_id = ctx.get("contact_id", "")
        if contact_id:
            # Direct URL navigation to the Contact 360 view with row ID
            url = siebel_view_url(ctx, "SC Contact 360 Degree View OUI")
            url += f"&SWERowId0={contact_id}"
            page.goto(url, wait_until="domcontentloaded", timeout=30_000)
        else:
            # Navigate via Site Map
            page.click(SEL["nav_sitemap"])
            wait_siebel(page)
            page.click(SEL["smap_contacts"])
            wait_siebel(page)

        wait_for_applet(page, "SC Contact Form Applet")
        logger.info("Navigated to Contact 360")
        return "PASS"

    except Exception as e:
        logger.error("navigate_to_contact_360 failed: %s", e, exc_info=True)
        return "FAIL"


def navigate_to_sr(ctx: ExecutionContext) -> str:
    """
    NavigateToSR
    Navigates to the Service Requests list view via Site Map.
    If sr_number is in context, queries for that specific SR.
    """
    try:
        page = get_page(ctx)

        # Navigate to SR via Site Map
        page.click(SEL["nav_sitemap"])
        wait_siebel(page)
        page.click(SEL["smap_service_sr"])
        wait_siebel(page)
        page.click(SEL["smap_sr_list"])
        wait_siebel(page)

        # If we have an SR number, query for it
        sr_number = ctx.get("sr_number", "")
        if sr_number:
            page.click(SEL["btn_query"])
            wait_siebel(page)
            page.fill(SEL["sr_number_field"], sr_number)
            page.keyboard.press("Enter")
            wait_siebel(page)

        logger.info("Navigated to Service Requests view")
        return "PASS"

    except Exception as e:
        logger.error("navigate_to_sr failed: %s", e, exc_info=True)
        return "FAIL"
