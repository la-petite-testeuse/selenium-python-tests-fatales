from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class HomePage(BasePage):
    # Locators
    SEARCH_INPUT = (By.XPATH, "//input[@placeholder='Cherchez le produit qui vous convient']")
    SEARCH_BUTTON = (By.CSS_SELECTOR, 'button[name="spr-search-button"].spr-search-button')
    CART_ICON = (By.CSS_SELECTOR, ".mon_panier .shopping_cart a")
    NAV_PARFUM = (By.XPATH,"//span[text()='PARFUM']")
    NAV_MAQUILLAGE = (By.XPATH, "//span[text()='MAQUILLAGE']")
    NAV_SOIN_VISAGE = (By.XPATH, "//span[text()='SOIN VISAGE']")
    NAV_CHEVEUX = (By.XPATH, "//span[text()='CHEVEUX']")
    NAV_ACCESSOIRES = (By.XPATH, "//span[text()='ACCESSOIRES']")
    NAV_CORPS_BAIN = (By.XPATH, "//span[text()='CORPS & BAIN']")
    NAV_MARQUES = (By.XPATH, "//span[text()='MARQUES']")
    NAV_BONS_PLANS = (By.XPATH, "//span[text()='BONS PLANS']")
    NAV_LES_XLUSIFS = (By.XPATH, "//span[text()='LES XLUSIFS BY FATALES']")
    PREMIER_PRODUIT_LISTE = (By.ID,"ui-id-1")

    def __init__(self, driver):
        super().__init__(driver)
        self.url = "https://www.fatales.tn/"

    def load(self):
        self.go_to_url(self.url)

    def search_product(self, product_name):
        self.input_text(self.SEARCH_INPUT, product_name)
        self.click(self.SEARCH_BUTTON)

    def go_to_cart(self):
        self.click(self.CART_ICON)

    def navigate_to_parfum(self):
        #self.move_to_element(self.NAV_PARFUM)
        self.click(self.NAV_PARFUM)

    def navigate_to_maquillage(self):
        self.click(self.NAV_MAQUILLAGE)

    def navigate_to_soin_visage(self):
        self.click(self.NAV_SOIN_VISAGE)

    def navigate_to_cheveux(self):
        self.click(self.NAV_CHEVEUX)

    def navigate_to_accessoires(self):
        self.click(self.NAV_ACCESSOIRES)

    def navigate_to_corps_bain(self):
        self.click(self.NAV_CORPS_BAIN)

    def navigate_to_marques(self):
        self.click(self.NAV_MARQUES)

    def navigate_to_bons_plans(self):
        self.click(self.NAV_BONS_PLANS)

    def navigate_to_les_xlusifs(self):
        self.click(self.NAV_LES_XLUSIFS)
