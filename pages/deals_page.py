"""
DealsPage — Amazon.eg Today's Deals page interactions.
"""

from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
import time

from pages.base_page import BasePage
from utils.logger import log_info, log_warning, log_error


class DealsPage(BasePage):
    """Page object for the Amazon.eg Today's Deals page."""

    def __init__(self, driver: WebDriver):
        super().__init__(driver)

    def click_category_by_index(self, index: int):
        """Click a deal category by index (0-based)."""
        log_info(f"Clicking deal category at index {index}")
        time.sleep(3)

        dept_spans = self.find_elements(
            By.CSS_SELECTOR, "#leftNavContainer .a-list-item span.a-size-small"
        )
        if len(dept_spans) > index + 1:
            self.driver.execute_script("arguments[0].click();", dept_spans[index + 1])
            time.sleep(3)
            log_info(f"Clicked category #{index} via department spans")
            return

        dept_radios = self.find_elements(
            By.CSS_SELECTOR, "#leftNavContainer input[type='radio']"
        )
        if len(dept_radios) > index + 1:
            self.driver.execute_script("arguments[0].click();", dept_radios[index + 1])
            time.sleep(3)
            log_info(f"Clicked category #{index} via radio buttons")
            return

        product_links = self.find_elements(By.CSS_SELECTOR, "a[href*='/dp/']")
        if len(product_links) > index:
            product_links[index].click()
            time.sleep(3)
            log_info(f"Clicked product #{index} directly (no categories)")
            return

        log_error(f"Could not find category at index {index}")
        raise Exception(f"Could not find category at index {index}")

    def click_product_by_index(self, index: int):
        """Click a product by index (0-based)."""
        log_info(f"Clicking product at index {index}")
        time.sleep(3)

        selectors = [
            "a[href*='/dp/']",
            ".a-link-normal[href*='/dp/']",
            ".DealContent-module a",
            "a[href*='/gp/product/']",
            ".dealTile a[href*='/dp/']",
        ]
        for selector in selectors:
            elements = self.find_elements(By.CSS_SELECTOR, selector)
            if len(elements) > index:
                elements[index].click()
                time.sleep(3)
                log_info(f"Clicked product #{index} via '{selector}'")
                return

        log_error(f"Could not find product at index {index}")
        raise Exception(f"Could not find product at index {index}")
