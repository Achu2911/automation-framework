# base/base_driver.py

from selenium import webdriver
from config.config import BROWSER

def get_driver():
        driver = webdriver.Chrome()
        driver.maximize_window()
        return driver