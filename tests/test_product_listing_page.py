import pytest
from selenium.webdriver.chrome.webdriver import WebDriver
from pages.home_page import HomePage
from pages.product_listing_page import ProductListingPage
from pages.product_detail_page import ProductDetailPage
from pages.cart_page import CartPage
import time

class TestProductListingPage:
    def test_add_product_to_cart_from_listing(self, setup_driver: WebDriver):
        driver = setup_driver
        home_page = HomePage(driver)
        home_page.load()
        home_page.navigate_to_parfum()# Navigate to a category to get product listings
        print(driver.current_url)
        
        product_listing_page = ProductListingPage(driver)
        elements = driver.find_elements(*ProductListingPage.PRODUCT_TITLES)
        print(len(elements))
       
        initial_product_title = product_listing_page.get_product_titles()[0]
        product_listing_page.click_add_to_cart_by_index(0)
        
        cart_page = CartPage(driver)
        cart_page.load() # Navigate to cart page to verify
        # Récupérez le nom complet depuis le panier
        cart_item_names = cart_page.get_cart_item_names() # ex: ['MON PARIS INTENSEMENT EAU DE PARFUM INTENSE']

# Assertion corrigée :
# Vérifiez qu'il y a bien un produit dans le panier
        assert len(cart_item_names) > 0, "Le panier est vide !"

# Vérifiez que le nom complet dans le panier commence par le nom tronqué du listing
# On enlève les "..." pour une comparaison plus fiable
        product_title_to_check = initial_product_title.replace('...', '')
        assert cart_item_names[0].startswith(product_title_to_check)
       
        #cart_page.load() # Navigate to cart page to verify
        #assert initial_product_title in cart_page.get_cart_item_names()