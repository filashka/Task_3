import allure

from data import FORGOT_PASSWORD_PATH, LOGIN_PATH, RESET_PASSWORD_PATH
from locators.auth_locators import AuthLocators
from pages.base_page import BasePage


class LoginPage(BasePage):
    @allure.step("Открыть страницу логина")
    def open_login(self):
        self.open(LOGIN_PATH)
        self.find_visible(AuthLocators.LOGIN_TITLE)

    @allure.step("Перейти к восстановлению пароля")
    def click_forgot_password(self):
        self.click(AuthLocators.FORGOT_PASSWORD_LINK)


class ForgotPasswordPage(BasePage):
    @allure.step("Открыть страницу восстановления пароля")
    def open_forgot_password(self):
        self.open(FORGOT_PASSWORD_PATH)
        self.find_visible(AuthLocators.FORGOT_PASSWORD_TITLE)

    @allure.step("Отправить email для восстановления пароля")
    def submit_email(self, email):
        self.type_text(AuthLocators.EMAIL_INPUT, email)
        self.click(AuthLocators.RECOVER_BUTTON)
        self.wait_url_contains(RESET_PASSWORD_PATH)


class ResetPasswordPage(BasePage):
    @allure.step("Ввести новый пароль")
    def fill_new_password(self, password):
        self.type_text(AuthLocators.NEW_PASSWORD_INPUT, password)

    @allure.step("Кликнуть по иконке показать/скрыть пароль")
    def click_show_password_icon(self):
        self.js_click(AuthLocators.NEW_PASSWORD_ICON)

    def is_password_field_active(self):
        password_input = self.find_visible(AuthLocators.NEW_PASSWORD_INPUT)
        active_element = self.driver.switch_to.active_element
        return active_element == password_input

    def current_path_is_reset_password(self):
        return RESET_PASSWORD_PATH in self.driver.current_url
