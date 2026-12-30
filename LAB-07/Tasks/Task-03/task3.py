
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()
driver.get("data:text/html,<html><body><h2>Registration Form</h2><input id='password' type='password' " \
"placeholder='Password'><br><br><input id='confirmPassword' type='password' placeholder='Confirm Password'><br><br><button " \
"id='submit' onclick=\"document.getElementById('result').innerText=document.getElementById('password')"
".value===document.getElementById('confirmPassword').value?'Passwords Match':'Passwords Do Not Match'\""
">Register</button><p id='result'></p></body></html>")
password = driver.find_element(By.ID, "password")
confirm = driver.find_element(By.ID, "confirmPassword")
password.send_keys("Test12345")
confirm.send_keys("Test67890")
driver.find_element(By.ID, "submit").click()
time.sleep(1)
result = driver.find_element(By.ID, "result").text
print("Password:", password.get_attribute("value"))
print("Confirm Password:", confirm.get_attribute("value"))
print("Validation Result:", result)
if result == "Passwords Do Not Match":
    print("Test Passed: Mismatched passwords detected.")
else:
    print("Test Failed.")
driver.quit()
