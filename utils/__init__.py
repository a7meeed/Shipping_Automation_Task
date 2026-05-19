"""
utils — Shared utilities for the Amazon.eg Selenium test suite.

Modules:
    config          Centralized configuration constants
    driver_factory  WebDriver creation logic
    waits           Custom wait helper functions
    screenshot      Screenshot-on-failure utilities
    logger          Centralized logging with colored console & file output
"""

from utils.config import BASE_URL, SCREENSHOT_DIR, DEFAULT_WAIT_TIMEOUT
from utils.driver_factory import create_chrome_driver
from utils.waits import wait_for_element, wait_for_visible, wait_for_clickable, is_element_visible
from utils.screenshot import take_screenshot, attach_screenshot_to_report
from utils.logger import (
    log, log_navigate, log_click, log_type, log_hover,
    log_wait, log_find, log_step, log_assert,
    log_test_start, log_test_end, log_screenshot,
    log_error, log_warning, log_info,
)
