import pytest
from pages.login_page import LoginPage

@pytest.mark.parametrize("username, password, expected_result", [
    ("valid_user", "valid_pass", "success"),      # example data
    ("valid_user", "wrong_pass", "fail"),
    ("wrong_user", "valid_pass", "fail"),
    ("", "", "fail")
])
def test_login_data_driven(driver, username, password, expected_result):
    login_page = LoginPage(driver)
    login_page.login(username, password)

    if expected_result == "fail":
        error_text = login_page.get_error_text()
        assert "Invalid" in error_text
    else:
        # Example success check (change to your app)
        assert "Dashboard" in driver.title