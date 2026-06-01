import allure

from helpers.order_feed import feed_page_locators_modal
from pages.main_page import MainPage
from pages.order_feed_page import OrderFeedPage
from pages.profile_page import ProfilePage


@allure.epic("Stellar Burgers")
@allure.feature("Лента заказов")
class TestOrderFeed:
    @allure.title("Клик по заказу открывает всплывающее окно с деталями")
    def test_order_click_opens_details_modal(self, driver):
        feed_page = OrderFeedPage(driver)
        feed_page.open_feed()
        feed_page.open_first_order_details()
        assert feed_page.is_visible(feed_page_locators_modal())

    @allure.title("Заказ пользователя из истории отображается в истории заказов")
    def test_user_order_from_history_is_visible_in_profile_history(self, authorized_driver, created_order):
        order_number = created_order["order"]["number"]
        main_page = MainPage(authorized_driver)
        profile_page = ProfilePage(authorized_driver)
        main_page.open_main()
        main_page.click_personal_account()
        profile_page.wait_profile_loaded()
        profile_page.open_order_history()
        assert profile_page.order_is_in_history(order_number)

    @allure.title("Заказ пользователя из истории отображается в общей ленте заказов")
    def test_user_order_from_history_is_visible_in_feed(self, authorized_driver, created_order):
        order_number = created_order["order"]["number"]
        main_page = MainPage(authorized_driver)
        feed_page = OrderFeedPage(authorized_driver)
        main_page.open_main()
        main_page.click_personal_account()
        feed_page.open_feed()
        assert feed_page.order_is_visible(order_number)

    @allure.title("После создания заказа счётчик Выполнено за всё время увеличивается")
    def test_total_done_counter_increases_after_order_creation(self, authorized_driver):
        feed_page = OrderFeedPage(authorized_driver)
        main_page = MainPage(authorized_driver)
        feed_page.open_feed()
        old_total = feed_page.total_done()
        main_page.open_main()
        main_page.add_default_burger()
        main_page.submit_order()
        main_page.wait_order_number()
        feed_page.open_feed()
        assert feed_page.wait_total_done_greater_than(old_total) > old_total

    @allure.title("После создания заказа счётчик Выполнено за сегодня увеличивается")
    def test_total_done_today_counter_increases_after_order_creation(self, authorized_driver):
        feed_page = OrderFeedPage(authorized_driver)
        main_page = MainPage(authorized_driver)
        feed_page.open_feed()
        old_total_today = feed_page.total_done_today()
        main_page.open_main()
        main_page.add_default_burger()
        main_page.submit_order()
        main_page.wait_order_number()
        feed_page.open_feed()
        assert feed_page.wait_total_done_today_greater_than(old_total_today) > old_total_today

    @allure.title("После оформления заказа его номер появляется в разделе В работе")
    def test_created_order_number_appears_in_progress_section(self, authorized_driver):
        main_page = MainPage(authorized_driver)
        feed_page = OrderFeedPage(authorized_driver)
        main_page.open_main()
        main_page.add_default_burger()
        main_page.submit_order()
        order_number = main_page.wait_order_number()
        feed_page.open_feed()
        assert feed_page.order_is_in_progress(order_number)
