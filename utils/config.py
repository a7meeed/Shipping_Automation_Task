"""
config.py — Centralized configuration constants for the Selenium test suite.
All shared settings (URLs, timeouts, directories) live here.
"""

import os

# ── Base URL ──
BASE_URL = "https://www.amazon.eg"

# ── Timeout Settings (seconds) ──
IMPLICIT_WAIT = 10
PAGE_LOAD_TIMEOUT = 30
DEFAULT_WAIT_TIMEOUT = 15

# ── Directory Paths ──
PROJECT_ROOT = os.path.dirname(os.path.dirname(__file__))
SCREENSHOT_DIR = os.path.join(PROJECT_ROOT, "screenshots")
REPORTS_DIR = os.path.join(PROJECT_ROOT, "reports")

# Ensure directories exist
os.makedirs(SCREENSHOT_DIR, exist_ok=True)
os.makedirs(REPORTS_DIR, exist_ok=True)

# ── Chrome Options ──
DEFAULT_CHROME_ARGS = [
    "--window-size=1920,1080",
    "--no-sandbox",
    "--disable-dev-shm-usage",
    "--disable-gpu",
    "--lang=en-US",
    "--accept-lang=en-US,en",
]

DEFAULT_CHROME_PREFS = {
    "intl.accept_languages": "en-US,en"
}
