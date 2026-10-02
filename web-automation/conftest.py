import pytest
from selenium.webdriver.chrome.options import Options
from selenium import webdriver

BASE_URL = 'http://localhost:3000'

@pytest.fixture
def driver():
    options = Options()
    options.add_argument('--start-maximized')

    browser = webdriver.Chrome(options=options)
    browser.implicitly_wait(10)
    yield browser
    browser.quit()

@pytest.fixture                      
def signin_page(driver):
    driver.get(f'{BASE_URL}/signin')