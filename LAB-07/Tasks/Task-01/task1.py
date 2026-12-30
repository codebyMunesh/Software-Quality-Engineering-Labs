
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("https://demoqa.com/automation-practice-form")
time.sleep(2)
submit_btn = driver.find_element(By.ID, "submit")
driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", submit_btn)
time.sleep(1)
driver.execute_script("arguments[0].click();", submit_btn)
time.sleep(2)
first_name = driver.find_element(By.ID, "firstName")
color = first_name.value_of_css_property("border-color")
print("First Name Border Color:", color)
if "220, 53, 69" in color:
    print("Red validation detected.")
else:
    print("Validation border color:", color)

driver.quit()
