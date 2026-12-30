
import unittest
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait


class ParametrizedLoginTest(unittest.TestCase):

    BASE_URL = "https://the-internet.herokuapp.com/login"

    def setUp(self):
        self.driver = webdriver.Chrome()
        self.wait = WebDriverWait(self.driver, 10)

    def login(self, username, password):

        self.driver.get(self.BASE_URL + "/logout")
        self.driver.get(self.BASE_URL)

        user_field = self.driver.find_element(By.ID, "username")
        pass_field = self.driver.find_element(By.ID, "password")

        if username:
            user_field.send_keys(username)

        if password:
            pass_field.send_keys(password)

        form = self.driver.find_element(By.TAG_NAME, "form")

        if not form.get_attribute("novalidate"):
            is_valid = self.driver.execute_script(
                "return arguments[0].checkValidity();", form
            )

            if not is_valid:
                return "required field validation"

        self.driver.find_element(
            By.CSS_SELECTOR, "button[type='submit']"
        ).click()

        result = self.wait.until(
            lambda d: d.execute_script("""
                var flash = document.querySelector('#flash');
                return flash ? flash.innerText.toLowerCase() : false;
            """)
        )

        return result

    def test_multiple_login_combinations(self):

        test_data = [
            ("tomsmith", "wrongpass", False),
            ("wronguser", "SuperSecretPassword!", False),
            ("", "SuperSecretPassword!", False),
            ("tomsmith", "", False),
            ("", "", False),
            ("tomsmith", "SuperSecretPassword!", True)
        ]

        for username, password, expected in test_data:

            with self.subTest(username=username, password=password):

                result = self.login(username, password)

                if expected:
                    self.assertIn("you logged into", result)
                    print("PASS: Valid login")

                else:
                    self.assertTrue(
                        "invalid" in result or "required" in result,
                        f"Unexpected result: {result}"
                    )
                    print(f"PASS: Login rejected - {username}")

    def tearDown(self):
        self.driver.quit()


if __name__ == "__main__":
    unittest.main(verbosity=2)
