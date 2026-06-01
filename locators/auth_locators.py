from selenium.webdriver.common.by import By


class AuthLocators:
    LOGIN_TITLE = (By.XPATH, "//h2[normalize-space()='Вход']")
    FORGOT_PASSWORD_LINK = (By.XPATH, "//a[normalize-space()='Восстановить пароль']")
    EMAIL_INPUT = (By.XPATH, "//label[normalize-space()='Email']/ancestor::div[contains(@class, 'input')]//input")
    PASSWORD_INPUT = (By.XPATH, "//label[normalize-space()='Пароль']/ancestor::div[contains(@class, 'input')]//input")
    SUBMIT_BUTTON = (By.XPATH, "//button[@type='submit' or not(@type)]")

    FORGOT_PASSWORD_TITLE = (By.XPATH, "//h2[normalize-space()='Восстановление пароля']")
    RECOVER_BUTTON = (By.XPATH, "//button[normalize-space()='Восстановить']")

    NEW_PASSWORD_INPUT = (By.XPATH, "//input[@name='Введите новый пароль']")
    NEW_PASSWORD_ICON = (
        By.XPATH,
        "//input[@name='Введите новый пароль']/ancestor::div[contains(@class, 'input')]"
        "//*[contains(@class, 'input__icon')]",
    )
    CODE_INPUT = (
        By.XPATH,
        "//label[normalize-space()='Введите код из письма']/ancestor::div[contains(@class, 'input')]//input",
    )
