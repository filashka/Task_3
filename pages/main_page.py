import allure
from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.support.wait import WebDriverWait

from data import BUN_NAME, MAIN_INGREDIENT_NAME, ORDER_TIMEOUT
from locators.header_locators import HeaderLocators
from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage


class MainPage(BasePage):
    @allure.step("Открыть конструктор")
    def open_main(self):
        self.open("/")
        self.wait_loaded()

    def wait_loaded(self):
        self.find_visible(MainPageLocators.TITLE)
        self.find_visible(MainPageLocators.ingredient_card(BUN_NAME))
        self.find_visible(MainPageLocators.CONSTRUCTOR)

    @allure.step("Перейти в личный кабинет")
    def click_personal_account(self):
        self.click(HeaderLocators.PERSONAL_ACCOUNT_LINK)

    @allure.step("Перейти в конструктор")
    def click_constructor(self):
        self.click(HeaderLocators.CONSTRUCTOR_LINK)
        self.wait_loaded()

    @allure.step("Перейти в ленту заказов")
    def click_order_feed(self):
        self.click(HeaderLocators.ORDER_FEED_LINK)

    @allure.step("Открыть детали ингредиента")
    def open_ingredient_details(self, name=MAIN_INGREDIENT_NAME):
        self.click(MainPageLocators.ingredient_card(name))
        self.find_visible(MainPageLocators.INGREDIENT_DETAILS_TITLE)

    @allure.step("Закрыть модальное окно")
    def close_modal(self):
        self.click(MainPageLocators.MODAL_CLOSE_BUTTON)
        self.wait_not_visible(MainPageLocators.MODAL_OPEN)

    def ingredient_counter(self, name=MAIN_INGREDIENT_NAME):
        counters = self.find_all(MainPageLocators.ingredient_counter(name))
        if not counters:
            return 0
        return int(counters[0].text)

    @allure.step("Добавить ингредиент в заказ")
    def add_ingredient_to_order(self, name):
        self.drag_and_drop(MainPageLocators.ingredient_card(name), MainPageLocators.CONSTRUCTOR)

    @allure.step("Добавить базовый бургер в конструктор")
    def add_default_burger(self):
        self.add_ingredient_to_order(BUN_NAME)
        self.add_ingredient_to_order(MAIN_INGREDIENT_NAME)

    @allure.step("Оформить заказ")
    def submit_order(self):
        self.click(MainPageLocators.ORDER_BUTTON)

    @allure.step("Получить номер заказа из модального окна")
    def wait_order_number(self):
        wait = WebDriverWait(self.driver, ORDER_TIMEOUT)

        def actual_order_number(driver):
            element = driver.find_element(*MainPageLocators.ORDER_NUMBER)
            text = element.text.strip()
            return text if text.isdigit() and text != "9999" else False

        return int(wait.until(actual_order_number))

    def order_modal_is_open(self):
        return self.is_visible(MainPageLocators.MODAL_OPEN)
