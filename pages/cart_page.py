"""
CartPage — Amazon.eg shopping cart page interactions.
"""

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.remote.webdriver import WebDriver
import re
import time

from pages.base_page import BasePage
from utils.logger import log_info, log_warning, log_error


class CartPage(BasePage):
    """Page object for the Amazon.eg shopping cart page."""

    # ── Locators ──
    CART_ITEMS = (By.CSS_SELECTOR, "[data-asin], .sc-list-item")
    SUBTOTAL = (By.CSS_SELECTOR, "#sc-subtotal-amount-activecart")

    def __init__(self, driver: WebDriver):
        super().__init__(driver)

    def goto(self):
        """Navigate directly to the cart page."""
        log_info("Going to Cart page")
        self.navigate_to("/cart")

    def get_cart_item_count(self) -> int:
        """Get the number of items in the cart."""
        time.sleep(2)
        items = self.find_elements(*self.CART_ITEMS)
        count = len(items)
        log_info(f"Cart item count: {count}")
        return count

    def get_item_name(self, index: int = 0) -> str:
        """Get the name of a cart item by index."""
        log_info(f"Getting name of cart item #{index}")
        items = self.find_elements(*self.CART_ITEMS)
        if len(items) <= index:
            log_warning(f"Cart item #{index} not found (only {len(items)} items)")
            return ""
        item = items[index]
        name_selectors = [
            ".sc-product-title .a-truncate-cut",
            ".sc-product-title",
            "a.sc-product-link span",
            ".sc-item-title-text",
        ]
        for selector in name_selectors:
            try:
                name_el = item.find_element(By.CSS_SELECTOR, selector)
                text = name_el.text.strip()
                if text:
                    log_info(f"Cart item #{index} name: '{text[:60]}'")
                    return text
            except Exception:
                continue
        log_warning(f"Could not get name for cart item #{index}")
        return ""

    def get_item_price(self, index: int = 0) -> str:
        """Get the price of a cart item by index."""
        log_info(f"Getting price of cart item #{index}")
        items = self.find_elements(*self.CART_ITEMS)
        if len(items) <= index:
            return ""
        item = items[index]
        price_selectors = [
            ".sc-product-price",
            ".sc-item-price .a-offscreen",
            ".a-price .a-offscreen",
        ]
        for selector in price_selectors:
            try:
                price_el = item.find_element(By.CSS_SELECTOR, selector)
                price_text = price_el.get_attribute("textContent") or price_el.text
                price = re.sub(r"[^\d.,]", "", price_text).strip()
                if price:
                    log_info(f"Cart item #{index} price: {price}")
                    return price
            except Exception:
                continue
        log_warning(f"Could not get price for cart item #{index}")
        return ""

    def get_item_quantity(self, index: int = 0) -> str:
        """Get the quantity of a cart item by index."""
        log_info(f"Getting quantity of cart item #{index}")
        items = self.find_elements(*self.CART_ITEMS)
        if len(items) <= index:
            return ""
        item = items[index]
        qty_selectors = [
            ".a-dropdown-prompt",
            "select.a-native-dropdown",
            "input[name*='quantity']",
        ]
        for selector in qty_selectors:
            try:
                el = item.find_element(By.CSS_SELECTOR, selector)
                text = el.text.strip() or el.get_attribute("value") or ""
                if text:
                    log_info(f"Cart item #{index} quantity: {text}")
                    return text
            except Exception:
                continue
        log_warning(f"Could not get quantity for cart item #{index}")
        return ""

    def get_subtotal(self) -> str:
        """Get the cart subtotal."""
        log_info("Getting cart subtotal")
        try:
            el = self.find_visible_element(*self.SUBTOTAL, timeout=5)
            text = el.text
            subtotal = re.sub(r"[^\d.,]", "", text).strip()
            log_info(f"Cart subtotal: {subtotal}")
            return subtotal
        except Exception:
            try:
                el = self.find_element(
                    By.CSS_SELECTOR,
                    "#sc-subtotal-amount-activecart .a-price .a-offscreen",
                    timeout=5
                )
                text = el.get_attribute("textContent") or el.text
                subtotal = re.sub(r"[^\d.,]", "", text).strip()
                log_info(f"Cart subtotal (fallback): {subtotal}")
                return subtotal
            except Exception:
                log_warning("Could not get cart subtotal")
                return ""

    def set_item_quantity(self, index: int, qty: int):
        """Change the quantity of a cart item."""
        log_info(f"Setting cart item #{index} quantity to {qty}")
        items = self.find_elements(*self.CART_ITEMS)
        if len(items) <= index:
            log_warning(f"Cart item #{index} not found for quantity change")
            return
        item = items[index]
        try:
            dropdown = item.find_element(By.CSS_SELECTOR, ".a-dropdown-container .a-dropdown-prompt")
            dropdown.click()
            time.sleep(1)
            option = self.driver.find_element(By.ID, f"quantity_{qty - 1}")
            option.click()
            time.sleep(3)
            log_info(f"Quantity set to {qty} via dropdown")
        except Exception:
            try:
                select_el = item.find_element(By.CSS_SELECTOR, "select[name*='quantity']")
                Select(select_el).select_by_value(str(qty))
                time.sleep(3)
                log_info(f"Quantity set to {qty} via select element")
            except Exception:
                log_error(f"Could not change quantity for item {index}")
