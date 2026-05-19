"""
Scenario 3: Verify account pages access without login.

Steps:
  1. Go to https://www.amazon.eg/
  2. Hover on "Hello, sign in Account & Lists"
  3. Select "Your Orders" → verify redirected to sign-in
  4. Select "Your Addresses" → verify redirected to sign-in
  5. Select "Your Lists" → verify intro screen is visible (no redirect)
"""

import pytest
from pages.home_page import HomePage
from pages.account_page import AccountPage
from utils.logger import log_step, log_info, log_assert


class TestScenario3AccountPages:
    """Test class for Scenario 3 — Account pages access without login."""

    def test_your_orders_requires_login(self, driver):
        """Verify 'Your Orders' redirects to sign-in when not logged in."""

        # Step 1: Go to https://www.amazon.eg/
        log_step(1, "Go to https://www.amazon.eg/")
        home_page = HomePage(driver)
        home_page.goto()
        account_page = AccountPage(driver)

        # Step 2-3: Hover on Account menu and click "Your Orders"
        log_step(2, "Click 'Your Orders' from Account menu")
        home_page.click_your_orders()

        # Step 3: Verify redirected to sign-in
        log_step(3, "Verify redirected to sign-in page")
        redirected = account_page.is_redirected_to_signin()
        log_assert("User redirected to sign-in for orders", redirected)
        assert redirected, \
            "User should be redirected to sign-in when trying to view orders"

    def test_your_addresses_requires_login(self, driver):
        """Verify 'Your Addresses' redirects to sign-in when not logged in."""

        # Step 1: Go to https://www.amazon.eg/
        log_step(1, "Go to https://www.amazon.eg/")
        home_page = HomePage(driver)
        home_page.goto()
        account_page = AccountPage(driver)

        # Step 2: Hover on Account menu and click "Your Addresses"
        log_step(2, "Click 'Your Addresses' from Account menu")
        home_page.click_your_addresses()

        # Step 3: Verify redirected to sign-in
        log_step(3, "Verify redirected to sign-in page")
        redirected = account_page.is_redirected_to_signin()
        log_assert("User redirected to sign-in for addresses", redirected)
        assert redirected, \
            "User should be redirected to sign-in when trying to view addresses"

    def test_your_lists_visible_without_login(self, driver):
        """Verify 'Your Lists' intro screen is visible without login."""

        # Step 1: Go to https://www.amazon.eg/
        log_step(1, "Go to https://www.amazon.eg/")
        home_page = HomePage(driver)
        home_page.goto()
        account_page = AccountPage(driver)

        # Step 2: Hover on Account menu and click "Your Lists"
        log_step(2, "Click 'Your Lists' from Account menu")
        home_page.click_your_lists()

        # Step 3: Verify the lists intro screen is visible
        log_step(3, "Verify lists intro screen is visible (no sign-in redirect)")
        lists_visible = account_page.is_lists_page_visible()
        log_assert("Lists intro screen visible without login", lists_visible)
        assert lists_visible, \
            "User should be able to see the Your Lists intro screen without logging in"
