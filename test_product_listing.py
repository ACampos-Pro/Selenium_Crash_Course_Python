import unittest
from selenium import webdriver
from selenium.webdriver.common.by import By

class TestProductListing(unittest.TestCase):
    def setUp(self):
        self.driver = webdriver.Chrome()
        self.driver.get("https://www.saucedemo.com/v1/")
        self.driver.find_element(By.ID, "user-name").send_keys("standard_user")
        self.driver.find_element(By.ID, "password").send_keys("secret_sauce")
        self.driver.find_element(By.ID, "login-button").click()

    def test_products_displayed(self):
        driver = self.driver
        products = driver.find_elements(By.CLASS_NAME, "inventory_item")
        self.assertGreater(len(products), 0)

    def tearDown(self):
        self.driver.quit()

if __name__ == "__main__":
    unittest.main()