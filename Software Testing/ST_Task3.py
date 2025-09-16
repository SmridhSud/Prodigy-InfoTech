from selenium import webdriver
from selenium.webdriver.common.by import By
import unittest

class LoginTests(unittest.TestCase):

    def setUp(self):
        self.driver = webdriver.Chrome()
        self.driver.get("https://www.saucedemo.com/")   # Fixed typo in URL

    def test_valid_login(self):
        driver = self.driver
        driver.find_element(By.ID, "user-name").send_keys("standard_user")  # Corrected username field and test data
        driver.find_element(By.ID, "password").send_keys("secret_sauce")
        driver.find_element(By.ID, "login-button").click()

        # Wait for the element to load or check for a known element after login
        # Use an element unique to logged-in state, e.g., products page header, not "welcome-message"
        products_title = driver.find_element(By.CLASS_NAME, "title").text
        self.assertIn("Products", products_title)

    def test_invalid_login_wrong_credentials(self):
        driver = self.driver
        driver.find_element(By.ID, "user-name").send_keys("invalidUser")
        driver.find_element(By.ID, "password").send_keys("wrongPass")
        driver.find_element(By.ID, "login-button").click()

        # Error message element on Sauce Demo is inside a div with data-test="error"
        error_text = driver.find_element(By.CSS_SELECTOR, '[data-test="error"]').text
        self.assertIn("Epic sadface", error_text)

    def test_invalid_login_empty_fields(self):
        driver = self.driver
        driver.find_element(By.ID, "login-button").click()

        error_text = driver.find_element(By.CSS_SELECTOR, '[data-test="error"]').text
        self.assertIn("Username is required", error_text)  # It shows first relevant error message 

    def tearDown(self):
        self.driver.quit()

if __name__ == "__main__":
    unittest.main()