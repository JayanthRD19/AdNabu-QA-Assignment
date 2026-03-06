import pytest
from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from pages.login_page import LoginPage
from pages.search_page import SearchPage
from pages.product_page import ProductPage


@pytest.fixture
def driver():
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))
    driver.maximize_window()
    yield driver
    driver.quit()


def test_search_and_add_to_cart_success(driver):
    login_page = LoginPage(driver)
    search_page = SearchPage(driver)
    product_page = ProductPage(driver)

    # 1. Login to the test store
    login_page.login_to_store("AdNabuQA")

    # 2. Search for 'Snowboard'
    search_page.search_for_product("Snowboard")

    # 3. Select first snowboard and add to cart
    product_page.add_first_result_to_cart()

    # 4. Assert product is in cart
    assert product_page.is_added_to_cart(), "Cart did not open after adding product"
    print("TEST PASSED: Product successfully added to cart.")