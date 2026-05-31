import allure

from data import ORDER_HISTORY_PATH, PROFILE_PATH
from locators.profile_locators import ProfileLocators
from pages.base_page import BasePage


class ProfilePage(BasePage):
    @allure.step("Дождаться загрузки профиля")
    def wait_profile_loaded(self):
        self.wait_url_contains(PROFILE_PATH)
        self.find_visible(ProfileLocators.PROFILE_NAME_INPUT)

    @allure.step("Перейти в историю заказов")
    def open_order_history(self):
        self.click(ProfileLocators.ORDER_HISTORY_LINK)
        self.wait_url_contains(ORDER_HISTORY_PATH)

    @allure.step("Выйти из аккаунта")
    def logout(self):
        self.click(ProfileLocators.LOGOUT_BUTTON)

    def order_is_in_history(self, number):
        return self.is_visible(ProfileLocators.order_number(number), timeout=20)
