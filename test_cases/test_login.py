#testcase1:-
# open browser
# enter url
# enter valid credentials:-
# username ----> standard_user
# password ---> secret_sauce
# click on login button
# expected result ----> inventory page should display
# close the browser
import pytest

# from foldername.filename import function/class

from pages.LoginPage import Login
from time import sleep

from utilities.login_read_excel import read_second_row
un,pwd = read_second_row()





def testcase1(sample):
    ob = Login(sample)
    ob.enter_username(un)
    ob.enter_password(pwd)
    ob.click_login()
    sleep(4)
    assert sample.current_url=='https://www.saucedemo.com/inventory.html',sample.save_screenshot("screenshots/testcase_1.png")









#testcase2:-
# open browser
# enter url
# enter invalid credentials:-
# username ----> standard_user
# password ---> wrong_password
# click on login button
# expected result ----> same page should display
# close browser





from utilities.login_read_excel import read_third_row
un2,pwd2 = read_third_row()


def testcase2(sample):
    ob = Login(sample)
    ob.enter_username(un2)
    ob.enter_password(pwd2)
    ob.click_login()
    sleep(20)
    assert sample.current_url=='https://www.saucedemo.com/',sample.save_screenshot("screenshots/testcase_2.png")














#testcase3:-
# open browser
# enter url
# enter invalid credentials:-
# username ----> 3$%^&*(
# password ---> @#$%^&*
# click on login button
# expected result ----> same page should display
# close browser

