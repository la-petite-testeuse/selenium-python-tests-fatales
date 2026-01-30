from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def go_to_url(self, url):
        self.driver.get(url)

    def get_title(self):
        return self.driver.title

    def find_element(self, by_locator):
        return self.wait.until(EC.visibility_of_element_located(by_locator))

    def find_elements(self, by_locator):
        return self.wait.until(EC.visibility_of_all_elements_located(by_locator))

    def click(self, by_locator):
        self.find_element(by_locator).click()

    def clear(self, by_locator):
        self.find_element(by_locator).clear()
    

    def move_to_element(self, element):
        actions = ActionChains(self.driver)
        actions.move_to_element(element).perform()

    def input_text(self, by_locator, text):
        element = self.find_element(by_locator)
        element.clear()
        element.send_keys(text)

    
    def is_element_visible(self, by_locator):
        try:
            return self.find_element(by_locator).is_displayed()
        except:
            return False
        
    def wait_for_element_invisibility(self, by_locator: tuple):
        self.wait.until(EC.invisibility_of_element_located(by_locator))
