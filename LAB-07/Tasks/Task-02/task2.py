
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://demoqa.com/automation-practice-form")

time.sleep(2)

phone = driver.find_element(By.ID, "userNumber")

phone.send_keys("abc123xyz")

time.sleep(1)

entered_value = phone.get_attribute("value")

print("Entered Phone Number:", entered_value)

if any(char.isalpha() for char in entered_value):
    print("Test Failed: Alphabetical characters are accepted.")
else:
    print("Test Passed: Alphabetical characters are not accepted.")

driver.quit()
