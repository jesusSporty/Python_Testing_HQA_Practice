from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class SignInPage(BasePage):
    LOGO = (By.CSS_SELECTOR, '[class*="SignInForm-logo"]')
    USERNAME = (By.CSS_SELECTOR, "#username")
    PASSWORD = (By.CSS_SELECTOR, "#password")
    REMEMBER_ME = (By.CSS_SELECTOR, '[data-test="signin-remember-me"]')
    SUBMIT = (By.CSS_SELECTOR, '[data-test="signin-submit"]')
    ERROR = (By.CSS_SELECTOR, '[data-test="signin-error"]')

    def sign_in(self, username, password):
        self.type(self.USERNAME, username)
        self.type(self.PASSWORD, password)
        self.click(self.SUBMIT)

    def error_message(self):
        return self.text_of(self.ERROR)