"""
conftest.py — Pytest configuration and fixtures for Amazon.eg Selenium tests.
Handles browser setup/teardown, screenshot-on-failure, and shared fixtures.

All utility logic is delegated to the utils/ package.
"""

import time

import pytest

from utils.driver_factory import create_chrome_driver
from utils.screenshot import take_screenshot, attach_screenshot_to_report
from utils.logger import log_test_start, log_test_end, log_info, log_error, log_screenshot


def pytest_addoption(parser):
    """Add custom CLI options."""
    parser.addoption(
        "--headed", action="store_true", default=False,
        help="Run tests in headed (visible) browser mode"
    )


@pytest.fixture(scope="function")
def driver(request):
    """
    Create a Chrome WebDriver instance for each test.
    Automatically takes a screenshot on test failure.
    """
    test_name = request.node.name

    log_test_start(test_name)
    log_info(f"Creating Chrome WebDriver (headed={request.config.getoption('--headed')})")

    headed = request.config.getoption("--headed")
    browser = create_chrome_driver(headed=headed)

    log_info("WebDriver created successfully")

    start_time = time.time()

    yield browser

    duration = time.time() - start_time

    # ── Screenshot on failure ──
    if hasattr(request.node, "rep_call") and request.node.rep_call.failed:
        log_error(f"Test FAILED: {test_name}")
        screenshot_path = take_screenshot(browser, test_name)
        if screenshot_path:
            log_screenshot(screenshot_path)
        log_test_end(test_name, "failed", duration)
    else:
        log_test_end(test_name, "passed", duration)

    log_info("Closing WebDriver")
    browser.quit()


@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """
    Hook to capture test result for screenshot-on-failure logic.
    Attaches the result to the test item so the fixture can access it.
    """
    import pluggy
    outcome = yield
    rep = outcome.get_result()
    setattr(item, f"rep_{rep.when}", rep)

    # Attach screenshot to HTML report if test failed
    if rep.when == "call" and rep.failed:
        driver = item.funcargs.get("driver")
        if driver:
            attach_screenshot_to_report(driver, item, rep)
