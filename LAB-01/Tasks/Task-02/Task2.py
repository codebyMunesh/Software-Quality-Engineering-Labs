from selenium import webdriver
import time

# Start Chrome
driver = webdriver.Chrome()

# Page 1 - Facebook
driver.get("https://www.facebook.com")
time.sleep(2)

# Page 2 - Instagram
driver.get("https://www.instagram.com")
time.sleep(2)

# Page 3 - GitHub
driver.get("https://github.com")
time.sleep(2)

# Go back twice
driver.back()
time.sleep(2)

driver.back()
time.sleep(2)

# Print title after going back twice
print("After Back Twice:")
print("Title:", driver.title)

# Go forward once
driver.forward()
time.sleep(2)

# Print title after going forward
print("\nAfter Forward Once:")
print("Title:", driver.title)

# Close browser
driver.quit()