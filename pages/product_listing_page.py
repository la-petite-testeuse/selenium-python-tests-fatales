from selenium.webdriver.common.by import By
from pages.base_page import BasePage
import time

class ProductListingPage(BasePage):
    # Locators
    PRODUCT_TITLES = (By.CSS_SELECTOR, "a.product-name")
    ADD_TO_CART_BUTTONS = (By.CSS_SELECTOR, "a.quick-view.btn span")
    # Solution recommandée
    AJOUTER_AU_PANIER_DETAIL = (By.CSS_SELECTOR,"#add_to_cart button")

    PRODUCT_PRICES = (By.CSS_SELECTOR, ".product-price")

    def __init__(self, driver):
        super().__init__(driver)

    def get_product_titles(self):
        return [title.text for title in self.find_elements(self.PRODUCT_TITLES)]
    time.sleep(2)

    def click_add_to_cart_by_index(self, index):
        self.find_elements(self.ADD_TO_CART_BUTTONS)[index].click()
        self.click(self.AJOUTER_AU_PANIER_DETAIL)
        time.sleep(2)

    def click_product_by_index(self, index):
        self.find_elements(self.PRODUCT_TITLES)[index].click()
        time.sleep(2)

    def get_product_price_by_index(self, index):
        return self.find_elements(self.PRODUCT_PRICES)[index].text
    time.sleep(2)
    
