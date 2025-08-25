import unittest
from selenium import webdriver
from selenium.webdriver.common.by import By

class TestAddToCart(unittest.TestCase):
    def setUp(self):
        self.driver = webdriver.Chrome()
        self.driver.get("https://www.saucedemo.com/v1/")
        self.driver.find_element(By.ID, "user-name").send_keys("standard_user")
        self.driver.find_element(By.ID, "password").send_keys("secret_sauce")
        self.driver.find_element(By.ID, "login-button").click()

    def test_add_item_to_cart(self):
        driver = self.driver
        driver.find_element(By.CLASS_NAME, "btn_inventory").click()
        cart_badge = driver.find_element(By.CLASS_NAME, "fa-layers-counter")
        self.assertEqual(cart_badge.text, "1")

    def tearDown(self):
        self.driver.quit()

if __name__ == "__main__":
    unittest.main()