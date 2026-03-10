import time
from selenium import webdriver
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://rahulshettyacademy.com/AutomationPractice/")
driver.maximize_window()
driver.implicitly_wait(10)

actions = ActionChains(driver)

# Locate hover element
hover_button = driver.find_element(By.ID, "mousehover")

# Move to element (hover)
actions.move_to_element(hover_button).perform()



#driver.find_element(By.LINK_TEXT,"Top").click()

driver.find_element(By.LINK_TEXT,"Reload").click()
time.sleep(5)
time.sleep(10)