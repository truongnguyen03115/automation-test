from selenium import webdriver
import pytest
import os
import utils.config_reader as config_reader
@pytest.fixture(scope="function")
def driver():
    url_shopee = config_reader.ConfigReader.url_base_shopee()
    driver = webdriver.Chrome()
    driver.get(url_shopee)
    driver.maximize_window()
    driver.implicitly_wait(10)
    
    yield driver
    driver.quit()
