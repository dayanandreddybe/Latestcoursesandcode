import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/AutomationPractice/")
driver.maximize_window()
driver.find_element(By.CSS_SELECTOR,"#name").send_keys("Dayanand")
driver.find_element(By.CSS_SELECTOR,"#alertbtn").click()
alt=driver.switch_to.alert
print(alt.text)
alt.accept()







time.sleep(20)