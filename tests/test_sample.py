from pages.google_page import GooglePage
from utils.logger import get_logger

logger = get_logger(__name__)

def test_open_google(driver):
    logger.info("Opening Google page and checking title")
    Google_Page = GooglePage(driver)
    Google_Page.open_google()
    title = Google_Page.get_title()
    logger.info(f"Page title is: {title}")
    assert "google" in title.lower()


def test_title_not_empty(driver):
    logger.info("Checking that title is not empty")
    GooglePage = GooglePage(driver)
    title = GooglePage.get_title()
    logger.info(f"Page title is: {title}")
    assert title != ""

def test_url_contains_google(driver):
    GooglePage = GooglePage(driver)
    assert "google" in GooglePage.get_current_url()