
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.w3schools.com/html/html_forms.asp")

element1 = driver.find_element(By.ID, "fname")
print("Found using ID:", element1.get_attribute("id"))

element2 = driver.find_element(By.NAME, "fname")
print("Found using NAME:", element2.get_attribute("name"))

element3 = driver.find_element(By.CSS_SELECTOR, "input#fname")
print("Found using CSS Selector:", element3.get_attribute("id"))

driver.quit()
