from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import os

from PIL import Image
from pytesseract import pytesseract
path_to_tesseract = r"./drivers/tesseract.exe"
pytesseract.tesseract_cmd = path_to_tesseract
def read_image(driver):
    image_path = directory + r"./captacha.png"
    driver.save_screenshot(image_path)
    image = Image.open(image_path)
    left = 275
    top = 590
    right = left + 135
    bottom = top + 35
    image = image.crop((left, top, right, bottom))
    image.save(image_path, "png")
    img = Image.open(image_path)
    text = pytesseract.image_to_string(img)
    image.close()
    os.remove(image_path)
    return text[:-1]

options = webdriver.ChromeOptions() 
options.add_experimental_option("useAutomationExtension", False)
options.add_experimental_option("excludeSwitches", ["enable-automation", "enable-logging"])
driver = webdriver.Chrome(options = options, executable_path=r"./drivers/chromedriver.exe")
driver.implicitly_wait(0.5)

# CHANGE THESE TWO VARIABLES TO YOUR OWN CREDENTIALS
user = "VOLUNTEER_ID"
code = "NATIONAL_ID"

directory = os.path.dirname(os.path.realpath(__file__))
save_path = directory + r"./result.png"

while True:
    # you can change the url to the year you want, just make sure to change the url in the next line as well
    driver.get("https://register1.sanjesh.org/NOET_Sarasari_FinalResult140106/")

    userinput = driver.find_element(By.ID, "ctl00_MainContent_txtApplicantID1")
    userinput.send_keys(user)
    codeinput = driver.find_element(By.ID, "ctl00_MainContent_txtCertificateNo1")
    codeinput.send_keys(code)
    security = driver.find_element(By.ID, "ctl00_MainContent_txtSecurity1")
    captcha = read_image(driver)
    # if the captcha is not 3 digits, try again (captcha was always 3 digits when I tested, but it might be different for you)
    if len(captcha) != 3 or not captcha.isdigit():
        continue
    security.send_keys(captcha)
    next_button = driver.find_element(By.ID, "ctl00_MainContent_btnOk1")
    next_button.click()
    # check whether the captcha was correct, if not, try again
    if "عبارت امنيتي را به درستي وارد نماييد" in driver.page_source:
        continue
    break

driver.save_screenshot(save_path)
exit_button = driver.find_element(By.ID, "ctl00_MainContent_btnExit")
exit_button.click()
driver.close()