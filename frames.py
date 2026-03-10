from selenium import webdriver
from selenium.webdriver.common.by import By
chrome_options =webdriver.ChromeOptions()
chrome_options.add_argument("--headless")
chrome_options.add_argument("--ignore-certificate-errors")
chrome_options.add_argument("--no-sandbox")
driver=webdriver.Chrome(options=chrome_options)
driver.get("https://the-internet.herokuapp.com/iframe")
driver.switch_to.frame("mce_0_ifr")
txt=driver.find_element(By.XPATH,"//body[@id='tinymce']//p").text
print(txt)
driver.switch_to.default_content()
txt2=driver.find_element(By.XPATH,"//div[@class='example']//h3").text
print(txt2)