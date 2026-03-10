#html/body/div[2]/a/img
import time

from selenium import webdriver
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.implicitly_wait(10)
driver.get("https://the-internet.herokuapp.com/hovers")
actions = ActionChains(driver)
pic1=driver.find_element(By.XPATH,"(//img[@alt='User Avatar'])[1]")
actions.move_to_element(pic1).perform()







time.sleep(20)