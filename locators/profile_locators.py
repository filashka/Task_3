from selenium.webdriver.common.by import By


class ProfileLocators:
    PROFILE_LINK = (By.XPATH, "//a[normalize-space()='Профиль']")
    ORDER_HISTORY_LINK = (By.XPATH, "//a[normalize-space()='История заказов']")
    LOGOUT_BUTTON = (By.XPATH, "//button[normalize-space()='Выход']")
    PROFILE_NAME_INPUT = (By.XPATH, "//label[normalize-space()='Имя']/ancestor::div[contains(@class, 'input')]//input")
    ORDER_HISTORY_LIST = (By.XPATH, "//ul[contains(@class, 'OrderHistory_profileList')]")

    @staticmethod
    def order_number(number):
        return (By.XPATH, f"//a[contains(@class, 'OrderHistory_link') and .//p[normalize-space()='#0{number}']]")
