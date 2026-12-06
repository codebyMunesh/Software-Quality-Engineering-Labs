from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://demoqa.com/automation-practice-form")

driver.find_element(By.ID, "firstName").send_keys("Ali")
driver.find_element(By.ID, "lastName").send_keys("Khan")
driver.find_element(By.ID, "userEmail").send_keys("ali@example.com")

driver.find_element(By.XPATH, "//label[@for='gender-radio-1']").click()

driver.find_element(By.ID, "userNumber").send_keys("03001234567")

print("First name:", driver.find_element(By.ID, "firstName").get_attribute("value"))
print("Last name:", driver.find_element(By.ID, "lastName").get_attribute("value"))
print("Email:", driver.find_element(By.ID, "userEmail").get_attribute("value"))
print("Mobile:", driver.find_element(By.ID, "userNumber").get_attribute("value"))
print("Male selected:", driver.find_element(By.ID, "gender-radio-1").is_selected())

driver.quit()