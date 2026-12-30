import unittest
from urllib.parse import quote
from selenium import webdriver
from selenium.webdriver.common.by import By

FORM_HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Age Validation Form</title>
</head>
<body>
    <h2>Age Registration Form</h2>

    <form id="ageForm">
        <label>Enter Age:</label>
        <input type="number" id="age">
        <button type="button" id="register"
            onclick="document.getElementById('result').innerText =
            (document.getElementById('age').value >= 18 &&
            document.getElementById('age').value <= 60)
            ? 'Accepted' : 'Error';">
            Register
        </button>
    </form>

    <p id="result"></p>
    <p id="validationMessage"></p>
</body>
</html>
"""

TEST_CASES = [
    ('TC01', 'EP', '0', 'Invalid (<18)', 'Error'),
    ('TC02', 'EP', '15', 'Valid (18-60)', 'Accepted'),
    ('TC03', 'EP', '75', 'Invalid (>60)', 'Error'),
    ('TC04', 'BVA', '17', 'Lower - 1', 'Error'),
    ('TC05', 'BVA', '18', 'Lower Bound', 'Accepted'),
    ('TC06', 'BVA', '19', 'Lower + 1', 'Accepted'),
    ('TC07', 'BVA', '59', 'Upper - 1', 'Accepted'),
    ('TC08', 'BVA', '60', 'Upper Bound', 'Accepted'),
    ('TC09', 'BVA', '61', 'Upper + 1', 'Error'),
    ('TC10', 'EP', '-5', 'Negative', 'Error'),
]


class AgeFieldTests(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.driver = webdriver.Chrome()

    @classmethod
    def tearDownClass(cls):
        cls.driver.quit()

    def try_age(self, value):
        self.driver.get(
            'data:text/html;charset=utf-8,' + quote(FORM_HTML)
        )

        age = self.driver.find_element(By.ID, 'age')
        age.send_keys(value)

        self.driver.find_element(By.ID, 'register').click()

        result = self.driver.find_element(By.ID, 'result').text

        actual = 'Accepted' if result == 'Accepted' else 'Error'

        return actual, age.get_attribute('validationMessage')

    def test_age_field(self):
        """EP and BVA test cases for the Age field (valid 18-60)"""

        print(
            f"\n{'TC':6}{'Tech':6}{'Input':7}"
            f"{'Partition':15}{'Expected':10}"
            f"{'Actual':10}{'Status':8}{'Message'}"
        )

        for tc, tech, value, partition, expected in TEST_CASES:

            with self.subTest(tc=tc):
                actual, message = self.try_age(value)

                status = 'Pass' if actual == expected else 'Fail'

                print(
                    f"{tc:6}{tech:6}{value:7}"
                    f"{partition:15}{expected:10}"
                    f"{actual:10}{status:8}{message}"
                )

                self.assertEqual(actual, expected)


if __name__ == '__main__':
    unittest.main(verbosity=2)