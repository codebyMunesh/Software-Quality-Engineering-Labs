from selenium import webdriver
import time

# Start Chrome
driver = webdriver.Chrome()

# Maximize browser window
driver.maximize_window()

# First website - LinkedIn
driver.get("https://www.linkedin.com")
time.sleep(2)

print("First Website - LinkedIn")
print("Title:", driver.title)
print("URL:", driver.current_url)

# Second website - GitHub
driver.get("https://github.com")
time.sleep(2)

print("\nSecond Website - GitHub")
print("Title:", driver.title)
print("URL:", driver.current_url)

# Go Back
driver.back()
time.sleep(2)

print("\nAfter Back:")
print("Title:", driver.title)

# Go Forward
driver.forward()
time.sleep(2)

print("\nAfter Forward:")
print("Title:", driver.title)

# Refresh
driver.refresh()
time.sleep(2)

print("\nAfter Refresh:")
print("Title:", driver.title)

# Close browser
driver.quit()