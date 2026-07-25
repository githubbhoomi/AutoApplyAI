from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

# Create Chrome options
options = webdriver.ChromeOptions()

# Keeps the browser open after the script ends (optional)
options.add_experimental_option("detach", True)

# Launch Chrome
driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install()),
    options=options
)

driver.get("https://www.google.com")

print(driver.title())

input("Press Enter to close the browser...")

driver.quit()