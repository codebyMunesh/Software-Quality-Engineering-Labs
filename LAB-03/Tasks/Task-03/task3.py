from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://demoqa.com/automation-practice-form")

male = driver.find_element(By.ID, "gender-radio-1")
female = driver.find_element(By.ID, "gender-radio-2")
other = driver.find_element(By.ID, "gender-radio-3")

# Select Male
driver.find_element(By.XPATH, "//label[@for='gender-radio-1']").click()

print("Male selected:", male.is_selected())
print("Female selected:", female.is_selected())
print("Other selected:", other.is_selected())

# Select Female
driver.find_element(By.XPATH, "//label[@for='gender-radio-2']").click()

print("\nAfter selecting Female:")
print("Male selected:", male.is_selected())
print("Female selected:", female.is_selected())
print("Other selected:", other.is_selected())

driver.quit()