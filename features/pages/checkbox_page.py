from selenium.webdriver.common.by import By
from .base_page import BasePage
import time

class CheckboxPage(BasePage):

    EXPAND_BUTTONS = (By.CSS_SELECTOR, ".rct-option-expand-all")
    CHECKBOX_LABEL = (By.XPATH, "//span[@class='rct-title' and text()='Home']")

    def expand_tree(self):
        self.click(self.EXPAND_BUTTONS)
        time.sleep(2)  # extra buffer because tree loads dynamically

    def select_checkbox(self):
        label = self.find(self.CHECKBOX_LABEL)
        self.js_click(label)

    def verify_all_selected(self):
        selected_icons = self.driver.find_elements(By.CSS_SELECTOR, "svg.rct-icon-check")
        return len(selected_icons) > 0
