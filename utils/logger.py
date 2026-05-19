"""
logger.py — Centralized logging for the Selenium test suite.

Provides:
  - Console output with colors for live monitoring
  - File output with full details for post-run analysis
  - Per-test log files for easy debugging
"""

import os
import sys
import logging
from datetime import datetime

from utils.config import PROJECT_ROOT


# ── Log directory ──
LOG_DIR = os.path.join(PROJECT_ROOT, "logs")
os.makedirs(LOG_DIR, exist_ok=True)


# ── ANSI color codes for console output ──
class Colors:
    RESET = "\033[0m"
    BOLD = "\033[1m"
    DIM = "\033[2m"

    RED = "\033[91m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    BLUE = "\033[94m"
    MAGENTA = "\033[95m"
    CYAN = "\033[96m"
    WHITE = "\033[97m"
    GRAY = "\033[90m"


# ── Icons for log levels ──
LEVEL_ICONS = {
    "DEBUG": f"{Colors.GRAY}🔍",
    "INFO": f"{Colors.CYAN}▶",
    "WARNING": f"{Colors.YELLOW}⚠️",
    "ERROR": f"{Colors.RED}❌",
    "CRITICAL": f"{Colors.RED}{Colors.BOLD}🔥",
}

# ── Icons for action types ──
ACTION_ICONS = {
    "navigate": f"{Colors.BLUE}🌐",
    "click": f"{Colors.GREEN}🖱️",
    "type": f"{Colors.MAGENTA}⌨️",
    "hover": f"{Colors.CYAN}👆",
    "wait": f"{Colors.YELLOW}⏳",
    "find": f"{Colors.GRAY}🔎",
    "assert": f"{Colors.GREEN}✅",
    "screenshot": f"{Colors.MAGENTA}📸",
    "test_start": f"{Colors.BOLD}{Colors.CYAN}🧪",
    "test_pass": f"{Colors.BOLD}{Colors.GREEN}✅",
    "test_fail": f"{Colors.BOLD}{Colors.RED}❌",
    "test_skip": f"{Colors.BOLD}{Colors.YELLOW}⏭️",
    "step": f"{Colors.WHITE}📋",
    "info": f"{Colors.CYAN}ℹ️",
    "warning": f"{Colors.YELLOW}⚠️",
    "error": f"{Colors.RED}❌",
}


class ColoredConsoleFormatter(logging.Formatter):
    """Custom formatter that adds colors and icons to console output."""

    def format(self, record):
        timestamp = datetime.fromtimestamp(record.created).strftime("%H:%M:%S.%f")[:-3]
        level = record.levelname

        # Get icon for the level
        icon = LEVEL_ICONS.get(level, "")

        # Check if record has an action type for a specific icon
        action = getattr(record, "action", None)
        if action and action in ACTION_ICONS:
            icon = ACTION_ICONS[action]

        # Build the colored message
        msg = record.getMessage()

        # Color the level name
        level_colors = {
            "DEBUG": Colors.GRAY,
            "INFO": Colors.CYAN,
            "WARNING": Colors.YELLOW,
            "ERROR": Colors.RED,
            "CRITICAL": Colors.RED + Colors.BOLD,
        }
        level_color = level_colors.get(level, Colors.WHITE)

        formatted = (
            f"{Colors.DIM}{timestamp}{Colors.RESET} "
            f"{icon} "
            f"{level_color}{msg}{Colors.RESET}"
        )

        return formatted


class FileFormatter(logging.Formatter):
    """Clean formatter for log files (no ANSI colors)."""

    def format(self, record):
        timestamp = datetime.fromtimestamp(record.created).strftime(
            "%Y-%m-%d %H:%M:%S.%f"
        )[:-3]
        level = record.levelname.ljust(8)
        action = getattr(record, "action", "general")
        msg = record.getMessage()
        return f"[{timestamp}] [{level}] [{action:>12}] {msg}"


def setup_logger(name: str = "selenium_tests") -> logging.Logger:
    """
    Create and configure the main test logger.

    Returns a logger with:
      - Console handler (colored, for live monitoring)
      - File handler (detailed, for post-run analysis)
    """
    logger = logging.getLogger(name)

    # Avoid adding handlers multiple times
    if logger.handlers:
        return logger

    logger.setLevel(logging.DEBUG)

    # ── Console handler — live output ──
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setLevel(logging.INFO)
    console_handler.setFormatter(ColoredConsoleFormatter())
    logger.addHandler(console_handler)

    # ── File handler — full session log ──
    session_timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    log_file = os.path.join(LOG_DIR, f"test_session_{session_timestamp}.log")
    file_handler = logging.FileHandler(log_file, encoding="utf-8")
    file_handler.setLevel(logging.DEBUG)
    file_handler.setFormatter(FileFormatter())
    logger.addHandler(file_handler)

    # Log the session start
    logger.info(
        f"{'=' * 60}",
        extra={"action": "info"},
    )
    logger.info(
        f"Test session started — Log file: {log_file}",
        extra={"action": "info"},
    )
    logger.info(
        f"{'=' * 60}",
        extra={"action": "info"},
    )

    return logger


# ── Singleton logger instance ──
log = setup_logger()


# ── Convenience methods for action-specific logging ──
def log_navigate(url: str):
    """Log a navigation action."""
    log.info(f"Navigating to: {url}", extra={"action": "navigate"})


def log_click(element_desc: str):
    """Log a click action."""
    log.info(f"Clicking: {element_desc}", extra={"action": "click"})


def log_type(element_desc: str, text: str):
    """Log a text input action."""
    masked = text[:3] + "***" if len(text) > 3 else text
    log.info(f"Typing into {element_desc}: '{masked}'", extra={"action": "type"})


def log_hover(element_desc: str):
    """Log a hover action."""
    log.info(f"Hovering over: {element_desc}", extra={"action": "hover"})


def log_wait(element_desc: str, timeout: int):
    """Log a wait action."""
    log.debug(f"Waiting for: {element_desc} (timeout={timeout}s)", extra={"action": "wait"})


def log_find(element_desc: str):
    """Log an element search."""
    log.debug(f"Finding element: {element_desc}", extra={"action": "find"})


def log_step(step_num: int, description: str):
    """Log a test step."""
    log.info(f"Step {step_num}: {description}", extra={"action": "step"})


def log_assert(description: str, passed: bool = True):
    """Log an assertion."""
    status = "PASSED" if passed else "FAILED"
    level = logging.INFO if passed else logging.ERROR
    log.log(level, f"Assert {status}: {description}", extra={"action": "assert"})


def log_test_start(test_name: str):
    """Log the start of a test."""
    log.info(f"{'─' * 50}", extra={"action": "info"})
    log.info(f"STARTING TEST: {test_name}", extra={"action": "test_start"})
    log.info(f"{'─' * 50}", extra={"action": "info"})


def log_test_end(test_name: str, status: str, duration: float = 0):
    """Log the end of a test."""
    action = {
        "passed": "test_pass",
        "failed": "test_fail",
        "skipped": "test_skip",
    }.get(status, "info")

    duration_str = f" ({duration:.2f}s)" if duration else ""
    log.info(
        f"TEST {status.upper()}: {test_name}{duration_str}",
        extra={"action": action},
    )
    log.info(f"{'─' * 50}", extra={"action": "info"})


def log_screenshot(path: str):
    """Log a screenshot capture."""
    log.info(f"Screenshot saved: {path}", extra={"action": "screenshot"})


def log_error(message: str):
    """Log an error."""
    log.error(message, extra={"action": "error"})


def log_warning(message: str):
    """Log a warning."""
    log.warning(message, extra={"action": "warning"})


def log_info(message: str):
    """Log general info."""
    log.info(message, extra={"action": "info"})
