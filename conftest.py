"""
EBSNovaFramework — root conftest.py
Shared pytest fixtures available to all test suites.
"""

import pytest
import logging
from pathlib import Path

from runner.keyword_runner import KeywordRunner, ExecutionContext

logger = logging.getLogger(__name__)

FRAMEWORK_ROOT = Path(__file__).parent


# ── Session-scoped fixtures ───────────────────────────────────────────────────

@pytest.fixture(scope="session")
def keyword_runner():
    """Single KeywordRunner instance shared across the test session."""
    runner = KeywordRunner()
    logger.info("KeywordRunner initialised (session scope)")
    yield runner
    logger.info("KeywordRunner teardown")


@pytest.fixture(scope="session")
def env(request):
    """
    Target environment name.  Pass via CLI:  pytest --env Test1
    Defaults to 'Test1' if not supplied.
    """
    return request.config.getoption("--env", default="Test1")


@pytest.fixture(scope="session")
def browser_type_launch_args():
    """Extra args passed to playwright browser launch."""
    return {
        "headless": False,   # set True for CI
        "slow_mo": 100,
        "args": ["--disable-web-security", "--ignore-certificate-errors"],
    }


@pytest.fixture(scope="session")
def playwright_browser(browser_type_launch_args):
    """
    Session-scoped Playwright browser.
    Shared across all tests in the session to avoid repeated launches.
    """
    try:
        from playwright.sync_api import sync_playwright
        with sync_playwright() as pw:
            browser = pw.chromium.launch(**browser_type_launch_args)
            logger.info("Playwright Chromium browser launched (session scope)")
            yield browser
            browser.close()
            logger.info("Playwright browser closed")
    except ImportError:
        logger.warning("playwright not installed — browser fixture unavailable")
        yield None


# ── Function-scoped fixtures ──────────────────────────────────────────────────

@pytest.fixture
def ctx(request, env):
    """
    Fresh ExecutionContext for each test function.
    tc_name is derived from the pytest node.
    """
    tc_name = request.node.name
    context = ExecutionContext(tc_name=tc_name, env=env)
    yield context
    # teardown: close Siebel page if one was opened during the test
    page = context.get("siebel_page")
    if page:
        try:
            page.close()
            logger.debug(f"[{tc_name}] Siebel page closed")
        except Exception:
            pass
    if context.variables:
        logger.debug(f"[{tc_name}] captured vars: {list(context.variables.keys())}")


@pytest.fixture
def siebel_page(playwright_browser, ctx):
    """
    Opens a fresh Playwright browser context + page for a Siebel test.
    Stores the page in ctx so keyword functions can access it via get_page(ctx).
    """
    if playwright_browser is None:
        pytest.skip("Playwright not available")
    context = playwright_browser.new_context(ignore_https_errors=True)
    page = context.new_page()
    ctx.set("siebel_page", page)
    ctx.set("siebel_browser_context", context)
    yield page
    try:
        context.close()
    except Exception:
        pass


# ── CLI options ───────────────────────────────────────────────────────────────

def pytest_addoption(parser):
    parser.addoption(
        "--env",
        action="store",
        default="Test1",
        help="Target environment (Test1 | Test2 | Stage1 | Dev | Dev2)",
    )
    parser.addoption(
        "--headless",
        action="store_true",
        default=False,
        help="Run Playwright in headless mode (default: headed)",
    )


# ── Reporting hooks ───────────────────────────────────────────────────────────

def pytest_runtest_logreport(report):
    if report.when == "call":
        status = "PASS" if report.passed else ("FAIL" if report.failed else "SKIP")
        logger.info(f"[{status}] {report.nodeid}")
