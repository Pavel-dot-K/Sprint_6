import pytest
from selenium import webdriver
from utils.urls import Urls
from pages.home_page import HomePage


@pytest.fixture()
def driver():
    driver = webdriver.Firefox()
    yield driver
    driver.quit()


@pytest.fixture
def open_and_accept_cookies(driver):
    driver.get(Urls.MAIN_PAGE)
    page = HomePage(driver)
    page.click_cookie_accept()
    return page