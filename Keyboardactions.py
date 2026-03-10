import time

from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.implicitly_wait(10)
driver.get("https://text-compare.com/")
driver.maximize_window()
driver.find_element(By.XPATH,"//textarea[@id='inputText2']").send_keys("welcome to selenium")
actionchains=ActionChains(driver)

#iNPUT1 ctrl+A select the text

# actionchains.key_down(keys.CONTROL)
# actionchains.send_keys("a")
# actionchains.key_up(keys.CONTROL)
# actionchains.perform()
#CONTROL 'A' select text
actionchains.key_down(Keys.CONTROL).send_keys("a").key_up(Keys.CONTROL).perform()

#Control 'c' copy

# actionchains.key_down(keys.CONTROL)
# actionchains.send_keys("c")
# actionchains.key_up(keys.CONTROL)
# actionchains.perform()

actionchains.key_down(Keys.CONTROL).send_keys("c").key_up(Keys.CONTROL).perform()

#press tab key to navigate to input2 box

actionchains.send_keys(Keys.TAB).perform()

#input2   ---->control+v paste the text

actionchains.key_down(Keys.CONTROL)
actionchains.send_keys("v")
actionchains.key_up(Keys.CONTROL)
actionchains.perform()

actionchains.key_down(Keys.CONTROL).send_keys("v").key_up(Keys.CONTROL).perform()




time.sleep(20)


