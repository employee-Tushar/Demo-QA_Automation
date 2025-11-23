import requests
from selenium.webdriver.common.by import By
from .base_page import BasePage

class BookStorePage(BasePage):

    BOOKS = (By.CSS_SELECTOR, ".rt-tbody .rt-tr-group")

    def get_ui_books(self):
        books = self.driver.find_elements(*self.BOOKS)
        return [b.text.split("\n")[0] for b in books]

    def get_api_books(self, url):
        response = requests.get(url).json()
        return [b["title"] for b in response["books"]]
