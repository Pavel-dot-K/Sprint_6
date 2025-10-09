from utils.urls import Urls

def open_and_accept_cookies(driver, home_page_cls):
    driver.get(Urls.MAIN_PAGE)
    page = home_page_cls(driver)
    page.click_cookie_accept()
    return page