from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import TimeoutException
from .base_page import BasePage


class DynamicPage(BasePage):

    BUTTON_VISIBLE = (By.XPATH, "//button[text()='Visible After 5 Seconds']")
    SECOND_BUTTON = (By.ID, "colorChange")

    def wait_until_visible(self):
        try:
            WebDriverWait(self.driver, 15).until(
                lambda d: d.find_element(*self.BUTTON_VISIBLE).is_displayed()
            )
            return True
        except TimeoutException:
            return False

    def verify_color_change(self):
        btn = self.find(self.SECOND_BUTTON)
        start = btn.value_of_css_property("color")
        try:
            WebDriverWait(self.driver, 15).until(
                lambda d: btn.value_of_css_property("color") != start
            )
            return True
        except:
            return False
