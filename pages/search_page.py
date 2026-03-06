from selenium.webdriver.common.by import By
from .base_page import BasePage

class SearchPage(BasePage):
    SEARCH_TRIGGER = (By.CSS_SELECTOR, "details-modal.header__search summary")
    SEARCH_INPUT = (By.ID, "Search-In-Modal")
    SEARCH_SUBMIT = (By.CSS_SELECTOR, "button.search__button")

    def search_for_product(self, product_name):
        self.wait_and_click(self.SEARCH_TRIGGER)
        self.wait_and_type(self.SEARCH_INPUT, product_name)
        self.wait_and_click(self.SEARCH_SUBMIT)