"""
waits.py — Reusable wait helper functions for Selenium tests.
These are standalone functions (not tied to a page object) that can be used
anywhere a WebDriver instance is available.
"""

from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By

from utils.config import DEFAULT_WAIT_TIMEOUT


def wait_for_element(
    driver: WebDriver, by: By, value: str, timeout: int = DEFAULT_WAIT_TIMEOUT
) -> WebElement:
    """Wait for an element to be present in the DOM and return it."""
    return WebDriverWait(driver, timeout).until(
        EC.presence_of_element_located((by, value))
    )


def wait_for_visible(
    driver: WebDriver, by: By, value: str, timeout: int = DEFAULT_WAIT_TIMEOUT
) -> WebElement:
    """Wait for an element to be visible on the page and return it."""
    return WebDriverWait(driver, timeout).until(
        EC.visibility_of_element_located((by, value))
    )


def wait_for_clickable(
    driver: WebDriver, by: By, value: str, timeout: int = DEFAULT_WAIT_TIMEOUT
) -> WebElement:
    """Wait for an element to be clickable and return it."""
    return WebDriverWait(driver, timeout).until(
        EC.element_to_be_clickable((by, value))
    )


def is_element_visible(
    driver: WebDriver, by: By, value: str, timeout: int = 3
) -> bool:
    """Check if an element is visible within the given timeout."""
    try:
        WebDriverWait(driver, timeout).until(
            EC.visibility_of_element_located((by, value))
        )
        return True
    except Exception:
        return False
