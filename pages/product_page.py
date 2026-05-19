"""
ProductPage — Amazon.eg product detail page interactions.
"""

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from selenium.webdriver.remote.webdriver import WebDriver
import time
import re

from pages.base_page import BasePage
from utils.logger import log_info, log_warning, log_error


class ProductPage(BasePage):
    """Page object for an Amazon.eg product detail page."""

    PRODUCT_TITLE = (By.ID, "productTitle")
    ADD_TO_CART_BTN = (By.ID, "add-to-cart-button")

    def __init__(self, driver: WebDriver):
        super().__init__(driver)

    def get_product_title(self) -> str:
        log_info("Getting product title")
        try:
            title = self.find_visible_element(*self.PRODUCT_TITLE, timeout=10)
            text = title.text.strip()
            log_info(f"Product title: '{text[:80]}'")
            return text
        except Exception:
            title = self.find_visible_element(By.CSS_SELECTOR, "#title, .product-title-word-break", timeout=5)
            return title.text.strip()

    def get_product_price(self) -> str:
        log_info("Getting product price")
        selectors = [
            (By.CSS_SELECTOR, "#corePrice_feature_div .a-price .a-offscreen"),
            (By.CSS_SELECTOR, ".a-price .a-offscreen"),
            (By.ID, "priceblock_ourprice"),
            (By.ID, "priceblock_dealprice"),
            (By.CSS_SELECTOR, ".a-color-price"),
        ]
        for by, value in selectors:
            try:
                el = self.find_element(by, value, timeout=3)
                price_text = el.get_attribute("textContent") or el.text
                price = re.sub(r"[^\d.,]", "", price_text).strip()
                if price:
                    log_info(f"Product price: {price}")
                    return price
            except Exception:
                continue
        log_warning("Could not get product price")
        return ""

    def select_variation_by_index(self, index: int):
        log_info(f"Selecting variation at index {index}")
        time.sleep(2)
        variation_selectors = [
            "#variation_color_name li:not(.swatchUnavailable)",
            "#variation_size_name li:not(.swatchUnavailable)",
            "#variation_style_name li:not(.swatchUnavailable)",
            "li[data-defaultasin]",
            ".swatchAvailable",
            "#variation_pattern_name li:not(.swatchUnavailable)",
        ]
        for selector in variation_selectors:
            elements = self.find_elements(By.CSS_SELECTOR, selector)
            if len(elements) > index:
                elements[index].click()
                time.sleep(2)
                log_info(f"Selected variation #{index} via '{selector}'")
                return
        log_warning("No variation options found — single-variant product")

    def set_quantity(self, qty: int):
        log_info(f"Setting quantity to {qty}")
        try:
            select_el = self.driver.find_element(By.CSS_SELECTOR, "select#quantity")
            if select_el.is_displayed():
                Select(select_el).select_by_value(str(qty))
                time.sleep(1)
                log_info(f"Quantity set via native select")
                return
        except Exception:
            pass
        try:
            qty_button = self.driver.find_element(By.CSS_SELECTOR, "#a-autoid-0-announce, span.a-dropdown-prompt")
            if qty_button.is_displayed():
                qty_button.click()
                time.sleep(1)
                self.driver.find_element(By.ID, f"quantity_{qty - 1}").click()
                time.sleep(1)
                log_info(f"Quantity set via custom dropdown")
                return
        except Exception:
            pass
        try:
            qty_input = self.driver.find_element(By.CSS_SELECTOR, "input[name='quantity']")
            qty_input.clear()
            qty_input.send_keys(str(qty))
            time.sleep(1)
            log_info(f"Quantity set via input field")
        except Exception:
            log_error(f"Could not set quantity to {qty}")

    def add_to_cart(self):
        log_info("Adding product to cart")
        try:
            self.driver.find_element(By.ID, "productTitle").click()
            time.sleep(1)
        except Exception:
            pass
        try:
            btn = self.find_visible_element(*self.ADD_TO_CART_BTN, timeout=10)
            self.driver.execute_script("arguments[0].click();", btn)
            log_info("Clicked 'Add to Cart'")
        except Exception:
            try:
                btn = self.find_visible_element(By.CSS_SELECTOR, "input[name='submit.add-to-cart']", timeout=5)
                self.driver.execute_script("arguments[0].click();", btn)
            except Exception:
                log_error("Could not click Add to Cart")
                raise Exception("Could not click Add to Cart button")
        time.sleep(3)
        try:
            no_thanks = self.driver.find_element(By.ID, "attachSiNoCoverage")
            if no_thanks.is_displayed():
                self.driver.execute_script("arguments[0].click();", no_thanks)
                time.sleep(2)
                log_info("Dismissed Protection Plan modal")
        except Exception:
            pass
        try:
            close_icon = self.driver.find_element(By.ID, "attach-warranty-close-icon")
            if close_icon.is_displayed():
                close_icon.click()
                time.sleep(1)
                log_info("Dismissed warranty modal")
        except Exception:
            pass
        time.sleep(2)
        log_info("Product added to cart successfully")
