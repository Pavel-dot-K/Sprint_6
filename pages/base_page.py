import allure
from utils.urls import Urls
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException

class BasePage:


    @allure.step('Инициализация HomePage: создание экземпляра с WebDriver')
    def __init__(self, driver):
        self.driver = driver


    @allure.step('Ждем пока страница перестанет быть about:blank')
    def wait_url_until_not_about_blank(self, time=10):
        return WebDriverWait(self.driver, time).until_not(EC.url_to_be('about:blank'))


    @allure.step('Ожидаем присутствие элемента в DOM и возвращаем Element')
    def find_element(self, locator, time=10):
        return WebDriverWait(self.driver, time).until(EC.presence_of_element_located(locator), message=f"Can't find element by locator {locator}")


    @allure.step('Ожидаем присутствие элемента в DOM и возвращаем Element-ов, если элементы найдены')
    def find_elements(self, locator, time=10):
        return WebDriverWait(self.driver, time).until(EC.presence_of_all_elements_located(locator), message=f"Can't find elements by locator {locator}")


    @allure.step('Скролим страницу вниз')
    def scroll_to_bottom(self, delay: float = 0.2, max_scrolls: int = 25):
        # Прокручиваем страницу вниз до конца
        last_height = self.driver.execute_script("return document.body.scrollHeight")
        for _ in range(max_scrolls):
            self.driver.execute_script("window.scrollTo(0, document.body.scrollHeight);")
            try:
                WebDriverWait(self.driver, delay).until(
                    lambda d: d.execute_script("return document.body.scrollHeight") > last_height
                )
                new_height = self.driver.execute_script("return document.body.scrollHeight")
                if new_height == last_height:
                    break
                last_height = new_height
            except TimeoutException:
                break
        return True


    @allure.step('Перейти по адресу')
    def go_to_site(self, url=None):
        if url is None:
            url = Urls.MAIN_PAGE
        self.driver.get(url)


    @allure.step('Получить текущий URL')
    def current_url(self):
        return self.driver.current_url