from pages.home_page import HomePage


def test_signin_page_elements_visible(signin_page):
    assert "/signin" in signin_page.driver.current_url
    assert signin_page.is_visible(signin_page.LOGO), "Logo is not visible"
    assert signin_page.is_visible(signin_page.USERNAME), "Username is not visible"
    assert signin_page.is_visible(signin_page.PASSWORD), "Password is not visible"
    assert signin_page.is_visible(signin_page.REMEMBER_ME), "Remember me is not visible"
    assert signin_page.is_visible(signin_page.SUBMIT), "Sign in button is not visible"


def test_signin_valid_user(signin_page):
    signin_page.sign_in("Heath93", "s3cret")

    home = HomePage(signin_page.driver)
    assert home.username() == "@Heath93"
    assert home.full_name() == "Ted P"


def test_signin_invalid_username(signin_page):
    signin_page.sign_in("Heath9", "s3cret")
    assert signin_page.error_message() == "Username or password is invalid"


def test_signin_invalid_password(signin_page):
    signin_page.sign_in("Heath93", "wrongpass")
    assert signin_page.error_message() == "Username or password is invalid"