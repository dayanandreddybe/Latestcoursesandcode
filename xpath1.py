import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.get("https://www.w3schools.com/")
driver.maximize_window()
driver.implicitly_wait(10)

#absolute xpath
#driver.find_element(By.XPATH,"/html/body/div[2]/div[1]/nav/a[3]").click()
#Relative xpath
#driver.find_element(By.XPATH,"//a[@title='Exercises and Quizzes']").click()
driver.find_element(By.XPATH,"//a[normalize-space()='BOOTSTRAP']").click()


time.sleep(10)