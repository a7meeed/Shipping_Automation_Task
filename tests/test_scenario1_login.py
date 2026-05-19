"""
Scenario 1: Verify that user cannot log in with valid but not registered email.

Steps:
  1. Go to https://www.amazon.eg/
  2. Navigate to sign-in page
  3. Enter a valid but not-registered email
  4. Click Continue
  5. Verify error message is displayed
"""

import time

import pytest
from selenium.webdriver.common.by import By

from pages.home_page import HomePage
from pages.login_page import LoginPage
from utils.logger import log_step, log_info, log_assert


class TestScenario1Login:
    """Test class for Scenario 1 — Login with unregistered email."""

    def test_cannot_login_with_unregistered_email(self, driver):
        """Verify that a valid but unregistered email shows an error message."""

        # Step 1: Go to https://www.amazon.eg/
        log_step(1, "Go to https://www.amazon.eg/")
        home_page = HomePage(driver)
        home_page.goto()

        # Step 2: Navigate to sign-in page via Account link click
        log_step(2, "Navigate to sign-in page via Account link")
        home_page.hover_account_menu()
        home_page.click_element(By.ID, "nav-link-accountList")
        time.sleep(3)

        login_page = LoginPage(driver)

        # Step 3: Verify we're on the sign-in page
        log_step(3, "Verify we're on the sign-in page")
        on_signin = login_page.is_on_signin_page()
        log_assert("Should be on the sign-in page", on_signin)
        assert on_signin, "Should be on the sign-in page"

        # Step 4: Enter a valid but not registered email
        log_step(4, "Enter a valid but not registered email")
        unregistered_email = "test_not_registered_xyz_98765@gmail.com"
        login_page.enter_email(unregistered_email)

        # Step 5: Click Continue
        log_step(5, "Click Continue")
        login_page.click_continue()

        # Step 6: Verify error message is displayed
        log_step(6, "Verify error message is displayed")
        error_displayed = login_page.is_error_displayed()
        log_assert("Error message should be displayed", error_displayed)
        assert error_displayed, "Error message should be displayed"

        error_verified = login_page.verify_unregistered_email_error()
        log_assert("Error should indicate account not found", error_verified)
        assert error_verified, \
            f"Error should indicate account not found. Got: '{login_page.get_page_message()}'"
