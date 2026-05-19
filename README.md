# Amazon Egypt Test Automation — Selenium (Python)

A comprehensive end-to-end test automation suite for [Amazon Egypt](https://www.amazon.eg/) built with **Selenium WebDriver**, **pytest**, and **Python**, following the **Page Object Model (POM)** design pattern.

## 📋 Test Scenarios

### Scenario 1: Login with Unregistered Email
- Navigates to Amazon.eg
- Clicks the Account & Lists link to reach the sign-in page
- Enters a valid but unregistered email address
- Clicks Continue
- Verifies that Amazon shows a "Looks like you're new to Amazon" message (confirming the email is not registered)

### Scenario 2: Add to Cart from Today's Deals
- Navigates to Amazon.eg → Today's Deals
- Selects the 2nd department category (via JS click on radio buttons)
- Selects the 1st product from the listing
- Selects the 2nd variation (if available)
- Sets quantity to 2
- Adds to cart (handles Protection Plan modal with JS click)
- Navigates to cart and verifies:
  - ✅ Item name matches
  - ✅ Item price is displayed
  - ✅ Quantity = 2
  - ✅ Subtotal = Price × Quantity

### Scenario 3: Account Page Access Restrictions
- **Your Orders** — Redirects to sign-in page ✅
- **Your Addresses** — Redirects to sign-in page ✅
- **Your Lists** — Accessible without login (shows intro screen) ✅

## 🏗️ Project Structure

```
selenium-tests/
├── pages/
│   ├── __init__.py
│   ├── base_page.py       # Base page with common utilities
│   ├── home_page.py       # Main landing page navigation
│   ├── login_page.py      # Sign-in page interactions
│   ├── deals_page.py      # Today's Deals category/product selection
│   ├── product_page.py    # Product detail page (variations, qty, add to cart)
│   ├── cart_page.py        # Shopping cart verification
│   └── account_page.py    # Account page access checks
├── tests/
│   ├── __init__.py
│   ├── test_scenario1_login.py           # Unregistered email test
│   ├── test_scenario2_cart.py            # Cart item verification test
│   └── test_scenario3_account_pages.py   # Account page access tests
├── conftest.py             # Pytest fixtures (driver setup, screenshot-on-failure)
├── pytest.ini              # Pytest configuration
├── requirements.txt        # Python dependencies
├── reports/                # HTML test reports
├── screenshots/            # Failure screenshots
└── README.md               # This file
```

## 🚀 Getting Started

### Prerequisites
- **Python** ≥ 3.10
- **pip**
- **Google Chrome** (latest)

### Installation

```bash
# Navigate to the selenium-tests directory
cd selenium-tests

# Install dependencies
pip install -r requirements.txt
```

### Running Tests

```bash
# Run all tests with verbose output and HTML report
python -m pytest tests/ -v --html=reports/report.html --self-contained-html

# Run a specific scenario
python -m pytest tests/test_scenario1_login.py -v
python -m pytest tests/test_scenario2_cart.py -v
python -m pytest tests/test_scenario3_account_pages.py -v

# Run with print output visible
python -m pytest tests/ -v -s

# Run in headed mode (visible browser)
# Edit conftest.py and comment out the headless options
```

### Viewing Reports

Open the HTML report in your browser:
```
reports/report.html
```

## ⚙️ Configuration

The `conftest.py` configures:
- **Browser**: Chrome (headless via `--headless=new`)
- **Window Size**: 1920×1080
- **Language**: `en-US` (forces English content)
- **WebDriver**: Auto-managed via `webdriver-manager`
- **Base URL**: `https://www.amazon.eg`
- **Screenshots**: Captured on test failure
- **Timeouts**: Implicit wait of 10s

## 📸 Screenshots on Failure

Screenshots are automatically captured when a test fails and stored in:
```
screenshots/<test_name>_<timestamp>.png
```

## 🔄 Latest Test Results

All 5 tests passing ✅ (as of last run):

| Test | Status |
|------|--------|
| Scenario 1: Login with unregistered email | ✅ PASSED |
| Scenario 2: Add to cart from deals | ✅ PASSED |
| Scenario 3a: Your Orders → sign-in redirect | ✅ PASSED |
| Scenario 3b: Your Addresses → sign-in redirect | ✅ PASSED |
| Scenario 3c: Your Lists → accessible | ✅ PASSED |

## 📦 Dependencies

- `selenium>=4.25.0` — Browser automation
- `pytest>=8.0.0` — Test framework
- `pytest-html>=4.1.0` — HTML report generation
- `webdriver-manager>=4.0.0` — Automatic ChromeDriver management
- `pytest-screenshot-on-failure>=1.0.0` — Screenshot capture on failure
# Shipping_Automation_Task
# Shipping_Automation_Task
