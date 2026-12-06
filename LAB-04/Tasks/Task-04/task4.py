from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://demoqa.com/alerts")

driver.find_element(By.ID, "confirmButton").click()
driver.switch_to.alert.accept()

result1 = driver.find_element(By.ID, "confirmResult").text
print("Accept Result:", result1)

driver.find_element(By.ID, "confirmButton").click()
driver.switch_to.alert.dismiss()

result2 = driver.find_element(By.ID, "confirmResult").text
print("Dismiss Result:", result2)

driver.quit()