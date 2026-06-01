from selenium.webdriver.common.by import By


class MainPageLocators:
    TITLE = (By.XPATH, "//h1[normalize-space()='Соберите бургер']")
    CONSTRUCTOR = (By.XPATH, "//section[contains(@class, 'BurgerConstructor_basket')]")
    ORDER_BUTTON = (By.XPATH, "//button[normalize-space()='Оформить заказ' or normalize-space()='Войти в аккаунт']")

    MODAL_OPEN = (By.XPATH, "//section[contains(@class, 'Modal_modal_opened')]")
    MODAL_CLOSE_BUTTON = (
        By.XPATH,
        "//section[contains(@class, 'Modal_modal_opened')]//button[contains(@class, 'Modal_modal__close')]",
    )
    INGREDIENT_DETAILS_TITLE = (
        By.XPATH,
        "//section[contains(@class, 'Modal_modal_opened')]//*[normalize-space()='Детали ингредиента']",
    )
    ORDER_NUMBER = (
        By.XPATH,
        "//section[contains(@class, 'Modal_modal_opened')]//h2[contains(@class, 'text_type_digits-large')]",
    )

    @staticmethod
    def ingredient_card(name):
        return (
            By.XPATH,
            f"//a[contains(@class, 'BurgerIngredient_ingredient') and .//p[normalize-space()='{name}']]",
        )

    @staticmethod
    def ingredient_counter(name):
        return (
            By.XPATH,
            f"//a[contains(@class, 'BurgerIngredient_ingredient') and .//p[normalize-space()='{name}']]"
            "//p[contains(@class, 'counter__num')]",
        )
