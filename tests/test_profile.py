import allure

from data import LOGIN_PATH, ORDER_HISTORY_PATH, PROFILE_PATH
from pages.main_page import MainPage
from pages.profile_page import ProfilePage


@allure.epic("Stellar Burgers")
@allure.feature("Личный кабинет")
class TestProfile:
    @allure.title("Переход в личный кабинет по клику")
    def test_open_profile_by_personal_account_click(self, authorized_driver):
        main_page = MainPage(authorized_driver)
        profile_page = ProfilePage(authorized_driver)
        main_page.open_main()
        main_page.click_personal_account()
        profile_page.wait_profile_loaded()
        assert PROFILE_PATH in authorized_driver.current_url

    @allure.title("Переход в раздел История заказов")
    def test_open_order_history(self, authorized_driver):
        main_page = MainPage(authorized_driver)
        profile_page = ProfilePage(authorized_driver)
        main_page.open_main()
        main_page.click_personal_account()
        profile_page.wait_profile_loaded()
        profile_page.open_order_history()
        assert ORDER_HISTORY_PATH in authorized_driver.current_url

    @allure.title("Выход из аккаунта")
    def test_logout_from_profile(self, authorized_driver):
        main_page = MainPage(authorized_driver)
        profile_page = ProfilePage(authorized_driver)
        main_page.open_main()
        main_page.click_personal_account()
        profile_page.wait_profile_loaded()
        profile_page.logout()
        profile_page.wait_url_contains(LOGIN_PATH)
        assert LOGIN_PATH in authorized_driver.current_url
