from selenium.webdriver.common.by import By


class OrderFeedLocators:
    TITLE = (By.XPATH, "//h1[normalize-space()='Лента заказов']")
    FIRST_ORDER = (By.XPATH, "(//a[contains(@class, 'OrderHistory_link')])[1]")
    ORDER_DETAILS_MODAL_TITLE = (
        By.XPATH,
        "//section[contains(@class, 'Modal_modal_opened')]//*[normalize-space()='Cостав' or normalize-space()='Состав']",
    )
    TOTAL_DONE = (
        By.XPATH,
        "//p[normalize-space()='Выполнено за все время:']/following-sibling::p[contains(@class, 'text_type_digits-large')]",
    )
    TOTAL_DONE_TODAY = (
        By.XPATH,
        "//p[normalize-space()='Выполнено за сегодня:']/following-sibling::p[contains(@class, 'text_type_digits-large')]",
    )

    @staticmethod
    def order_number(number):
        return (By.XPATH, f"//a[contains(@class, 'OrderHistory_link') and .//p[normalize-space()='#0{number}']]")

    @staticmethod
    def order_in_progress(number):
        return (
            By.XPATH,
            f"//p[normalize-space()='В работе:']/following::ul[2]//li[normalize-space()='0{number}']",
        )
