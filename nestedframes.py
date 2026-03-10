from selenium import webdriver
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.get("https://the-internet.herokuapp.com/nested_frames")
driver.switch_to.frame("frame-top")
driver.switch_to.frame("frame-left")
txt=driver.find_element(By.TAG_NAME,"body").text
print(txt)
driver.switch_to.default_content()
driver.switch_to.frame("frame-top")
driver.switch_to.frame("frame-middle")
txt2=driver.find_element(By.TAG_NAME,"body").text
print(txt2)
driver.switch_to.default_content()
driver.switch_to.frame("frame-top")
driver.switch_to.frame("frame-right")
txt3=driver.find_element(By.TAG_NAME,"body").text
print(txt3)
driver.switch_to.default_content()
#driver.switch_to.frame("frame-top")
driver.switch_to.frame("frame-bottom")
txt4=driver.find_element(By.TAG_NAME,"body").text
print(txt4)


