import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/AutomationPractice/")
driver.maximize_window()
radios=driver.find_elements(By.XPATH,"//input[@type='radio']")
for radio in radios:
    if radio.get_attribute("value")=="radio3":
        radio.click()
        assert  radio.is_selected()





time.sleep(20)