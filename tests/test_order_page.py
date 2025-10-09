import pytest
import allure
from utils.urls import Urls
from pages.home_page import HomePage
from pages.order_page import OrderPage
from utils.data import OrderPageData as order_data

class TestOrderPage:

    @allure.description('Проверка что при успешном оформлении заказа, отображается окно "Заказа оформлен" ')
    @allure.title('Проверяем проверяме заголовок Заказ оформлен в окне с сообщением об успешном оформлении заказа')
    @pytest.mark.parametrize('data_set', ['data_set1', 'data_set2'])
    def test_order_page_create_order(self, driver, data_set):

        # Создаёv экземпляр Page Object для страницы заказа OrderPage
        order_page = OrderPage(driver)

        # Переходим на страницу Оформления Заказа
        order_page.go_to_site(Urls.ORDER_PAGE)

        # Создаем экземпляр HomePege
        home_page = HomePage(driver)

        # Принимаем куку
        home_page.click_cookie_accept()

        # Вводим данные заказа
        order_page.fill_user_data(order_data.data_sets[data_set])

        # Кликаем по кнопке Далее
        order_page.go_next()

        # Вводим данные заказа
        order_page.fill_rent_data(order_data.data_sets[data_set])

        # Кликаем по кнопке Заказать
        order_page.click_order()

        # Кликаем по кнопке Подтвердить заказ
        order_page.click_accept_order()

        # Проверяем заголовок на наличие текста "Заказ оформлен"
        header_text = order_page.wait_for_order_completed()
        assert "Заказ оформлен" in header_text