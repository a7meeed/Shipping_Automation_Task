"""
HomePage — Amazon.eg main landing page interactions.
"""

from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
import time

from pages.base_page import BasePage
from utils.logger import log_info, log_click, log_warning, log_error


class HomePage(BasePage):
    """Page object for the Amazon.eg home page."""

    # ── Locators ──
    ACCOUNT_LIST_LINK = (By.ID, "nav-link-accountList")
    CART_LINK = (By.ID, "nav-cart")
    SEARCH_INPUT = (By.ID, "twotabsearchtextbox")

    def __init__(self, driver: WebDriver):
        super().__init__(driver)

    def goto(self):
        """Navigate to the Amazon.eg home page."""
        log_info("Going to Amazon.eg home page")
        self.navigate_to("/")
        self._switch_to_english()

    def _switch_to_english(self):
        """Switch to English if the site loaded in Arabic."""
        try:
            page_source = self.driver.page_source
            if "مرحباً" in page_source or "تسجيل الدخول" in page_source:
                log_info("Page detected in Arabic — switching to English")
                lang_link = self.driver.find_element(
                    By.CSS_SELECTOR, "a[href*='language'], #icp-nav-flyout"
                )
                if lang_link.is_displayed():
                    lang_link.click()
                    time.sleep(2)
                    english_opt = self.driver.find_element(
                        By.CSS_SELECTOR, 'input[value*="en_AE"], input[value*="en_GB"], label:has-text("English")'
                    )
                    if english_opt.is_displayed():
                        english_opt.click()
                        save_btn = self.driver.find_element(
                            By.CSS_SELECTOR, 'input[type="submit"]'
                        )
                        save_btn.click()
                        time.sleep(2)
                        log_info("Switched to English successfully")
            else:
                log_info("Page already in English")
        except Exception:
            log_info("Language switch not needed or not available")

    def hover_account_menu(self):
        """Hover over the 'Hello, sign in Account & Lists' menu."""
        log_info("Hovering over Account & Lists menu")
        self.hover_element(*self.ACCOUNT_LIST_LINK)
        time.sleep(1.5)

    def go_to_todays_deals(self):
        """Click on Today's Deals in the navigation."""
        log_info("Navigating to Today's Deals")
        selectors = [
            (By.LINK_TEXT, "Today's Deals"),
            (By.PARTIAL_LINK_TEXT, "Deals"),
            (By.CSS_SELECTOR, "a[href*='deals'], a[href*='megasale']"),
        ]
        for by, value in selectors:
            try:
                self.click_element(by, value, timeout=5)
                time.sleep(2)
                log_info("Today's Deals page loaded")
                return
            except Exception:
                continue
        log_error("Could not find Today's Deals link")
        raise Exception("Could not find Today's Deals link")

    def go_to_cart(self):
        """Navigate to the shopping cart."""
        log_info("Navigating to Cart")
        self.click_element(*self.CART_LINK)
        time.sleep(2)

    def click_your_orders(self):
        """Hover on Account menu and click 'Your Orders'."""
        log_info("Clicking 'Your Orders' from Account menu")
        self.hover_account_menu()
        selectors = [
            (By.CSS_SELECTOR, "#nav-flyout-ya-orders a"),
            (By.LINK_TEXT, "Your Orders"),
            (By.CSS_SELECTOR, "a[href*='order-history'], a[href*='your-orders']"),
        ]
        for by, value in selectors:
            try:
                self.click_element(by, value, timeout=5)
                time.sleep(2)
                log_info("'Your Orders' page loaded")
                return
            except Exception:
                continue
        # Fallback: click the main account link
        log_warning("Could not find 'Your Orders' — falling back to Account link")
        self.click_element(*self.ACCOUNT_LIST_LINK)
        time.sleep(2)

    def click_your_addresses(self):
        """Hover on Account menu and click 'Your Addresses' (or go via Your Account)."""
        log_info("Clicking 'Your Addresses' from Account menu")
        self.hover_account_menu()
        try:
            self.click_element(By.LINK_TEXT, "Your Account", timeout=3)
            time.sleep(2)
            self.click_element(By.LINK_TEXT, "Your Addresses", timeout=5)
            log_info("'Your Addresses' page loaded")
        except Exception:
            try:
                self.click_element(By.CSS_SELECTOR, "a[href*='addresses']", timeout=5)
                log_info("'Your Addresses' page loaded via CSS selector")
            except Exception:
                log_warning("Could not find 'Your Addresses' — falling back to Account link")
                self.click_element(*self.ACCOUNT_LIST_LINK)
        time.sleep(2)

    def click_your_lists(self):
        """Hover on Account menu and click 'Your Lists'."""
        log_info("Clicking 'Your Lists' from Account menu")
        self.hover_account_menu()
        selectors = [
            (By.LINK_TEXT, "Your Lists"),
            (By.LINK_TEXT, "Your Wish List"),
            (By.CSS_SELECTOR, "a[href*='wishlist'], a[href*='registry']"),
        ]
        for by, value in selectors:
            try:
                self.click_element(by, value, timeout=5)
                time.sleep(2)
                log_info("'Your Lists' page loaded")
                return
            except Exception:
                continue
        log_error("Could not find Your Lists link")
        raise Exception("Could not find Your Lists link")
