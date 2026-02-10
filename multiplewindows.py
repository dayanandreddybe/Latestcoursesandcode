from selenium import webdriver
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.get("https://testautomationpractice.blogspot.com/")
driver.maximize_window()
driver.implicitly_wait(10)
driver.find_element(By.XPATH,"(//div[@class='widget-content']/button)[5]").click()
windows=driver.window_handles
print(len(windows))
driver.switch_to.window(windows[1])
childwindowtext=driver.find_element(By.XPATH,"//div[@class='titlewrapper']/h1").text
print(childwindowtext)