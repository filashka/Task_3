import os

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options as ChromeOptions
from selenium.webdriver.firefox.options import Options as FirefoxOptions

from data import BASE_URL, BUN_NAME, MAIN_INGREDIENT_NAME
from helpers.api_client import StellarBurgersApi
from helpers.data_generator import generate_user
from pages.base_page import BasePage


def _prefer_selenium_manager_over_stale_path_drivers():
    path_parts = os.environ.get("PATH", "").split(os.pathsep)
    os.environ["PATH"] = os.pathsep.join(part for part in path_parts if "WebDriver" not in part)


def pytest_addoption(parser):
    parser.addoption(
        "--browser",
        action="store",
        default="all",
        choices=("chrome", "firefox", "all"),
        help="Browser to run tests in: chrome, firefox, or all",
    )
    parser.addoption("--headless", action="store_true", default=False, help="Run browser in headless mode")


def pytest_generate_tests(metafunc):
    if "browser_name" in metafunc.fixturenames:
        selected = metafunc.config.getoption("--browser")
        browsers = ["chrome", "firefox"] if selected == "all" else [selected]
        metafunc.parametrize("browser_name", browsers)


@pytest.fixture
def api_client():
    return StellarBurgersApi()


@pytest.fixture
def driver(browser_name, request):
    _prefer_selenium_manager_over_stale_path_drivers()

    if browser_name == "chrome":
        options = ChromeOptions()
        options.add_argument("--window-size=1440,1000")
        if request.config.getoption("--headless"):
            options.add_argument("--headless=new")
        browser = webdriver.Chrome(options=options)
    else:
        options = FirefoxOptions()
        if request.config.getoption("--headless"):
            os.environ["MOZ_HEADLESS"] = "1"
            options.add_argument("--headless")
        browser = webdriver.Firefox(options=options)
        browser.set_window_size(1440, 1000)

    browser.implicitly_wait(0)
    yield browser
    browser.quit()


@pytest.fixture
def user(api_client):
    payload = generate_user()
    created_user = api_client.register_user(payload)
    payload["access_token"] = created_user["accessToken"]
    payload["refresh_token"] = created_user["refreshToken"]
    yield payload
    api_client.delete_user(payload["access_token"])


@pytest.fixture
def authorized_driver(driver, user):
    page = BasePage(driver)
    page.open("/")
    page.set_local_storage(
        {
            "accessToken": user["access_token"],
            "refreshToken": user["refresh_token"],
        }
    )
    driver.get(BASE_URL)
    return driver


@pytest.fixture
def ingredient_ids(api_client):
    ingredients = api_client.ingredients()
    bun = next(item for item in ingredients if item["name"] == BUN_NAME)
    main = next(item for item in ingredients if item["name"] == MAIN_INGREDIENT_NAME)
    return [bun["_id"], main["_id"], bun["_id"]]


@pytest.fixture
def created_order(api_client, user, ingredient_ids):
    return api_client.create_order(user["access_token"], ingredient_ids)
