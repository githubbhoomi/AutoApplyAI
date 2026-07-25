# from selenium import webdriver
# from selenium.webdriver.chrome.service import Service
# from webdriver_manager.chrome import ChromeDriverManager


# class Browser:

#     def __init__(self):
#         options = webdriver.ChromeOptions()

#         # Keep browser open after script finishes (optional for debugging)
#         options.add_experimental_option("detach", True)

#         # Uncomment for background execution later
#         # options.add_argument("--headless=new")

#         self.driver = webdriver.Chrome(
#             service=Service(ChromeDriverManager().install()),
#             options=options
#         )

#         self.driver.maximize_window()

#     def get_driver(self):
#         return self.driver

#     def close(self):
#         self.driver.quit()
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

class Browser:

    def __init__(self):
        options = webdriver.ChromeOptions()

        options.add_experimental_option("detach", True)#to openm the browser
        options.add_argument("--start-maximized")#starts chrome in full screen

#to creating the driver
        self.driver = webdriver.Chrome(
            service=Service(ChromeDriverManager().install()),#download and finds the driver and stats chrome driver 
            options=options
        )

    def get_driver(self):
        return self.driver#store the drive for future use

    def close(self):
        self.driver.quit()