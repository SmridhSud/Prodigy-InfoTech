from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import unittest

class EcommerceCheckoutTests(unittest.TestCase):

    def setUp(self):
        self.driver = webdriver.Chrome()
        self.driver.get("http://www.automationpractice.pl/index.php")
        self.wait = WebDriverWait(self.driver, 10)

    def test_checkout_flow(self):
        driver = self.driver
        wait = self.wait

        # Add first item to cart - find by button class or text available
        add_buttons = driver.find_elements(By.CLASS_NAME, "ajax_add_to_cart_button")
        self.assertTrue(len(add_buttons) > 0, "No add to cart buttons found")
        add_buttons[0].click()

        # Wait for modal/pop up then continue shopping or proceed to cart
        # Example waiting for confirmation popup and click "Proceed to checkout"
        proceed_button = wait.until(EC.element_to_be_clickable((By.XPATH, "//a[@title='Proceed to checkout']")))
        proceed_button.click()

        # Verify cart page URL or title contains Cart
        self.assertIn("order", driver.current_url)

        # Proceed to checkout
        checkout_button = wait.until(EC.element_to_be_clickable((By.XPATH, "//a[contains(@class, 'standard-checkout')]")))
        checkout_button.click()

        # Fill form fields (you may have to update ids/names according to the actual form)
        wait.until(EC.presence_of_element_located((By.ID, "firstname"))).send_keys("John")
        driver.find_element(By.ID, "lastname").send_keys("Doe")
        driver.find_element(By.ID, "address1").send_keys("123 Elm Street")
        driver.find_element(By.ID, "city").send_keys("New York")
        driver.find_element(By.ID, "postcode").send_keys("10001")
        driver.find_element(By.ID, "phone_mobile").send_keys("1234567890")

        # More steps needed here based on actual checkout workflow of the site

        # Finally, place order and confirm success message

    def tearDown(self):
        self.driver.quit()

if __name__ == "__main__":
    unittest.main()