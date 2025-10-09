import allure
from pages.base_page import BasePage
from locators_module.locators_home import HomePageLocator
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from locators_module.locators_home import HomePageLocator as Locators


class HomePage(BasePage):

    def __init__(self, driver):
        self.driver = driver

    @allure.step('Принять куки')
    def click_cookie_accept(self):
        return self.find_element(Locators.COOKIE_ACCEPT_BUTTON).click()

    @allure.step('Раскрыть вопрос')
    def click_question_button(self, locator):
        self.scroll_to_bottom()
        self.find_element(locator).click()

    @allure.step('Проверяем текст ответа')
    def get_answer_text(self, locator):
        self.scroll_to_bottom()
        element = self.find_element(locator)
        return element.text
    
    @allure.step('Нажать на кнопку заказа вверху страницы')
    def click_top_order_button(self):
        return self.find_element(Locators.TOP_ORDER_BUTTON).click()

    @allure.step('Нажать на кнопку заказа внизу страницы')
    def click_bottom_order_button(self):
        return self.find_element(Locators.BOTTOM_ORDER_BUTTON).click()
    
    @allure.step('Переход на страницу Дзена')
    def click_yandex_logo(self):
        return self.find_element(Locators.YANDEX_LOGO).click()
    
    @allure.step('Переход на домашнюю страницу кликом по Самокату')
    def click_bottom_order_bottom(self):
        return self.find_element(Locators.TOP_ORDER_BUTTON).click()
    def click_scooter_logo(self):
            return self.find_element(Locators.SCOOTER_LOGO).click()
    
    @allure.step('Переключиться на вкладку браузера')
    def switch_window(self, window_number: int = 1):
        return self.driver.switch_to.window(self.driver.window_handles[window_number])

    def wait_url_until_not_about_blank(self, time=10):
        return WebDriverWait(self.driver, time).until_not(EC.url_to_be('about:blank'))