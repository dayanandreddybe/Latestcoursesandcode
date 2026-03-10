from selenium import webdriver
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.implicitly_wait(10)
driver.get("https://testautomationpractice.blogspot.com/?m=1")
driver.maximize_window()
driver.find_element(By.ID,"PopUp").click()
windows=driver.window_handles
print(len(windows))
for window in windows:
    driver.switch_to.window(windows[2])
    print(driver.title)

