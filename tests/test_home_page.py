import allure
from utils.urls import Urls
from pages.home_page import HomePage
from helpers import open_and_accept_cookies

class TestHomePage:

    @allure.description('Проверка что, после клика по кнопке "Заказать" в header, '
                        'просходит переход на страницу "Оформления заказа".')
    @allure.title('Проверяем, что мы перешли в раздел Оформления заказа')
    def test_click_top_order_button_show_order_page(self, driver):

        # Открыли страницу и приняли куки
        home_page = open_and_accept_cookies(driver, HomePage)

        # Нажали на верхнюю кнопку Заказать и проверили переход в раздел оформления заказа
        home_page.click_top_order_button()
        assert home_page.current_url() == Urls.ORDER_PAGE

    @allure.description('Проверка что, после клика по кнопке "Заказать" в блоке "Как это работает", '
                        'просходит переход на страницу "Оформления заказа".')
    @allure.title('Проверяем, что мы перешли в раздел Оформления заказа')
    def test_click_bottom_order_button_show_order_page(self, driver):

        # Открыли страницу и приняли куки
        home_page = open_and_accept_cookies(driver, HomePage)

         # Нажали на нижнюю кнопку Заказать и проверили переход в раздел оформления заказа
        home_page.click_bottom_order_button()
        assert home_page.current_url() == Urls.ORDER_PAGE

    @allure.description('Проверка, что клик по лого "Яндекс" '
                        'происходит переход на страницу "ЯндексДзен".')
    @allure.title('Проверяем, чтот мы перешли на главную страницу Дзена')
    def test_click_yandex_logo_go_to_dzen(self, driver):

        # Открыли страницу и приняли куки
        home_page = open_and_accept_cookies(driver, HomePage)
        
        # Нажали на логотип Яндекс
        home_page.click_yandex_logo()

        # Перешли на другую страницу
        home_page.switch_window(1)

        # Ждем пока страница перестанет быть about:blank
        home_page.wait_url_until_not_about_blank()

        # Проверяем, что мы перешли на главную страницу Дзена
        current_url = home_page.current_url()
        assert (Urls.DZEN_HOME_PAGE in current_url)

    @allure.description('Проверка, что клик по лого "Самокат" '
                        'происходит переход на главную страницу "ЯндексСамокат".')
    @allure.title('Проверяем, чтот мы перешли на главную страницу ЯндексСамокат')
    def test_click_scooter_logo_go_to_yandex_scooter_home_page(self, driver):

        # Открыли страницу и приняли куки
        home_page = open_and_accept_cookies(driver, HomePage)

        # Кликаем нижнюю кнопку Заказать
        home_page.click_bottom_order_button()

        # Кликаем по лого Самокат
        home_page.click_scooter_logo()

        # Ждем пока страница перестанет быть about:blank
        home_page.wait_url_until_not_about_blank()

        # Проверяем, что мы перешли на главную страницу ЯндексСамокат
        current_url = home_page.current_url()
        assert (Urls.MAIN_PAGE  in current_url)