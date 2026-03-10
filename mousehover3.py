import time

from selenium import webdriver
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.implicitly_wait(10)
driver.get("https://testautomationpractice.blogspot.com/")
driver.maximize_window()
actions = ActionChains(driver)
mov1=driver.find_element(By.CSS_SELECTOR,".dropbtn")
actions.move_to_element(mov1).perform()
txt=driver.find_element(By.LINK_TEXT,"Mobiles").text
print(txt)
driver.find_element(By.LINK_TEXT,"Laptops").click()
#actions.context_click(mov1).perform()
actions.double_click(mov1).perform()

dra=driver.find_element(By.XPATH,"//div[@id='draggable']/p")
dro=driver.find_element(By.ID,"droppable")
actions.drag_and_drop(dra,dro).perform()

time.sleep(20)