from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://www.python.org")

time.sleep(3)

header = driver.find_element(By.CSS_SELECTOR, "header")
header.screenshot("header.png")

print("Header screenshot saved.")

driver.quit()