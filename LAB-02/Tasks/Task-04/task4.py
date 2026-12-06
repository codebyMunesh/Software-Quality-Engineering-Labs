
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.w3schools.com/html/html_tables.asp")

# Step 1: Locate the 2nd cell in the 3rd row
cell = driver.find_element(
    By.XPATH, '//table[@id="customers"]//tr[3]/td[2]'
)

# Step 2: Print the cell's text
print("Cell text:", cell.text)

driver.quit()
