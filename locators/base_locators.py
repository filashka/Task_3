from selenium.webdriver.common.by import By


class BaseLocators:
    LOADING_MODAL = (
        By.XPATH,
        "//img[@alt='loading animation']/ancestor::*[contains(@class, 'Modal_modal_opened')]",
    )
