from pages.home_page import HomePage
from pages.product_listing_page import ProductListingPage
from pages.product_detail_page import ProductDetailPage
from pages.cart_page import CartPage
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
class TestProductDetailPage:
    def test_add_product_to_cart_from_detail_page(self, setup_driver):
        driver = setup_driver
        home_page = HomePage(driver)
        home_page.load()
        home_page.navigate_to_parfum() # Navigate to a category

        product_listing_page = ProductListingPage(driver)
        product_listing_page.click_product_by_index(1) # Click on the first product to go to detail page

        product_detail_page = ProductDetailPage(driver)
        product_name = product_detail_page.get_product_name()
        product_detail_page.set_quantity(3)
        product_detail_page.add_to_cart()
        product_detail_page.commander_from_modal()
       

        cart_page = CartPage(driver)
        cart_page.load()
        assert product_name in cart_page.get_cart_item_names()
        assert cart_page.get_item_quantity(0) == '3'