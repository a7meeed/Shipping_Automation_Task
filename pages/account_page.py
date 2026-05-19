"""
AccountPage — Handles account-related page verifications.
"""

from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
import time

from pages.base_page import BasePage
from utils.logger import log_info, log_warning


class AccountPage(BasePage):
    """Page object for checking account page access."""

    def __init__(self, driver: WebDriver):
        super().__init__(driver)

    def is_redirected_to_signin(self) -> bool:
        """Check if we've been redirected to the sign-in page."""
        log_info("Checking if redirected to sign-in page")
        time.sleep(2)
        url = self.get_current_url()
        is_signin_url = "/ap/signin" in url or "/ap/register" in url or "openid" in url

        has_email_field = self.is_element_visible(By.ID, "ap_email", timeout=3)
        has_email_login = self.is_element_visible(By.ID, "ap_email_login", timeout=2)

        result = is_signin_url or has_email_field or has_email_login
        log_info(f"Redirected to sign-in: {result} (url_match={is_signin_url}, email_field={has_email_field})")
        return result

    def is_lists_page_visible(self) -> bool:
        """Check if the 'Your Lists' intro screen is visible."""
        log_info("Checking if 'Your Lists' page is visible")
        time.sleep(2)
        url = self.get_current_url()

        is_lists_url = any(kw in url for kw in ["wishlist", "registry", "list"])

        lists_selectors = [
            (By.CSS_SELECTOR, "h1"),
            (By.CSS_SELECTOR, ".wl-list-entry, #wl-list-entry"),
            (By.CSS_SELECTOR, "[class*='wishlist'], [class*='list']"),
        ]
        has_lists_content = False
        for by, value in lists_selectors:
            try:
                el = self.driver.find_element(by, value)
                text = el.text.lower()
                if any(kw in text for kw in ["list", "wish", "create"]):
                    has_lists_content = True
                    log_info(f"Lists content found via '{value}': '{text[:40]}'")
                    break
            except Exception:
                continue

        not_signin = not self.is_redirected_to_signin()
        result = (is_lists_url or has_lists_content) and not_signin
        log_info(f"Lists page visible: {result} (url_match={is_lists_url}, content={has_lists_content}, not_signin={not_signin})")
        return result
