import pytest
from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService


@pytest.fixture(scope="function")
def setup_driver():
    # Setup Chrome WebDriver
    options = webdriver.ChromeOptions()
    options.add_argument("--headless")  # Run in headless mode
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    #options.add_argument("--window-size=1920,1080")
    
    driver = webdriver.Chrome(service=ChromeService())
    driver.implicitly_wait(10) # Implicit wait for elements to appear
    driver.maximize_window()
    yield driver
    driver.quit()
