# pages/google_page.py

class GooglePage:

    def __init__(self, driver):
        self.driver = driver

    def open_google(self):
        self.driver.get("https://www.google.com")

    def get_title(self):
        return self.driver.title
    def search(self, query):
        search_box = self.driver.find_element_by_name("q")
        search_box.send_keys(query)
        search_box.submit()