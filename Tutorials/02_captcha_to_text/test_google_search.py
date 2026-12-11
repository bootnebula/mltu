# filepath: /Users/akhil/Documents/pearl/mltu/Tutorials/02_captcha_to_text/test_google_search.py
import os

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait





def step1():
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
        driver.get("https://pearl.registration.kerala.gov.in/index.php")

        doc_box = wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//a[normalize-space()='Document Details']")
        )
        )

        doc_box.click()


        DISTRICT =  "Thrissur"
        SRO =  "Vadakkumkara"
        DOCNO =  "1234"
        YEAR=  "2023"

        district_box = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//select[@id='district']"))
        )

        district_select = Select(district_box)
        district_select.select_by_visible_text(DISTRICT)
        print(f"Selected district: {district_select.first_selected_option.text}")

        sro = wait.until(
                    EC.element_to_be_clickable((By.XPATH, "//select[@id='sro']"))
                )
        


        sro_select = Select(sro)
        sro_select.select_by_visible_text(SRO)
        print(f"Selected sro: {sro_select.first_selected_option.text}")

    #//a[normalize-space()='Document Details']docno
    
        docno = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//input[@id='docno'] ")))

        docno.send_keys(DOCNO)

        year = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//input[@id='year'] "))) 
        year.send_keys(YEAR)


        print("Google search automation passed")
    except Exception as error:
        print(f"Google search automation failed: {error}")
        raise
    return driver
#step1()

def step2(driver):
    wait = WebDriverWait(driver, 20)
    CAPTCHA="123456"
    captch = wait.until(
        EC.element_to_be_clickable((By.XPATH, "//input[@id='imgtext'] ")))

    captch.send_keys(CAPTCHA)

    print("captcha  automation passed")