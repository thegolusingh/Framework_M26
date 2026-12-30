class Login:
    un = "id","user-name"
    pwd = "id","password"
    login = "id","login-button"

    def __init__(self,driver):
        self.driver = driver

    def enter_username(self,un):
        self.driver.find_element(*Login.un).send_keys(un)


    def enter_password(self,pwd):
        self.driver.find_element(*Login.pwd).send_keys(pwd)



    def click_login(self):
        self.driver.find_element(*Login.login).click()

