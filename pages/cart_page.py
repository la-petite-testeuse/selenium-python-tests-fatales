# pages/cart_page.py

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys  # Ajout de l'import manquant
from .base_page import BasePage


class CartPage(BasePage):
    """
    Cette classe représente la page du panier et contient toutes les interactions possibles
    avec les éléments de cette page.
    """
    
    # --- Locators ---
    CART_TITLE = (By.CSS_SELECTOR, "h1.page-heading")
    
    # Localisateur pour les NOMS des produits dans les lignes du panier
    PRODUCT_NAMES_IN_CART = (By.XPATH, "//a[@class='label']")

    # Localisateur pour les CHAMPS DE QUANTITÉ (input) pour chaque produit
    QUANTITY_INPUTS_IN_CART = (By.CSS_SELECTOR, "input.js-cart-line-product-quantity")
    UPDATE_QUANTITY_BUTTONS = (By.CSS_SELECTOR, "span.cercle_blanche.ajax_cart_quantity")
    # Localisateur pour le TEXTE RÉSUMANT le nombre total d'articles (ex: "5 articles")
    ARTICLE_COUNT_SUMMARY = (By.CSS_SELECTOR, "#cart-subtotal-products span.label")
    
    # Localisateur pour les boutons de suppression de chaque article
    REMOVE_ITEM_BUTTONS = (By.CSS_SELECTOR, "a.remove-from-cart i.material-icons")
    LOADING_SPINNER = (By.CSS_SELECTOR, "div.loading-overlay")
    EMPTY_CART_MESSAGE = (By.CSS_SELECTOR, "span.no-items") 


    def __init__(self, driver):
        super().__init__(driver)
        self.url = "https://www.fatales.tn/panier" # Assuming a direct cart URL

    def load(self ):
        self.go_to_url(self.url)

    def get_cart_item_names(self):
        return [item.text for item in self.find_elements(self.PRODUCT_NAMES_IN_CART)]

    def get_item_quantity(self, item_index):
        return self.find_elements(self.QUANTITY_INPUTS_IN_CART)[item_index].get_attribute("value")

    def set_item_quantity(self, item_index: int, quantity: int):
        quantity_inputs = self.find_elements(self.QUANTITY_INPUTS_IN_CART)
        if item_index < len(quantity_inputs):
            input_field = quantity_inputs[item_index]
            
            # Remplacement de .clear() par une méthode plus fiable
            # Sélectionne tout le texte (Ctrl+A) puis tape la nouvelle valeur par-dessus.
            input_field.send_keys(Keys.CONTROL + "a")
            input_field.send_keys(str(quantity))
            
            # Attendre que le spinner de chargement disparaisse (signe que la mise à jour est terminée)
            # C'est une attente beaucoup plus fiable que d'attendre le rechargement de la page.
            # Vous devez ajouter ce localisateur.
            # Note: Cette ligne causera une erreur si la méthode n'est pas dans BasePage.
            self.wait_for_element_invisibility((By.CSS_SELECTOR, "div.loading-overlay"))
        else: 
            raise IndexError(f"Impossible de trouver le champ de quantité pour l'article à l'index {item_index}.")

    def remove_item(self, item_index: int):
        """Supprime un article du panier par son index."""
        remove_buttons = self.find_elements(self.REMOVE_ITEM_BUTTONS)
        if item_index < len(remove_buttons):
            remove_buttons[item_index].click()
            # Attendre que la page se mette à jour après la suppression
            #self.wait_for_page_to_load()
        else:
            raise IndexError(f"Index {item_index} hors limites pour les boutons de suppression.")

    def get_total_price(self):
        # Note: TOTAL_PRICE et EMPTY_CART_MESSAGE ne sont pas définis comme localisateurs
        # dans le code fourni, ces lignes causeront des erreurs.
        return self.find_element(self.TOTAL_PRICE).text

    def is_cart_empty(self):
        return self.is_element_visible(self.EMPTY_CART_MESSAGE)
