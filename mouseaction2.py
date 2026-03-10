import time

from selenium import webdriver
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.implicitly_wait(10)
driver.get("https://the-internet.herokuapp.com/hovers")
driver.maximize_window()
actions = ActionChains(driver)
pic2=driver.find_element(By.XPATH,"(//img[@alt='User Avatar'])[2]")
actions.move_to_element(pic2).perform()
time.sleep(20)

