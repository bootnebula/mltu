import os
import time

from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait


CAPTCHA_OUTPUT = os.path.join(
    os.path.dirname(__file__),
    "Datasets",
    "pearls1",
    "captch1.png",
)
driver = None

def capture_captcha(driver, wait, retries=3):
    os.makedirs(os.path.dirname(CAPTCHA_OUTPUT), exist_ok=True)

    for attempt in range(1, retries + 1):
        try:
            if os.path.exists(CAPTCHA_OUTPUT):
                os.remove(CAPTCHA_OUTPUT)

            image_element = wait.until(
                EC.visibility_of_element_located((By.XPATH, "//img[@id='captchaImage']"))
            )

            wait.until(
                lambda current_driver: current_driver.execute_script(
                    "const image = arguments[0];"
                    "return image.complete && image.naturalWidth > 0 "
                    "&& image.naturalHeight > 0;",
                    image_element,
                )
            )

            driver.execute_script(
                "arguments[0].scrollIntoView({block: 'center', inline: 'center'});",
                image_element,
            )
            time.sleep(0.5)

            if image_element.screenshot(CAPTCHA_OUTPUT):
                if os.path.isfile(CAPTCHA_OUTPUT) and os.path.getsize(CAPTCHA_OUTPUT) > 100:
                    print(f"CAPTCHA screenshot saved: {CAPTCHA_OUTPUT}")
                    return image_element

            raise RuntimeError("CAPTCHA1 screenshot was empty or could not be saved")
        except Exception as error:
            print(f"CAPTCHA capture attempt {attempt}/{retries} failed: {error}")
            if attempt == retries:
                raise
            time.sleep(1)




def select_sro(wait, sro_name, retries=3):
    xpath = "//select[@id='sro']"

    for attempt in range(1, retries + 1):
        try:
            wait.until(EC.presence_of_element_located((By.XPATH, xpath)))

            wait.until(lambda driver: any(
                option.text.strip() == sro_name
                for option in Select(driver.find_element(By.XPATH, xpath)).options
            ))

            sro_element = wait.until(EC.element_to_be_clickable((By.XPATH, xpath)))
            sro_select = Select(sro_element)
            sro_select.select_by_visible_text(sro_name)
            print(f"Selected sro: {sro_select.first_selected_option.text}")
            return sro_select
        except Exception as error:
            print(f"SRO selection attempt {attempt}/{retries} failed: {error}")
            if attempt == retries:
                raise
            time.sleep(1)

def step1(DOCNO):
    options = Options()

    chromium_binary = os.environ.get(
    "CHROMIUM_BINARY",
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
)
    if os.path.isfile(chromium_binary):
        options.binary_location = chromium_binary
    options.add_argument("--start-maximized")
    options.add_argument("--headless")
    driver = webdriver.Chrome(options=options)

    try:
        wait = WebDriverWait(driver, 20)
        driver.get("https://pearl.registration.kerala.gov.in/index.php")

        search_box = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//a[normalize-space()='Search/Query']")))
        ActionChains(driver).move_to_element(search_box).pause(2).perform()
       # search_box.click() 

        doc_box = wait.until(
        EC.element_to_be_clickable(
            (By.XPATH, "//a[normalize-space()='Document Details']")
        )
        )

        doc_box.click()


        DISTRICT =  "Thrissur"
        SRO =  "Vadakkumkara"
        #DOCNO =  "870"
        YEAR=  "1978"

        image_element = capture_captcha(driver, wait)


        district_box = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//select[@id='district']"))
        )

        
          # Wait for 2 seconds to ensure the dropdown is fully loaded
        
        district_select = Select(district_box)
        district_select.select_by_visible_text(DISTRICT)
        print(f"Selected district: {district_select.first_selected_option.text}")

        select_sro(wait, SRO)

    #//a[normalize-space()='Document Details']docno
    
        docno = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//input[@id='docno'] ")))

        docno.send_keys(DOCNO)

   

        year = wait.until(
            EC.element_to_be_clickable((By.XPATH, "//input[@id='year'] "))) 
        year.send_keys(YEAR)


        print(f"Google search automation doc no {DOCNO}  Year :{YEAR}" )
    except Exception as error:
        print(f"Google search automation failed: {error}")
        raise
    return wait,driver
#step1("1")

def step2(wait,number):
   # wait = WebDriverWait(driver, 20)
    CAPTCHA=number
    captch = wait.until(
        EC.element_to_be_clickable((By.XPATH, "//input[@id='imgtext'] ")))

    captch.send_keys(CAPTCHA)
    time.sleep(2)
    print(f"captcha : {CAPTCHA} automation progress" )

def step3(wait, docno, driver):
        try:
            submit_button = wait.until(
                EC.element_to_be_clickable((By.XPATH, "(//input[@id='search'])[1]"))
            )
            submit_button.click()
            print("Form submitted successfully.")
            try:
                wait.until(EC.presence_of_element_located((By.XPATH, "(//img[@alt='no data'])[1]")))
                return 1    
            except Exception as error:
                print(f"Form submission successful, searching continue: {error}")
  
            wait.until(EC.presence_of_element_located((By.XPATH, "//td[normalize-space()='Claimant Details']")))
            print("Serch results loaded successfully.")
            screenshot_output = os.path.join(
                os.path.dirname(__file__),
                "Datasets",
                "pearls1",
                f"form_submission_success{docno or 'unknown'}.png",
            )
            os.makedirs(os.path.dirname(screenshot_output), exist_ok=True)

            webdriver_instance = getattr(wait, "_driver", None)
            if webdriver_instance is None:
                raise RuntimeError("WebDriver instance is unavailable")

            if not webdriver_instance.save_screenshot(screenshot_output):
                raise RuntimeError("Could not save form submission screenshot")

            if not os.path.isfile(screenshot_output) or os.path.getsize(screenshot_output) <= 100:
                raise RuntimeError("Saved screenshot is missing or empty")

            print(f"screen shot captured successfully: {screenshot_output}")
            return 2
        except Exception as error:
            print(f"Form submission attempt failed: {error}")
            print("If results failed try change image button.")
            reloadBig=wait.until(EC.presence_of_element_located((By.XPATH, "//img[@title='Click here to change the character verification code']")))
            reloadBig.click()
            print("************************change CATCH TO NEW ***********.")
            capture_captcha(driver, wait,1)
            print("************************DONE CATCH TO NEW ***********.")
            return 0

def step4(wait, docno, flag):
        print(f"ste4 called with flag: {flag} and docno: {docno}")
        try:
            if  flag==2:
                wait.until(EC.presence_of_element_located((By.XPATH, "//td[contains(text(),'പ്രഭാകരൻ')]")))
                print("Serch results പ്രഭാകരൻ loaded successfully.")
                screenshot_output = os.path.join(
                    os.path.dirname(__file__),
                    "Datasets",
                    "pearls1",
                    f"match_success{docno or 'unknown'}.png",
                )
                os.makedirs(os.path.dirname(screenshot_output), exist_ok=True)

                webdriver_instance = getattr(wait, "_driver", None)
                if webdriver_instance is None:
                    raise RuntimeError("WebDriver instance is unavailable")

                if not webdriver_instance.save_screenshot(screenshot_output):
                    raise RuntimeError("Could not save form submission screenshot")

                if not os.path.isfile(screenshot_output) or os.path.getsize(screenshot_output) <= 100:
                    raise RuntimeError("Saved screenshot is missing or empty")

                print(f"docno  successfully matched: {screenshot_output}")
                return True
            if flag==1:
                print(f"No Records found! {docno}")
                raise Exception(f"No Records found! {docno}")
        except Exception as error:
            print(f"match submission attempt failed: {error}")
            print("If results failed try change image button.cature screens hot *****")
            screenshot_output = os.path.join(
                os.path.dirname(__file__),
                "Datasets",
                "pearls1",
                f"notfound_failed{docno or 'unknown'}.png",
            )
            os.makedirs(os.path.dirname(screenshot_output), exist_ok=True)
            webdriver_instance = getattr(wait, "_driver", None)
            if webdriver_instance is None:
                raise RuntimeError("WebDriver instance is unavailable")

            if not webdriver_instance.save_screenshot(screenshot_output):
                raise RuntimeError("Could not save form submission screenshot")

            if not os.path.isfile(screenshot_output) or os.path.getsize(screenshot_output) <= 100:
                raise RuntimeError("Saved screenshot is missing or empty")
    
            print(f"no--docno  successfully matched: {screenshot_output}")
            return False