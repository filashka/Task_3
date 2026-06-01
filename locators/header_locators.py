from selenium.webdriver.common.by import By


class HeaderLocators:
    CONSTRUCTOR_LINK = (By.XPATH, "//a[.//p[contains(normalize-space(), 'Конструктор')]]")
    ORDER_FEED_LINK = (By.XPATH, "//a[.//p[contains(normalize-space(), 'Лента')]]")
    PERSONAL_ACCOUNT_LINK = (By.XPATH, "//a[.//p[contains(normalize-space(), 'Личный')]]")
