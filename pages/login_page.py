"""
LoginPage — Amazon.eg sign-in page interactions.
"""

from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
import time

from pages.base_page import BasePage
from utils.logger import log_info, log_warning, log_error


class LoginPage(BasePage):
    """Page object for the Amazon.eg sign-in page."""

    # ── Locators ──
    # Amazon.eg uses a combined "Sign in or create an account" page
    EMAIL_INPUT = (By.ID, "ap_email")
    EMAIL_LOGIN_INPUT = (By.ID, "ap_email_login")
    CONTINUE_BUTTON = (By.ID, "continue")
    ERROR_MESSAGE = (By.CSS_SELECTOR, ".a-alert-content, #auth-error-message-box .a-list-item")
    SIGN_IN_HEADER = (By.CSS_SELECTOR, "h1")

    def __init__(self, driver: WebDriver):
        super().__init__(driver)

    def goto(self):
        """Navigate to the sign-in page."""
        log_info("Going to sign-in page")
        self.navigate_to("/ap/signin")

    def enter_email(self, email: str):
        """Type an email into the sign-in email input field."""
        log_info(f"Entering email: {email[:5]}***")
        # Amazon.eg may use either #ap_email or #ap_email_login
        for selector_id in ["ap_email", "ap_email_login"]:
            try:
                field = self.find_visible_element(By.ID, selector_id, timeout=5)
                field.clear()
                field.send_keys(email)
                log_info(f"Email entered into #{selector_id}")
                return
            except Exception:
                continue

        # Fallback: any input of type email or text in the form
        log_warning("Primary email fields not found — trying fallback selector")
        field = self.find_visible_element(
            By.CSS_SELECTOR, "input[type='email'], input[type='text'][name*='email']", timeout=5
        )
        field.clear()
        field.send_keys(email)
        log_info("Email entered via fallback selector")

    def click_continue(self):
        """Click the Continue button."""
        log_info("Clicking Continue button")
        self.click_element(*self.CONTINUE_BUTTON)
        time.sleep(3)

    def login_with_email(self, email: str):
        """Enter email and click continue."""
        log_info(f"Logging in with email: {email[:5]}***")
        self.enter_email(email)
        self.click_continue()

    def get_page_message(self) -> str:
        """Get the page message after submitting an unregistered email.
        Amazon.eg may show an error OR a 'Looks like you're new to Amazon' page.
        """
        log_info("Checking for page message / error")
        time.sleep(3)

        # Try error message first
        selectors = [
            (By.CSS_SELECTOR, ".a-alert-content"),
            (By.CSS_SELECTOR, "#auth-error-message-box .a-list-item"),
            (By.CSS_SELECTOR, "#auth-warning-message-box .a-list-item"),
            (By.CSS_SELECTOR, ".a-box-inner .a-alert-heading"),
        ]
        for by, value in selectors:
            try:
                el = self.find_visible_element(by, value, timeout=3)
                msg = el.text.strip()
                log_info(f"Found message via {value}: '{msg[:60]}'")
                return msg
            except Exception:
                continue

        # Try the 'new to Amazon' heading
        try:
            h1 = self.find_visible_element(By.CSS_SELECTOR, "h1", timeout=3)
            msg = h1.text.strip()
            log_info(f"Found heading message: '{msg}'")
            return msg
        except Exception:
            pass

        log_warning("No page message found")
        return ""

    def is_error_displayed(self) -> bool:
        """Check if a message (error or 'new to Amazon') is visible."""
        result = len(self.get_page_message()) > 0
        log_info(f"Error/message displayed: {result}")
        return result

    def verify_unregistered_email_error(self) -> bool:
        """Verify that the user cannot log in — either error or 'new to Amazon' page."""
        message_text = self.get_page_message().lower()
        expected_phrases = [
            "cannot find an account",
            "no account found",
            "incorrect",
            "problem",
            "there was a problem",
            "we cannot find",
            "can't find",
            "new to amazon",
            "looks like",
            "create account",
            "create an account",
            "proceed to create",
        ]
        matched = any(phrase in message_text for phrase in expected_phrases)
        log_info(f"Unregistered email error verified: {matched} (message: '{message_text[:60]}')")
        return matched

    def is_on_signin_page(self) -> bool:
        """Check if we're currently on the sign-in page."""
        url = self.get_current_url()
        result = "/ap/signin" in url or "/ap/register" in url or "openid" in url
        log_info(f"On sign-in page: {result}")
        return result
