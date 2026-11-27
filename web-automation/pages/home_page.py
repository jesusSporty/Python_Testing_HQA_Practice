from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class HomePage(BasePage):
    SIDENAV_USERNAME = (By.CSS_SELECTOR, '[data-test="sidenav-username"]')
    SIDENAV_FULL_NAME = (By.CSS_SELECTOR, '[data-test="sidenav-user-full-name"]')

    def username(self):
        return self.text_of(self.SIDENAV_USERNAME)

    def full_name(self):
        return self.text_of(self.SIDENAV_FULL_NAME)