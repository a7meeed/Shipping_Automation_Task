"""
screenshot.py — Screenshot utilities for test failure capture and reporting.
Extracted from conftest.py to keep fixtures clean.
"""

import os
from datetime import datetime

from utils.config import SCREENSHOT_DIR


def take_screenshot(driver, test_name: str) -> str:
    """
    Save a screenshot for a failed test.

    Args:
        driver: The WebDriver instance.
        test_name: Name of the failing test (used in the filename).

    Returns:
        The file path of the saved screenshot, or empty string on failure.
    """
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    safe_name = test_name.replace(" ", "_")[:80]
    screenshot_path = os.path.join(SCREENSHOT_DIR, f"{safe_name}_{timestamp}.png")

    try:
        driver.save_screenshot(screenshot_path)
        print(f"\n📸 Screenshot saved: {screenshot_path}")
        return screenshot_path
    except Exception as e:
        print(f"\n⚠️ Could not save screenshot: {e}")
        return ""


def attach_screenshot_to_report(driver, item, rep):
    """
    Take a screenshot on test failure and attach it to the pytest-html report.

    Args:
        driver: The WebDriver instance (from the test's 'driver' fixture).
        item: The pytest test item.
        rep: The pytest test report object.
    """
    screenshot_path = take_screenshot(driver, item.name)

    if screenshot_path and hasattr(rep, "extras"):
        try:
            import pytest_html
            rep.extras = getattr(rep, "extras", [])
            rep.extras.append(pytest_html.extras.image(screenshot_path))
        except Exception:
            pass
