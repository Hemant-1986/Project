import time

import pytest
from  selenium import webdriver
from selenium.webdriver.common.by import By
@pytest.fixture
def test_browser_setup():
    driver=webdriver.Chrome()
    driver.maximize_window()
    driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    yield driver

def test_login(test_browser_setup):
    driver=test_browser_setup
    driver.implicitly_wait(10)
    driver.find_element(By.NAME,"username").send_keys("Admin")
    driver.find_element(By.NAME,"password").send_keys("admin123")
    time.sleep(10)
