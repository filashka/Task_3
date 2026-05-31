import allure
from selenium.webdriver.support.wait import WebDriverWait

from data import FEED_PATH, ORDER_TIMEOUT
from locators.order_feed_locators import OrderFeedLocators
from pages.base_page import BasePage


class OrderFeedPage(BasePage):
    @allure.step("Открыть ленту заказов")
    def open_feed(self):
        self.open(FEED_PATH)
        self.wait_loaded()

    def wait_loaded(self):
        self.find_visible(OrderFeedLocators.TITLE)
        self.find_visible(OrderFeedLocators.TOTAL_DONE)
        self.find_visible(OrderFeedLocators.TOTAL_DONE_TODAY)

    @allure.step("Открыть детали первого заказа")
    def open_first_order_details(self):
        self.click(OrderFeedLocators.FIRST_ORDER)
        self.find_visible(OrderFeedLocators.ORDER_DETAILS_MODAL_TITLE)

    def total_done(self):
        return int(self.text_of(OrderFeedLocators.TOTAL_DONE))

    def total_done_today(self):
        return int(self.text_of(OrderFeedLocators.TOTAL_DONE_TODAY))

    def wait_total_done_greater_than(self, old_value):
        return self._wait_number_greater_than(OrderFeedLocators.TOTAL_DONE, old_value)

    def wait_total_done_today_greater_than(self, old_value):
        return self._wait_number_greater_than(OrderFeedLocators.TOTAL_DONE_TODAY, old_value)

    def _wait_number_greater_than(self, locator, old_value):
        wait = WebDriverWait(self.driver, ORDER_TIMEOUT)

        def number_is_greater(driver):
            value = int(driver.find_element(*locator).text)
            return value if value > old_value else False

        return wait.until(number_is_greater)

    def order_is_visible(self, number):
        return self.is_visible(OrderFeedLocators.order_number(number), timeout=ORDER_TIMEOUT)

    def order_is_in_progress(self, number):
        return self.is_visible(OrderFeedLocators.order_in_progress(number), timeout=ORDER_TIMEOUT)
