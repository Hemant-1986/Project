import time

import pytest


from selenium.webdriver import Chrome, Keys
from selenium.webdriver.chrome.options import Options

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait

@pytest.fixture(scope="module")
def setup():
    opt = Options()
    opt.add_experimental_option("detach",True)
    driver= Chrome(options=opt)
    driver.maximize_window()
    driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    yield driver
    driver.quit()

def login_with_validata(driver):
    driver.find_element(By.NAME,"username").send_keys("Admin")
    driver.find_element(By.NAME,"password").send_keys("admin123")
    driver.find_element(By.XPATH,"//button[.=' Login ']").click()

def login_with_invalidate(driver):
    driver.find_element(By.NAME, "username").send_keys("Admin")
    driver.find_element(By.NAME, "password").send_keys("Admin123456")
    driver.find_element(By.XPATH, "//button[.=' Login ']").click()

def logout(driver):
    driver.find_element(By.XPATH,"//img[@class='oxd-userdropdown-img']").click()
    wait=WebDriverWait(driver,10)
    button=driver.find_element(By.XPATH,"//a[text()='Logout']")
    wait.until(expected_conditions.element_to_be_clickable(button)).click()

def test_login_And_Logout(setup):
    driver=setup
    driver.implicitly_wait(10)
    login_with_validata(driver)
    logout(driver)
def search_option(driver):
    box=driver.find_element(By.XPATH,"//input[@placeholder='Search']")
    box.send_keys("Admin")
    box.send_keys(Keys.ENTER)
@pytest.mark.smoke
def test_login_And_Logout(setup):
    driver=setup
    driver.implicitly_wait(10)
    login_with_validata(driver)
@pytest.mark.regression
def test_search_in_dashboard (setup):
    driver=setup
    search_option(driver)
    time.sleep(5)
    logout(driver)








