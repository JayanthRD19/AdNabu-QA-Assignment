from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from .base_page import BasePage


class ProductPage(BasePage):

    FIRST_PRODUCT_LINK = (By.CSS_SELECTOR, "#product-grid li.grid__item h3 a")


    ADD_TO_CART_BTN = (By.NAME, "add")


    CART_DRAWER = (By.ID, "CartDrawer")

    def add_first_result_to_cart(self):

        self.wait_and_click(self.FIRST_PRODUCT_LINK)
        self.wait_and_click(self.ADD_TO_CART_BTN)

    def is_added_to_cart(self):
        # Verify the cart drawer is visible
        try:
            drawer = self.wait.until(EC.visibility_of_element_located(self.CART_DRAWER))
            return drawer.is_displayed()
        except:
            # Fallback check: check if the URL now includes 'cart'
            return "cart" in self.driver.current_url