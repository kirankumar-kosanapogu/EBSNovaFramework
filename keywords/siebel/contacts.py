"""
Siebel contacts keywords.
UFT originals: CreateContact
"""

from __future__ import annotations
import logging
from runner.keyword_runner import ExecutionContext
from keywords.siebel.base import SEL, get_page, wait_siebel, wait_for_applet

logger = logging.getLogger(__name__)


def create_contact(ctx: ExecutionContext) -> str:
    """
    CreateContact
    Creates a new Contact record in Siebel.

    Reads from ctx:
      first_name   — contact first name
      last_name    — contact last name  (required)
      phone        — work phone number
      email        — email address
    """
    try:
        page = get_page(ctx)

        # Navigate to Contacts
        page.click(SEL["nav_sitemap"])
        wait_siebel(page)
        page.click(SEL["smap_contacts"])
        wait_siebel(page)

        # Click New in the Contacts list toolbar
        page.click(SEL["btn_new"])
        wait_siebel(page)
        wait_for_applet(page, "Contact Form Applet")

        # Fill contact fields
        first_name = ctx.get("first_name", "")
        last_name  = ctx.get("last_name", "")
        phone      = ctx.get("phone", "")
        email      = ctx.get("email", "")

        if first_name:
            page.fill(SEL["field_first_name"], first_name)
        if last_name:
            page.fill(SEL["field_last_name"], last_name)
        if phone:
            page.fill(SEL["field_phone"], phone)
        if email:
            page.fill(SEL["field_email"], email)

        # Save the contact
        page.click(SEL["btn_save"])
        wait_siebel(page)

        # Capture contact ID
        try:
            contact_id = page.locator("[aria-label='Contact Id']").input_value(timeout=5_000)
            if contact_id:
                ctx.set("contact_id", contact_id)
        except Exception:
            pass

        logger.info(
            "CreateContact: created %s %s",
            first_name, last_name,
        )
        return "PASS"

    except Exception as e:
        logger.error("create_contact failed: %s", e, exc_info=True)
        return "FAIL"
