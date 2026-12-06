from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://demoqa.com/alerts")

driver.find_element(By.ID, "alertButton").click()
alert = driver.switch_to.alert
print("Simple Alert:", alert.text)
alert.accept()

driver.find_element(By.ID, "confirmButton").click()
alert = driver.switch_to.alert
print("Confirmation:", alert.text)
alert.accept()

print("Confirmation Result:", driver.find_element(By.ID, "confirmResult").text)

button = driver.find_element(By.ID, "promtButton")
driver.execute_script("arguments[0].click();", button)

alert = driver.switch_to.alert
print("Prompt:", alert.text)
alert.send_keys("Munesh")
alert.accept()

print("Prompt Result:", driver.find_element(By.ID, "promptResult").text)

driver.quit()