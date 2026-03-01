# conftest.py

import pytest
import os
from datetime import datetime

from base.base_driver import get_driver
from config.config import BASE_URL as DEFAULT_BASE_URL, BROWSER as DEFAULT_BROWSER

def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        action="store",
        default=DEFAULT_BROWSER,
        help="Browser to run tests: chrome / edge / firefox"
    )
    parser.addoption(
        "--base-url",
        action="store",
        default=DEFAULT_BASE_URL,
        help="Base URL for application"
    )

@pytest.fixture
def driver(request):
    browser = request.config.getoption("--browser")
    base_url = request.config.getoption("--base-url")

    driver = get_driver(browser)
    driver.get(base_url)

    yield driver

    # Take screenshot on failure
    if hasattr(request.node, "rep_call") and request.node.rep_call.failed:
        if not os.path.exists("screenshots"):
            os.mkdir("screenshots")

        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        test_name = request.node.name
        screenshot_path = f"screenshots/{test_name}_{timestamp}.png"
        driver.save_screenshot(screenshot_path)
        print(f"\nScreenshot saved at: {screenshot_path}")

    driver.quit()

# Hook to get test result (pass/fail)
@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    rep = outcome.get_result()
    setattr(item, "rep_" + rep.when, rep)