import allure
from pages.order_page import OrderPage
from utils.data import OrderPageData as order_data 

class TestOrderPage:

    @allure.description('Проверка перехода в раздел "Заказа оформлен" через верхнюю кнопку "Заказать"')
    @allure.title('Проверяем заголовок Заказ оформлен в окне с сообщением об успешном оформлении заказа')
    def test_top_order_button_create_order(self, driver, open_and_accept_cookies):

        # Открыли страницу и приняли куки
        home_page = open_and_accept_cookies

        # Нажали на верхнюю кнопку Заказать
        home_page.click_top_order_button()

        # Создаём экземпляр Page Object для страницы заказа OrderPage
        order_page = OrderPage(home_page.driver)

        data_set = "data_set1"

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


    @allure.description('Проверка перехода в раздел "Заказа оформлен" через нижнюю кнопку "Заказать"')
    @allure.title('Проверяем заголовок Заказ оформлен в окне с сообщением об успешном оформлении заказа')
    def test_bottom_order_button_create_order(self, driver, open_and_accept_cookies):

        # Открыли страницу и приняли куки
        home_page = open_and_accept_cookies

        # Нажали на верхнюю кнопку Заказать
        home_page.click_top_order_button()

        # Создаём экземпляр Page Object для страницы заказа OrderPage
        order_page = OrderPage(home_page.driver)

        data_set = "data_set2"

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