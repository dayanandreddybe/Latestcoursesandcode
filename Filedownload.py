import time
from selenium import webdriver
from selenium.webdriver.common.by import By

def Chrome_setup():
    driver = webdriver.Chrome()
    return driver


driver=Chrome_setup()
driver.get("https://file-examples.com/index.php/sample-documents-download/sample-doc-download/")





time.sleep(20)

