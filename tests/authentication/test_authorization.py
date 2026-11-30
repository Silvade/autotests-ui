import pytest

from pages.authentication.login_page import LoginPage


@pytest.mark.authorization
@pytest.mark.regression
class TestAuthorization:
    @pytest.mark.parametrize(
        "email, password",
        [
            ("user.name@gmail.com", "password"),
            ("user.name@gmail.com", "  "),
            ("  ", "password"),
        ],
    )
    def test_wrong_email_or_password_authorization(
        self, login_page: LoginPage, email: str, password: str
    ):
        login_page.visit(
            "https://nikita-filonov.github.io/qa-automation-engineer-ui-course/#/auth/login"
        )

        login_page.login_view.fill(email, password)
        login_page.login_view.click_login_button()
        login_page.login_view.check_visible(email, password)
