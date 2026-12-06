import unittest
from selenium import webdriver
from datetime import datetime

class ScreenshotTest(unittest.TestCase):

    def setUp(self):
        self.driver = webdriver.Chrome()

    def test_page_title(self):
        self.driver.get("https://www.google.com")

        try:
            assert "WrongTitle" in self.driver.title
        except AssertionError:
            name = datetime.now().strftime("%Y%m%d_%H%M%S")
            self.driver.save_screenshot("failure_" + name + ".png")
            print("Failure screenshot saved.")
            raise

    def tearDown(self):
        self.driver.quit()

if __name__ == "__main__":
    unittest.main()