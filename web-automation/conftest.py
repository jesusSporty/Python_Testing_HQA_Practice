import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from pages.sign_in_page import SignInPage

BASE_URL = 'http://localhost:3000'


@pytest.fixture
def driver():
    options = Options()
    options.add_argument('--start-maximized')

    browser = webdriver.Chrome(options=options)
    yield browser
    browser.quit()


@pytest.fixture
def signin_page(driver):
    driver.get(f'{BASE_URL}/signin')
    return SignInPage(driver)