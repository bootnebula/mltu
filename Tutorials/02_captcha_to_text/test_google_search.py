# filepath: /Users/akhil/Documents/pearl/mltu/Tutorials/02_captcha_to_text/test_google_search.py
import os

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


options = Options()

chromium_binary = os.environ.get(
    "CHROMIUM_BINARY",
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
)
if os.path.isfile(chromium_binary):
    options.binary_location = chromium_binary
options.add_argument("--start-maximized")

driver = webdriver.Chrome(options=options)

try:
    wait = WebDriverWait(driver, 20)
    driver.get("https://pearl.registration.kerala.gov.in/regd_doc_view.php?tok=44j3s2akj4sddd")

    search_box = wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//textarea[@name='q'] | //input[@name='q']")
        )
    )
    search_box.send_keys("BrowserStack Selenium")
    search_box.send_keys(Keys.RETURN)

    wait.until(
        EC.presence_of_element_located(
            (By.XPATH, "//h3[contains(normalize-space(), 'BrowserStack')]")
        )
    )
    print("Google search automation passed")
except Exception as error:
    print(f"Google search automation failed: {error}")
    raise
finally:
    driver.quit()