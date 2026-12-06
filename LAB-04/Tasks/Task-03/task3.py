from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://demoqa.com/alerts")

driver.find_element(By.ID, "promtButton").click()

alert = driver.switch_to.alert
alert.send_keys("Munesh")
alert.accept()

result = driver.find_element(By.ID, "promptResult").text
print("Result:", result)

if "Munesh" in result:
    print("Name verified successfully.")

driver.quit()