"""
Siebel session keywords.
UFT originals: Launch_SeibelApplication, Logout_SeibelApplication, LogoutSiebelNativeScreen
"""

from __future__ import annotations
import logging
from runner.keyword_runner import ExecutionContext
from keywords.siebel.base import SEL, get_page, siebel_base_url, wait_siebel

logger = logging.getLogger(__name__)


def launch(ctx: ExecutionContext) -> str:
    """
    Launch_SeibelApplication
    Opens a Playwright browser page, navigates to the Siebel login URL,
    and authenticates using credentials from environment variables.
    """
    try:
        from playwright.sync_api import sync_playwright
        from config.settings import get_credentials

        base_url = siebel_base_url(ctx)
        if not base_url:
            logger.error("Siebel base URL not configured for env: %s", ctx.env)
            return "FAIL"

        creds = get_credentials(ctx.env)
        if not creds["username"]:
            logger.error("No credentials configured for env: %s", ctx.env)
            return "FAIL"

        # Reuse existing page if already in context (avoid double-launch)
        if ctx.get("siebel_page"):
            logger.info("Siebel page already in context — skipping launch")
            return "PASS"

        pw = sync_playwright().start()
        ctx.set("_playwright", pw)
        browser = pw.chromium.launch(
            headless=False,
            args=["--ignore-certificate-errors", "--disable-web-security"],
        )
        bctx = browser.new_context(ignore_https_errors=True)
        page = bctx.new_page()
        ctx.set("siebel_page", page)
        ctx.set("_siebel_browser", browser)
        ctx.set("_siebel_bctx", bctx)

        login_url = f"{base_url}/start.swe?SWECmd=Login&SWECM=S&SRN="
        logger.info("Navigating to Siebel login: %s", login_url)
        page.goto(login_url, wait_until="domcontentloaded", timeout=60_000)
        wait_siebel(page)

        page.fill(SEL["login_username"], creds["username"])
        page.fill(SEL["login_password"], creds["password"])
        page.click(SEL["login_button"])
        wait_siebel(page, timeout=60_000)

        # Confirm login by checking URL changed away from login page
        if "SWECmd=Login" in page.url:
            logger.error("Still on login page after submit — check credentials")
            return "FAIL"

        ctx.set("siebel_base_url", base_url)
        logger.info("Siebel launched and logged in successfully")
        return "PASS"

    except Exception as e:
        logger.error("launch failed: %s", e, exc_info=True)
        return "FAIL"


def logout(ctx: ExecutionContext) -> str:
    """
    Logout_SeibelApplication
    Clicks the Logout button and closes the browser context.
    """
    try:
        page = get_page(ctx)
        page.click(SEL["nav_logout"])
        wait_siebel(page, timeout=15_000)
        logger.info("Siebel logout successful")

        # Clean up browser
        bctx = ctx.get("_siebel_bctx")
        browser = ctx.get("_siebel_browser")
        pw = ctx.get("_playwright")
        if bctx:
            bctx.close()
        if browser:
            browser.close()
        if pw:
            pw.stop()

        ctx.set("siebel_page", None)
        return "PASS"

    except Exception as e:
        logger.error("logout failed: %s", e, exc_info=True)
        return "FAIL"


def logout_native_screen(ctx: ExecutionContext) -> str:
    """
    LogoutSiebelNativeScreen
    Handles logout from the Siebel native screen UI variant.
    Navigates directly to the logout URL endpoint.
    """
    try:
        page = get_page(ctx)
        base_url = siebel_base_url(ctx)
        # Siebel logout via URL is the most reliable across UI variants
        logout_url = f"{base_url}/start.swe?SWECmd=Logoff"
        page.goto(logout_url, wait_until="domcontentloaded", timeout=30_000)
        wait_siebel(page)
        logger.info("Siebel native screen logout via URL successful")

        bctx = ctx.get("_siebel_bctx")
        browser = ctx.get("_siebel_browser")
        pw = ctx.get("_playwright")
        if bctx:
            bctx.close()
        if browser:
            browser.close()
        if pw:
            pw.stop()

        ctx.set("siebel_page", None)
        return "PASS"

    except Exception as e:
        logger.error("logout_native_screen failed: %s", e, exc_info=True)
        return "FAIL"
