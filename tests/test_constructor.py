import allure

from data import BASE_URL, FEED_PATH, MAIN_INGREDIENT_NAME
from pages.main_page import MainPage
from pages.order_feed_page import OrderFeedPage


@allure.epic("Stellar Burgers")
@allure.feature("Основной функционал")
class TestConstructor:
    @allure.title("Переход по клику на Конструктор")
    def test_constructor_link_opens_main_page(self, driver):
        feed_page = OrderFeedPage(driver)
        main_page = MainPage(driver)
        feed_page.open_feed()
        main_page.click_constructor()
        main_page.wait_loaded()
        assert main_page.driver.current_url == f"{BASE_URL}/"

    @allure.title("Переход по клику на Лента заказов")
    def test_order_feed_link_opens_feed_page(self, driver):
        main_page = MainPage(driver)
        main_page.open_main()
        main_page.click_order_feed()
        main_page.wait_url_contains(FEED_PATH)
        assert main_page.driver.current_url.endswith(FEED_PATH)

    @allure.title("Клик по ингредиенту открывает всплывающее окно с деталями")
    def test_ingredient_click_opens_details_modal(self, driver):
        main_page = MainPage(driver)
        main_page.open_main()
        main_page.open_ingredient_details(MAIN_INGREDIENT_NAME)
        assert main_page.order_modal_is_open()

    @allure.title("Всплывающее окно с деталями ингредиента закрывается по крестику")
    def test_ingredient_details_modal_closes_by_cross(self, driver):
        main_page = MainPage(driver)
        main_page.open_main()
        main_page.open_ingredient_details(MAIN_INGREDIENT_NAME)
        main_page.close_modal()
        assert not main_page.order_modal_is_open()

    @allure.title("При добавлении ингредиента в заказ увеличивается каунтер")
    def test_ingredient_counter_increases_after_adding_to_order(self, driver):
        main_page = MainPage(driver)
        main_page.open_main()
        before = main_page.ingredient_counter(MAIN_INGREDIENT_NAME)
        main_page.add_ingredient_to_order(MAIN_INGREDIENT_NAME)
        assert main_page.ingredient_counter(MAIN_INGREDIENT_NAME) == before + 1

    @allure.title("Залогиненный пользователь может оформить заказ")
    def test_authorized_user_can_create_order(self, authorized_driver):
        main_page = MainPage(authorized_driver)
        main_page.open_main()
        main_page.add_default_burger()
        main_page.submit_order()
        assert main_page.wait_order_number() > 0
