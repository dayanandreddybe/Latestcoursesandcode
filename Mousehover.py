import time

from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.implicitly_wait(10)
driver.get("https://rahulshettyacademy.com/AutomationPractice/")
driver.maximize_window()
actions=ActionChains(driver)
#actions.double_click(driver.find_element(By.XPATH,"/html/body/div[4]/div/fieldset//div/button")).perform()
#actions.context_click(driver.find_element(By.XPATH,"/html/body/div[4]/div/fieldset//div/button")).perform()
#actions.drag_and_drop_by_offset()
actions.move_to_element(driver.find_element(By.XPATH,"/html/body/div[4]/div/fieldset/div")).perform()
#topoption=driver.find_element(By.LINK_TEXT,"Top")
#topoption.click()
#time.sleep(20)
reload=driver.find_element(By.LINK_TEXT,"Reload")
reload.click()

time.sleep(20)