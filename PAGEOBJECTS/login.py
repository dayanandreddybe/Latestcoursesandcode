from selenium.webdriver.common.by import By

from utils.browserutils import Browserutils


class LoginPage(Browserutils):
    def __init__(self,driver):
        super().__init__(driver)

        self.driver = driver
        self.username_input=(By.ID,"username")
        self.password=(By.ID, "password")
        self.signIn=(By.NAME, "signin")


    def login(self,username,password):
        self.driver.find_element(*self.username_input).send_keys(username)
        self.driver.find_element(*self.password).send_keys(password)
        self.driver.find_element(*self.signIn).click()


