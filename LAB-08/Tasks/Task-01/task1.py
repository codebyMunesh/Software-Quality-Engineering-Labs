
import unittest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class LoginPageTests(unittest.TestCase):

    BASE_URL = "https://the-internet.herokuapp.com/login"

    def setUp(self):
        self.driver = webdriver.Chrome()
        self.driver.get(self.BASE_URL)
        self.wait = WebDriverWait(self.driver, 10)

    def login(self, username, password):
        self.driver.find_element(By.ID, "username").send_keys(username)
        self.driver.find_element(By.ID, "password").send_keys(password)
        self.driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()
        return self.wait.until(
            EC.visibility_of_element_located((By.ID, "flash"))
        ).text.lower()

    def test_TC01_valid_login(self):
        result = self.login("tomsmith", "SuperSecretPassword!")
        self.assertIn("you logged into", result)
        print("TC01 PASS: Valid login successful.")

    def test_TC02_invalid_password(self):
        result = self.login("tomsmith", "wrongpass")
        self.assertIn("invalid", result)
        print("TC02 PASS: Invalid password rejected.")

    def test_TC03_invalid_username(self):
        result = self.login("wrong", "SuperSecretPassword!")
        self.assertIn("invalid", result)
        print("TC03 PASS: Invalid username rejected.")

    def test_TC04_empty_username(self):
        result = self.login("", "SuperSecretPassword!")
        self.assertIn("invalid", result)
        print("TC04 PASS: Empty username rejected.")

    def test_TC05_empty_password(self):
        result = self.login("tomsmith", "")
        self.assertIn("invalid", result)
        print("TC05 PASS: Empty password rejected.")

    def test_TC06_both_fields_empty(self):
        result = self.login("", "")
        self.assertIn("invalid", result)
        print("TC06 PASS: Empty credentials rejected.")

    def test_TC07_sql_injection(self):
        result = self.login("' OR '1'='1", "anything")
        self.assertIn("invalid", result)
        print("TC07 PASS: SQL injection input rejected.")

    def test_TC08_max_length_input(self):
        username = self.driver.find_element(By.ID, "username")
        password = self.driver.find_element(By.ID, "password")

        username.send_keys("A" * 300)
        password.send_keys("B" * 300)

        self.assertLessEqual(len(username.get_attribute("value")), 299)
        print("TC08 PASS: Maximum length enforced.")

    def test_TC09_case_sensitivity(self):
        result = self.login("TOMSMITH", "SuperSecretPassword!")
        self.assertIn("invalid", result)
        print("TC09 PASS: Username is case-sensitive.")

    def test_TC10_remember_me(self):
        remember = self.driver.find_elements(
            By.ID, "remember"
        )

        self.assertTrue(remember, "Remember Me option is not available.")
        print("TC10 PASS: Remember Me option found.")

    def tearDown(self):
        self.driver.quit()


if __name__ == "__main__":
    unittest.main(verbosity=2)
