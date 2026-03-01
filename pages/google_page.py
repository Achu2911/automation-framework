# pages/google_page.py

class GooglePage:

    def __init__(self, driver):
        self.driver = driver

    def open_google(self):
        self.driver.get("https://www.google.com")

    def get_title(self):
        return self.driver.title