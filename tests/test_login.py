from selenium.webdriver.common.by import By
import pytest
from selenium import webdriver
import time
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.page_login import LoginPage
from utils.config_reader import ConfigReader

def test_login_shopee(driver):
    login_page = LoginPage(driver)
    driver.find_element(By.CLASS_NAME, "shopee-button-outline").click()
    login_page.do_login(ConfigReader.user_shopee(), ConfigReader.password_shopee())