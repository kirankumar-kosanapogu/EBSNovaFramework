"""
Siebel Playwright base utilities.
Shared by all siebel keyword modules.

Responsibilities:
  - Browser/page lifecycle via ExecutionContext
  - UFT locator strategy → Playwright selector translation
  - Siebel-specific wait helpers (SWE async rendering)
  - URL builder
"""

from __future__ import annotations

import logging
import re
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from playwright.sync_api import Page

from runner.keyword_runner import ExecutionContext

logger = logging.getLogger(__name__)

# ── Siebel Playwright selectors not in FL_Props ───────────────────────────────
# Standard Siebel Open UI patterns used across multiple keywords

SEL = {
    # Login page
    "login_username":   "[name='SWEUserName']",
    "login_password":   "[name='SWEPassword']",
    "login_button":     "[name='SWESubmitButton']",

    # Top navigation
    "nav_sitemap":      "[title='Site Map']",
    "nav_logout":       "xpath=//button[text()='Logout']",
    "nav_home":         "#SC_HOME",

    # Toolbar / applet buttons (Siebel Open UI pattern)
    "btn_new":          "xpath=//button[@title[contains(.,'New')]]",
    "btn_save":         "xpath=//button[@title[contains(.,'Save')]]",
    "btn_query":        "xpath=//button[@title[contains(.,'Query')]]",

    # Sales Order sitemap links
    "smap_sales_order": "xpath=(//a[@rn='Sitemap.Sales Order Screen'])[1]",
    "smap_orders_list": "xpath=(//a[@rn='Sitemap.Order Entry - My Orders View (Sales)'])[1]",

    # Order wizard next buttons
    "btn_line_items_next": "xpath=//button[@title[contains(.,'Next')] and ancestor::*[@id[contains(.,'LineItems')]]]",
    "btn_shipping_next":   "xpath=//button[@title[contains(.,'Next')] and ancestor::*[@id[contains(.,'Shipping')]]]",

    # Verify button
    "btn_verify":          "xpath=//button[@title[contains(.,'Verify')]]",

    # Receipt dialog
    "btn_receipt_yes":     "xpath=//button[normalize-space()='Yes']",

    # Order form fields
    "field_order_number":  "[aria-label='Order #']",
    "field_order_status":  "[aria-label='Status']",
    "field_account":       "[aria-label='Account']",
    "field_sales_rep":     "[aria-label='Sales Representative']",
    "field_order_total":   "[aria-label='Grand Total']",

    # Calculate freight
    "btn_calc_freight":    "xpath=//button[@title[contains(.,'Calculate Freight')]]",

    # Set Closed — Order Status dropdown
    "dropdown_status":     "xpath=//select[@aria-label='Status']",

    # Catalog
    "btn_catalog_next":    "xpath=//button[@title='Next']",
    "input_sku_search":    "[aria-label='Part #']",

    # Assets
    "btn_assets_new":      "xpath=//button[@title[contains(.,'New')] and ancestor::*[contains(@id,'Asset')]]",

    # Service Request navigation
    "smap_service_sr":     "xpath=(//a[@rn='Sitemap.Service Request Screen'])[1]",
    "smap_sr_list":        "xpath=(//a[@rn='Sitemap.All Service Requests View'])[1]",

    # SR form fields
    "sr_type":             "#SR-Manual-Type",
    "sr_area":             "#SR-Manual-Area",
    "sr_subarea":          "#SR-Manual-SubArea",
    "sr_desc":             "#SR-manual-DESC",
    "sr_btn_save":         "#SC-manual-saveSR",
    "sr_number_field":     "[aria-label='SR #']",
    "sr_status_field":     "[aria-label='Status']",

    # Tech instructions
    "field_tech_inst":     "[aria-label='Tech Instructions']",

    # Service Order fields
    "field_service_order_num":    "[aria-label='Service Order #']",
    "field_service_order_status": "[aria-label='Status']",

    # Payment
    "btn_payment_new":     "xpath=//button[@title[contains(.,'New')] and ancestor::*[contains(@id,'Payment')]]",
    "field_payment_method":"[aria-label='Payment Method']",
    "field_payment_amount":"[aria-label='Amount']",
    "btn_payment_ok":      "xpath=//button[normalize-space()='OK' and ancestor::*[contains(@class,'payment')]]",

    # Refund
    "btn_generate_refund": "xpath=//button[@title[contains(.,'Refund')]]",

    # Contacts
    "smap_contacts":       "xpath=(//a[@rn='Sitemap.Contacts Screen'])[1]",
    "field_first_name":    "[aria-label='First Name']",
    "field_last_name":     "[aria-label='Last Name']",
    "field_phone":         "[aria-label='Work Phone #']",
    "field_email":         "[aria-label='Email Address']",
}


# ── Locator translation ───────────────────────────────────────────────────────

def _strip_compound(value: str) -> str:
    """UFT locators can be compound: 'primary value, name:=extra'. Take first part."""
    return value.split(",")[0].strip()


def uft_to_playwright(strategy: str, value: str) -> str:
    """Translate a UFT FL_Props locator entry to a Playwright selector string."""
    primary = _strip_compound(value)
    if strategy == "xpath":
        return f"xpath={primary}"
    elif strategy == "html_id":
        return f"#{primary}"
    elif strategy == "acc_name":
        return f'[aria-label="{primary}"]'
    elif strategy == "innertext":
        return f"text={primary}"
    elif strategy == "name":
        return f'[name="{primary}"]'
    else:
        # fallback — return raw value and let Playwright try
        return primary


def loc(key: str) -> str:
    """
    Return a Playwright selector for a named locator.
    Checks SEL dict first (Phase 1 curated), then falls back to
    SIEBEL_LOCATORS from the generated FL_Props file.
    """
    if key in SEL:
        return SEL[key]
    try:
        from locators.siebel_props_locators import SIEBEL_LOCATORS
        entry = SIEBEL_LOCATORS[key]
        return uft_to_playwright(entry["strategy"], entry["value"])
    except (ImportError, KeyError):
        raise KeyError(f"Locator not found: {key!r}")


# ── Page accessor ─────────────────────────────────────────────────────────────

def get_page(ctx: ExecutionContext) -> "Page":
    """Return the Playwright Page stored in context. Raises if not launched."""
    page = ctx.get("siebel_page")
    if page is None:
        raise RuntimeError(
            "Siebel page not in context. "
            "Call Launch_SeibelApplication (or TCEBSLogin) first."
        )
    return page


# ── URL helpers ───────────────────────────────────────────────────────────────

def siebel_base_url(ctx: ExecutionContext) -> str:
    """Get the Siebel base URL for the current environment."""
    try:
        from config.settings import get_url
        url = get_url("siebel", ctx.env)
        if url:
            return url.rstrip("/")
    except Exception:
        pass
    # fallback — read from context (set during launch)
    return ctx.get("siebel_base_url", "")


def siebel_view_url(ctx: ExecutionContext, view: str) -> str:
    """Build a SWECmd=GotoView URL for direct navigation."""
    base = siebel_base_url(ctx)
    view_encoded = view.replace(" ", "+")
    return f"{base}/start.swe?SWECmd=GotoView&SWEView={view_encoded}"


# ── Siebel wait helpers ───────────────────────────────────────────────────────

def wait_siebel(page: "Page", timeout: int = 30_000) -> None:
    """
    Wait for Siebel Open UI to finish async rendering.
    Strategy: wait for network idle + absence of Siebel's loading spinner.
    """
    try:
        page.wait_for_load_state("networkidle", timeout=timeout)
    except Exception:
        pass  # timeout is acceptable — page may already be loaded
    # Also wait for Siebel's own loading indicator to disappear
    try:
        page.wait_for_selector(
            "xpath=//div[contains(@class,'siebui-busy')]",
            state="hidden",
            timeout=10_000,
        )
    except Exception:
        pass


def wait_for_applet(page: "Page", applet_name: str, timeout: int = 15_000) -> None:
    """Wait until a named Siebel applet is visible."""
    try:
        page.wait_for_selector(
            f"xpath=//*[@aria-label='{applet_name}']",
            state="visible",
            timeout=timeout,
        )
    except Exception:
        logger.debug(f"Applet not found within timeout: {applet_name!r}")
