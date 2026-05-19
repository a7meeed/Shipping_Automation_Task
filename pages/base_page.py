"""
BasePage — Common functionality shared across all page objects.
Every action is logged for traceability.
"""

from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
import time

from utils.config import BASE_URL, DEFAULT_WAIT_TIMEOUT
from utils.logger import (
    log_navigate, log_click, log_hover, log_find,
    log_wait, log_info, log_warning,
)


class BasePage:
    """Base class for all page objects with common helper methods."""

    def __init__(self, driver: WebDriver):
        self.driver = driver
        self.wait = WebDriverWait(driver, DEFAULT_WAIT_TIMEOUT)
        self.actions = ActionChains(driver)

    def navigate_to(self, path: str = "/"):
        """Navigate to a path relative to the base URL."""
        url = f"{BASE_URL}{path}"
        log_navigate(url)
        self.driver.get(url)
        time.sleep(2)
        log_info(f"Page loaded — Title: {self.driver.title}")

    def find_element(self, by: By, value: str, timeout: int = 10) -> WebElement:
        """Wait for and return a single element."""
        log_find(f"({by}='{value}') timeout={timeout}s")
        return WebDriverWait(self.driver, timeout).until(
            EC.presence_of_element_located((by, value))
        )

    def find_visible_element(self, by: By, value: str, timeout: int = 10) -> WebElement:
        """Wait for and return a visible element."""
        log_wait(f"visible ({by}='{value}')", timeout)
        return WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located((by, value))
        )

    def find_elements(self, by: By, value: str) -> list:
        """Return a list of elements matching the locator."""
        elements = self.driver.find_elements(by, value)
        log_find(f"({by}='{value}') → found {len(elements)} elements")
        return elements

    def click_element(self, by: By, value: str, timeout: int = 10):
        """Wait for element to be clickable and click it."""
        log_click(f"({by}='{value}')")
        element = WebDriverWait(self.driver, timeout).until(
            EC.element_to_be_clickable((by, value))
        )
        element.click()

    def hover_element(self, by: By, value: str, timeout: int = 10):
        """Hover over an element."""
        log_hover(f"({by}='{value}')")
        element = self.find_visible_element(by, value, timeout)
        self.actions.move_to_element(element).perform()
        time.sleep(1)

    def get_text(self, by: By, value: str, timeout: int = 10) -> str:
        """Get the text content of an element."""
        element = self.find_visible_element(by, value, timeout)
        text = element.text.strip()
        log_info(f"Got text from ({by}='{value}'): '{text[:80]}{'...' if len(text) > 80 else ''}'")
        return text

    def is_element_visible(self, by: By, value: str, timeout: int = 3) -> bool:
        """Check if an element is visible within timeout."""
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located((by, value))
            )
            log_info(f"Element visible: ({by}='{value}')")
            return True
        except Exception:
            log_info(f"Element NOT visible: ({by}='{value}')")
            return False

    def get_current_url(self) -> str:
        """Return the current page URL."""
        url = self.driver.current_url
        log_info(f"Current URL: {url}")
        return url
