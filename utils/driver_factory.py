"""
driver_factory.py — WebDriver creation logic extracted from conftest.py.
Provides a single factory function to create configured Chrome drivers.
"""

from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from utils.config import (
    DEFAULT_CHROME_ARGS,
    DEFAULT_CHROME_PREFS,
    IMPLICIT_WAIT,
    PAGE_LOAD_TIMEOUT,
)


def create_chrome_driver(headed: bool = False) -> webdriver.Chrome:
    """
    Create and return a fully configured Chrome WebDriver instance.

    Args:
        headed: If True, run in visible browser mode. If False, run headless.

    Returns:
        A configured Chrome WebDriver instance.
    """
    chrome_options = Options()

    # Headless by default unless headed is True
    if not headed:
        chrome_options.add_argument("--headless=new")

    # Apply standard arguments
    for arg in DEFAULT_CHROME_ARGS:
        chrome_options.add_argument(arg)

    # Apply preferences
    chrome_options.add_experimental_option("prefs", DEFAULT_CHROME_PREFS)

    # Initialize the driver using Selenium's built-in Manager
    browser = webdriver.Chrome(options=chrome_options)
    browser.implicitly_wait(IMPLICIT_WAIT)
    browser.set_page_load_timeout(PAGE_LOAD_TIMEOUT)

    return browser
