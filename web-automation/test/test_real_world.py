def test_browser_navigation(driver, signin_page):
    print(driver.current_url)
    print(driver.title)

    assert '/signin' in driver.current_url

    # Sign-in page: logo, username, password, remember me and sign-in button are visible.

    logo = driver.find_element("css selector", '[class*="SignInForm-logo"]')
    assert logo.is_displayed(), "Logo is not visible"

    username = driver.find_element("css selector", '#username')
    assert username.is_displayed(), "Username is not visible"

    password = driver.find_element("css selector", '#password')
    assert password.is_displayed(), "Password is not visible"

    remember_me = driver.find_element("css selector", '[data-test="signin-remember-me"]')
    assert remember_me.is_displayed(), "Remember me button is not visible"

    sign_in = driver.find_element("css selector", '[data-test="signin-submit"]')
    assert sign_in.is_displayed(), "Sign in button is not visible"

def test_signin_valid_user(driver, signin_page):
# Sign-in with a valid user lands on the home page.
    driver.find_element("css selector", '#username').send_keys("Heath93")
    driver.find_element("css selector", '#password').send_keys("s3cret")
    driver.find_element("css selector", '[data-test="signin-submit"]').click()

    user = driver.find_element("css selector", '[data-test="sidenav-username"]')
    assert user.text == "@Heath93", f"Expected @Heath93, got {user.text}"

    full_name = driver.find_element("css selector", '[data-test="sidenav-user-full-name"]')
    assert full_name.text == "Ted P", f"Expected Ted P, got {full_name.text}"

def test_signin_invalid_username(driver, signin_page):
# Sign-in with an invalid user shows error
    driver.find_element("css selector", '#username').send_keys("Heath9")
    driver.find_element("css selector", '#password').send_keys("s3cret")
    driver.find_element("css selector", '[data-test="signin-submit"]').click()

    error = driver.find_element("css selector", '[data-test="signin-error"]')
    assert error.text == "Username or password is invalid", f"Unexpected error text: {error.text}"

def test_signin_invalid_password(driver, signin_page):
# Sign-in with an invalid user shows error
    driver.find_element("css selector", '#username').send_keys("Heath9")
    driver.find_element("css selector", '#password').send_keys("s3cret3")
    driver.find_element("css selector", '[data-test="signin-submit"]').click()

    error = driver.find_element("css selector", '[data-test="signin-error"]')
    assert error.text == "Username or password is invalid", f"Unexpected error text: {error.text}"
