from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from .base_page import BasePage

class LoginPage(BasePage):
    URL = "https://adnabu-store-assignment1.myshopify.com/password"
    PASSWORD_FIELD = (By.ID, "password")

    def login_to_store(self, password):
        self.driver.get(self.URL)
        self.wait_and_type(self.PASSWORD_FIELD, password)
        self.driver.find_element(*self.PASSWORD_FIELD).send_keys(Keys.ENTER)