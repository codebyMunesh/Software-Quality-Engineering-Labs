from selenium import webdriver
import time

# Start Chrome
driver = webdriver.Chrome()

# Website 1 - YouTube
driver.get("https://www.youtube.com")
print("Website 1 - YouTube")
print("Title:", driver.title)
print("URL:", driver.current_url)

time.sleep(2)

# Website 2 - GitHub
driver.get("https://github.com")
print("\nWebsite 2 - GitHub")
print("Title:", driver.title)
print("URL:", driver.current_url)

time.sleep(2)

# Website 3 - Python
driver.get("https://www.python.org")
print("\nWebsite 3 - Python")
print("Title:", driver.title)
print("URL:", driver.current_url)

time.sleep(2)

# Go back twice
driver.back()
time.sleep(2)

driver.back()
time.sleep(2)

print("\nAfter Back Twice:")
print("Title:", driver.title)

# Go forward once
driver.forward()
time.sleep(2)

print("\nAfter Forward Once:")
print("Title:", driver.title)

# Close browser
driver.quit()