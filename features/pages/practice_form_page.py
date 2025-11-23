from selenium.webdriver.common.by import By
from .base_page import BasePage

class PracticeFormPage(BasePage):

    SUBMIT = (By.ID, "submit")

    def submit_form(self):
        self.driver.execute_script("arguments[0].scrollIntoView()", self.find(self.SUBMIT))
        self.click(self.SUBMIT)

    def validation_messages(self):
        return self.driver.find_elements(By.CSS_SELECTOR, "input:invalid")
