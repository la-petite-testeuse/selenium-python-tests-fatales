import pytest
from pages.home_page import HomePage
from pages.product_listing_page import ProductListingPage
from pages.cart_page import CartPage

class TestCartPage:
    @pytest.fixture(autouse=True)
    def setup_method(self, setup_driver):
        self.driver = setup_driver
        self.home_page = HomePage(self.driver)
        self.product_listing_page = ProductListingPage(self.driver)
        self.cart_page = CartPage(self.driver)

        # Add a product to cart before each test
        self.home_page.load()
        self.home_page.navigate_to_parfum()
        self.product_listing_page.click_add_to_cart_by_index(0)
        self.cart_page.load()

   # Dans tests/test_cart_page.py
    def test_update_product_quantity_in_cart(self):
    # Appeler la méthode corrigée
        self.cart_page.set_item_quantity(0, 3)
        assert self.cart_page.get_item_quantity(0) == '3'

    # Dans tests/test_cart_page.py
    def test_remove_product_from_cart(self):
    # S'assurer qu'il y a bien un article au départ
        assert len(self.cart_page.get_cart_item_names()) == 1

    # Action : Supprimer l'article
        self.cart_page.remove_item(0)
    
    # Assertion : Vérifier que le message "panier vide" est bien visible
        assert self.cart_page.is_cart_empty(), "Le message 'panier vide' n'est pas apparu."

