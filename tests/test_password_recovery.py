import allure

from data import DEFAULT_PASSWORD, FORGOT_PASSWORD_PATH, RESET_PASSWORD_PATH
from pages.auth_pages import ForgotPasswordPage, LoginPage, ResetPasswordPage


@allure.epic("Stellar Burgers")
@allure.feature("Восстановление пароля")
class TestPasswordRecovery:
    @allure.title("Переход на страницу восстановления пароля по кнопке")
    def test_open_forgot_password_from_login(self, driver):
        login_page = LoginPage(driver)
        login_page.open_login()
        login_page.click_forgot_password()
        login_page.wait_url_contains(FORGOT_PASSWORD_PATH)
        assert FORGOT_PASSWORD_PATH in login_page.driver.current_url

    @allure.title("Ввод почты и клик по кнопке Восстановить открывают страницу reset-password")
    def test_submit_email_opens_reset_password(self, driver, user):
        forgot_page = ForgotPasswordPage(driver)
        forgot_page.open_forgot_password()
        forgot_page.submit_email(user["email"])
        forgot_page.wait_url_contains(RESET_PASSWORD_PATH)
        assert RESET_PASSWORD_PATH in forgot_page.driver.current_url

    @allure.title("Клик по иконке показать пароль делает поле пароля активным")
    def test_show_password_icon_activates_password_field(self, driver, user):
        forgot_page = ForgotPasswordPage(driver)
        reset_page = ResetPasswordPage(driver)
        forgot_page.open_forgot_password()
        forgot_page.submit_email(user["email"])
        reset_page.fill_new_password(DEFAULT_PASSWORD)
        reset_page.click_show_password_icon()
        assert reset_page.current_path_is_reset_password()
        assert reset_page.is_password_field_active()
