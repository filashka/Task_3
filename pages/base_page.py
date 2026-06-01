import allure
from selenium.common import ElementClickInterceptedException, TimeoutException
from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.support.wait import WebDriverWait

from data import BASE_URL, DEFAULT_TIMEOUT
from locators.base_locators import BaseLocators


class BasePage:
    def __init__(self, driver, timeout=DEFAULT_TIMEOUT):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def find_element(self, locator):
        return self.driver.find_element(*locator)

    def wait_until(self, condition, timeout=DEFAULT_TIMEOUT):
        return WebDriverWait(self.driver, timeout).until(condition)

    def current_url(self):
        return self.driver.current_url

    def current_url_is(self, expected):
        return self.current_url() == expected

    def current_url_contains(self, expected):
        return expected in self.current_url()

    def active_element(self):
        return self.driver.switch_to.active_element

    @allure.step("Открыть страницу: {path}")
    def open(self, path=""):
        self.driver.get(f"{BASE_URL}{path}")
        self.wait_loading_finished()

    def find_visible(self, locator):
        return self.wait.until(ec.visibility_of_element_located(locator))

    def find_present(self, locator):
        return self.wait.until(ec.presence_of_element_located(locator))

    def find_clickable(self, locator):
        return self.wait.until(ec.element_to_be_clickable(locator))

    def find_all(self, locator):
        return self.driver.find_elements(*locator)

    @allure.step("Кликнуть по элементу")
    def click(self, locator):
        try:
            self.find_clickable(locator).click()
        except ElementClickInterceptedException:
            self.wait_loading_finished()
            element = self.find_present(locator)
            self.driver.execute_script("arguments[0].click();", element)

    @allure.step("Кликнуть по элементу через JavaScript")
    def js_click(self, locator):
        element = self.find_present(locator)
        self.driver.execute_script("arguments[0].click();", element)

    def type_text(self, locator, text):
        element = self.find_visible(locator)
        element.clear()
        element.send_keys(text)

    def wait_url_contains(self, expected):
        self.wait.until(ec.url_contains(expected))

    def wait_url_is(self, expected):
        self.wait.until(ec.url_to_be(expected))

    def is_visible(self, locator, timeout=2):
        try:
            WebDriverWait(self.driver, timeout).until(ec.visibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False

    def wait_not_visible(self, locator):
        self.wait.until(ec.invisibility_of_element_located(locator))

    def wait_loading_finished(self):
        try:
            self.wait.until(ec.invisibility_of_element_located(BaseLocators.LOADING_MODAL))
        except TimeoutException:
            pass

    def text_of(self, locator):
        return self.find_visible(locator).text

    def set_local_storage(self, values):
        for key, value in values.items():
            self.driver.execute_script("window.localStorage.setItem(arguments[0], arguments[1]);", key, value)

    def drag_and_drop(self, source_locator, target_locator):
        source = self.find_visible(source_locator)
        target = self.find_visible(target_locator)
        self._html5_drag_and_drop(source, target)

    def _html5_drag_and_drop(self, source, target):
        script = """
        const source = arguments[0];
        const target = arguments[1];
        const dataTransfer = new DataTransfer();
        for (const type of ['dragstart', 'dragenter', 'dragover', 'drop', 'dragend']) {
          const element = type === 'dragstart' || type === 'dragend' ? source : target;
          const event = new DragEvent(type, {
            bubbles: true,
            cancelable: true,
            dataTransfer
          });
          element.dispatchEvent(event);
        }
        """
        self.driver.execute_script(script, source, target)
