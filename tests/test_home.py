import pytest
from pages.home_page import HomePage
from pages.product_listing_page import ProductListingPage
import time

class TestHomePage:
    def test_navigate_to_home_page(self, setup_driver):
        driver = setup_driver
        home_page = HomePage(driver)
        home_page.load()
        assert "Fatales Tunisie" in home_page.get_title()

    def test_search_product(self, setup_driver):
        driver = setup_driver
        home_page = HomePage(driver)
        home_page.load()
        time.sleep(1)
        home_page.search_product("burberry")
        time.sleep(1)
        product_listing_page = ProductListingPage(driver)
        time.sleep(1)
        assert len(product_listing_page.get_product_titles()) > 0
        
