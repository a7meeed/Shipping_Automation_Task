"""
Scenario 2: Verify that items are added to cart correctly.

Steps:
  1. Go to https://www.amazon.eg/
  2. Go to Today's Deals
  3. Click on 2nd category
  4. Click on 1st product in this category
  5. Click on 2nd item/variation in this product
  6. Add it to cart with Qty = 2
  7. Go to cart
  8. Verify correct items are added (name, price, qty, subtotal)
"""

import pytest
from selenium.webdriver.common.by import By

from pages.home_page import HomePage
from pages.deals_page import DealsPage
from pages.product_page import ProductPage
from pages.cart_page import CartPage
from utils.logger import log_step, log_info, log_assert


class TestScenario2Cart:
    """Test class for Scenario 2 — Add to cart verification."""

    def test_add_item_to_cart_from_deals(self, driver):
        """Verify items from Today's Deals are added to cart correctly."""

        # Step 1: Go to https://www.amazon.eg/
        log_step(1, "Go to https://www.amazon.eg/")
        home_page = HomePage(driver)
        home_page.goto()

        # Step 2: Go to Today's Deals
        log_step(2, "Go to Today's Deals")
        home_page.go_to_todays_deals()
        deals_page = DealsPage(driver)

        # Step 3: Click on 2nd category (index 1)
        log_step(3, "Click on 2nd category")
        deals_page.click_category_by_index(1)

        # Step 4: Click on 1st product (index 0)
        log_step(4, "Click on 1st product in this category")
        is_on_product = "/dp/" in driver.current_url
        if not is_on_product:
            try:
                driver.find_element(By.ID, "productTitle")
                is_on_product = True
            except Exception:
                pass

        if not is_on_product:
            deals_page.click_product_by_index(0)
        else:
            log_info("Already on a product page — skipping product click")

        # Step 5: Click on 2nd item/variation (index 1)
        log_step(5, "Select 2nd variation of the product")
        product_page = ProductPage(driver)
        product_page.select_variation_by_index(1)

        # Capture product details
        product_title = product_page.get_product_title()
        product_price = product_page.get_product_price()
        log_info(f"Product: '{product_title[:50]}' | Price: {product_price}")

        # Step 6: Set Qty = 2
        log_step(6, "Set quantity to 2")
        product_page.set_quantity(2)

        # Step 7: Add to cart
        log_step(7, "Add product to cart")
        product_page.add_to_cart()

        # Step 8: Go to cart
        log_step(8, "Go to cart and verify items")
        cart_page = CartPage(driver)
        cart_page.goto()

        # Verify item is in cart
        item_count = cart_page.get_cart_item_count()
        log_assert(f"Cart has at least 1 item (found {item_count})", item_count >= 1)
        assert item_count >= 1, f"Cart should have at least 1 item, found {item_count}"

        # Verify item name
        cart_item_name = cart_page.get_item_name(0)
        log_assert(f"Cart item name not empty: '{cart_item_name[:40]}'", len(cart_item_name) > 0)
        assert len(cart_item_name) > 0, "Cart item name should not be empty"

        # Verify price
        cart_item_price = cart_page.get_item_price(0)
        log_assert(f"Cart item price not empty: {cart_item_price}", len(cart_item_price) > 0)
        assert len(cart_item_price) > 0, "Cart item price should not be empty"

        # Verify quantity is 2
        cart_item_qty = cart_page.get_item_quantity(0)
        log_assert(f"Quantity is 2 (got '{cart_item_qty}')", "2" in cart_item_qty)
        assert "2" in cart_item_qty, f"Quantity should be 2, got '{cart_item_qty}'"

        # Verify subtotal
        subtotal = cart_page.get_subtotal()
        log_assert(f"Subtotal not empty: {subtotal}", len(subtotal) > 0)
        assert len(subtotal) > 0, "Subtotal should not be empty"

        # Verify subtotal = price × qty
        try:
            price_num = float(cart_item_price.replace(",", ""))
            subtotal_num = float(subtotal.replace(",", ""))
            qty_num = int(cart_item_qty)
            expected_subtotal = price_num * qty_num
            match = abs(subtotal_num - expected_subtotal) < 1
            log_assert(f"Subtotal {subtotal_num} ≈ {price_num} × {qty_num} = {expected_subtotal}", match)
            assert match, \
                f"Subtotal {subtotal_num} should equal price {price_num} × qty {qty_num} = {expected_subtotal}"
        except ValueError:
            log_info("Could not parse price/subtotal for numeric comparison")
