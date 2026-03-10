from selenium.webdriver.support.ui import WebDriverWait

class Broswerutils:

    def __init__(self, driver):
        self.driver = driver

    def getTitle(self):
        WebDriverWait(self.driver, 10).until(lambda d: d.title != "")
        return self.driver.title