
import unittest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import StaleElementReferenceException


class AccountLockoutTest(unittest.TestCase):

    def setUp(self):
        self.driver = webdriver.Chrome()
        self.wait = WebDriverWait(
            self.driver,
            10,
            ignored_exceptions=[StaleElementReferenceException]
        )
        self.driver.get("https://the-internet.herokuapp.com/login")

    def login(self, username, password):

        username_field = self.driver.find_element(By.ID, "username")
        password_field = self.driver.find_element(By.ID, "password")

        username_field.clear()
        password_field.clear()

        username_field.send_keys(username)
        password_field.send_keys(password)

        self.driver.find_element(
            By.CSS_SELECTOR, "button[type='submit']"
        ).click()

        return self.wait.until(
            lambda d: d.find_element(By.ID, "flash").text.lower()
        )

    def test_account_lockout_after_five_attempts(self):

        for attempt in range(5):
            result = self.login("tomsmith", "wrongpass")
            print(f"Failed Login Attempt {attempt + 1}: {result}")

        result = self.login("tomsmith", "SuperSecretPassword!")

        if "you logged into" in result:
            print("FAIL: Account was not locked after 5 failed attempts.")
            self.fail("Account lockout is not implemented.")
        else:
            print("PASS: Account was locked after 5 failed attempts.")

    def tearDown(self):
        self.driver.quit()


if __name__ == "__main__":
    unittest.main(verbosity=2)
