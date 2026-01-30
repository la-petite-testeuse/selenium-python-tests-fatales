from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage

class ProductDetailPage(BasePage):
    # --- Locators ---
    PRODUCT_NAME = (By.CSS_SELECTOR, "h1[itemprop='name']") # Corrigé pour h1, plus courant pour le titre principal
    ADD_TO_CART_BUTTON = (By.ID, "add_to_cart")
    QUANTITY_INPUT = (By.CSS_SELECTOR, "input[name='qty']")

    # --- Locators pour la modale de confirmation ---
    MODAL_CONTAINER = (By.ID, "blockcart-modal")

    # Le bouton "Commander" DANS la modale, qui mène au panier
    BOUTON_COMMANDER_MODAL = (By.XPATH, "//a[contains(@href, 'panier?action=show') and span[normalize-space()='Commander']]")

    def __init__(self, driver):
        super().__init__(driver)

    def get_product_name(self):
        # Attendre que le nom du produit soit visible avant de le récupérer
        return self.wait.until(EC.visibility_of_element_located(self.PRODUCT_NAME)).text.strip()

    def set_quantity(self, quantity):
        # Attendre que le champ de quantité soit visible
        quantity_field = self.wait.until(EC.visibility_of_element_located(self.QUANTITY_INPUT))
        quantity_field.clear() # Vider le champ avant de saisir une nouvelle valeur
        quantity_field.send_keys(str(quantity))

    def add_to_cart(self):
        # Attendre que le bouton "Ajouter au panier" soit cliquable
        self.wait.until(EC.element_to_be_clickable(self.ADD_TO_CART_BUTTON)).click()

    def commander_from_modal(self):
        """
        Cette méthode remplace l'ancienne 'commander'.
        Elle attend que la modale de confirmation apparaisse, puis clique sur le bouton "Commander".
        """
        # 1. Attendre que la modale soit visible
        self.wait.until(EC.visibility_of_element_located(self.MODAL_CONTAINER))

        # 2. Attendre que le bouton "Commander" dans la modale soit cliquable et cliquer dessus
        bouton_commander = self.wait.until(EC.element_to_be_clickable(self.BOUTON_COMMANDER_MODAL))
        bouton_commander.click()

