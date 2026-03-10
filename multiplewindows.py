from selenium import webdriver
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.implicitly_wait(5)
driver.get("https://the-internet.herokuapp.com/windows")
driver.maximize_window()
driver.find_element(By.LINK_TEXT,"Click Here").click()
parent_window=driver.current_window_handle
windows=driver.window_handles
driver.switch_to.window(windows[1])
txt=driver.find_element(By.TAG_NAME,"h3").text
print(txt)
driver.switch_to.window(parent_window)
txt2=driver.find_element(By.XPATH,"//div[@id='content']//h3").text
print(txt2)
assert txt2=="Opening a new window"