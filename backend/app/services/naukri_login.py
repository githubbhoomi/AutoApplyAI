# from .browser import Browser

# browser = Browser()
# driver = browser.get_driver()

# driver.get("https://www.naukri.com")

# input("Press Enter to close...")

# browser.close()


from backend.app.services.browser import Browser
from backend.app.config import NAUKRI_EMAIL, NAUKRI_PASSWORD

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


def login():

    browser = Browser()
    driver = browser.get_driver()

    wait = WebDriverWait(driver, 20)

    driver.get("https://www.naukri.com")

    # Click Login button
    login_btn = wait.until(
        EC.element_to_be_clickable((By.ID, "login_Layer"))
    )
    login_btn.click()

    # Email
    email = wait.until(
        EC.visibility_of_element_located((By.XPATH, "//input[@placeholder='Enter your active Email ID / Username']"))
    )
    email.send_keys(NAUKRI_EMAIL)

    # Password
    password = driver.find_element(By.XPATH, "//input[@placeholder='Enter your password']")
    password.send_keys(NAUKRI_PASSWORD)

    # Login
    driver.find_element(By.XPATH, "//button[text()='Login']").click()

    input("Press Enter to close...")

    browser.close()


if __name__ == "__main__":
    login()