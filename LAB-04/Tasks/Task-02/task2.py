from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://demoqa.com/alerts")

driver.find_element(By.ID, "confirmButton").click()

alert = driver.switch_to.alert
print("Alert:", alert.text)
alert.dismiss()

result = driver.find_element(By.ID, "confirmResult").text
print("Result:", result)

driver.quit()