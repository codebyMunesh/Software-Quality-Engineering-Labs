
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.w3schools.com/html/html_forms.asp")

inputs = driver.find_elements(
    By.CSS_SELECTOR, 'input[type="text"]')

print("Total text inputs:", len(inputs))

for element in inputs:
    print("Input ID:", element.get_attribute("id"))

driver.quit()
