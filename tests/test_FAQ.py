import allure
from pages.home_page import HomePage
from locators_module.locators_home import HomePageLocator
from helpers import open_and_accept_cookies

class TestFAQ:

    @allure.description('При нажатии на первый вопрос раскрывается ответ')
    @allure.title('Проверяем текст ответа на вопрос 1')
    def test_first_question(self, driver):

        # Открыли страницу и приняли куки
        home_page = open_and_accept_cookies(driver, HomePage)

        # Cохрани в переменную локатора значение вопроса
        locator_question = HomePageLocator.QUESTION_HOW_TO_PAY 

        # Кликаем на первый вопрос выпадающего списка
        home_page.click_question_button(locator_question)

        # сохрани в переменную локатора значение вопроса
        locator_answer = HomePageLocator.ANSWER_HOW_TO_PAY 

        # сохрани в переменную ответ на вопрос
        answer = home_page.get_answer_text(locator_answer)

        # проверь через assert, что полученное текстовое значение совпадает с ожидаемым
        expected_answer = 'Сутки — 400 рублей. Оплата курьеру — наличными или картой.'
        assert answer == expected_answer

    @allure.description('При нажатии на второй вопрос раскрывается ответ')
    @allure.title('Проверяем текст ответа на вопрос 2')
    def test_second_question(self, driver):

        # Открыли страницу и приняли куки
        home_page = open_and_accept_cookies(driver, HomePage)

        # сохрани в переменную локатора значение вопроса
        locator_question = HomePageLocator.QUESTION_I_WANT_SEVERAL 

        # Кликаем на первый вопрос выпадающего списка
        home_page.click_question_button(locator_question)

        # сохрани в переменную локатора значение вопроса
        locator_answer = HomePageLocator.ANSWER_I_WANT_SEVERAL

        # сохрани в переменную ответ на вопрос
        answer = home_page.get_answer_text(locator_answer)

        # проверь через assert, что полученное текстовое значение совпадает с ожидаемым
        expected_answer = 'Пока что у нас так: один заказ — один самокат. Если хотите покататься с друзьями, можете просто сделать несколько заказов — один за другим.'
        assert answer == expected_answer

    @allure.description('При нажатии на третий вопрос раскрывается ответ')
    @allure.title('Проверяем текст ответа на вопрос 3')
    def test_third_question(self, driver):

        # Открыли страницу и приняли куки
        home_page = open_and_accept_cookies(driver, HomePage)

        # сохрани в переменную локатора значение вопроса
        locator_question = HomePageLocator.QUESTION_RENTAL_TIME 

        # Кликаем на первый вопрос выпадающего списка
        home_page.click_question_button(locator_question)

        # сохрани в переменную локатора значение вопроса
        locator_answer = HomePageLocator.ANSWER_RENTAL_TIME

        # сохрани в переменную ответ на вопрос
        answer = home_page.get_answer_text(locator_answer)

        # проверь через assert, что полученное текстовое значение совпадает с ожидаемым
        expected_answer = 'Допустим, вы оформляете заказ на 8 мая. Мы привозим самокат 8 мая в течение дня. Отсчёт времени аренды начинается с момента, когда вы оплатите заказ курьеру. Если мы привезли самокат 8 мая в 20:30, суточная аренда закончится 9 мая в 20:30.'
        assert answer == expected_answer

    @allure.description('При нажатии на четвертый вопрос раскрывается ответ')
    @allure.title('Проверяем текст ответа на вопрос 4')
    def test_fourth_question(self, driver):

        # Открыли страницу и приняли куки
        home_page = open_and_accept_cookies(driver, HomePage)

        # сохрани в переменную локатора значение вопроса
        locator_question = HomePageLocator.QUESTION_RIGHT_FOR_TODAY 

        # Кликаем на первый вопрос выпадающего списка
        home_page.click_question_button(locator_question)

        # сохрани в переменную локатора значение вопроса
        locator_answer = HomePageLocator.ANSWER_RIGHT_FOR_TODAY

        # сохрани в переменную ответ на вопрос
        answer = home_page.get_answer_text(locator_answer)

        # проверь через assert, что полученное текстовое значение совпадает с ожидаемым
        expected_answer = 'Только начиная с завтрашнего дня. Но скоро станем расторопнее.'
        assert answer == expected_answer

    @allure.description('При нажатии на пятый вопрос раскрывается ответ')
    @allure.title('Проверяем текст ответа на вопрос 5')
    def test_fifth_question(self, driver):

        # Открыли страницу и приняли куки
        home_page = open_and_accept_cookies(driver, HomePage)

        # сохрани в переменную локатора значение вопроса
        locator_question = HomePageLocator.QUESTION_EXTEND_RETURN 

        # Кликаем на первый вопрос выпадающего списка
        home_page.click_question_button(locator_question)

        # сохрани в переменную локатора значение вопроса
        locator_answer = HomePageLocator.ANSWER_EXTEND_RETURN

        # сохрани в переменную ответ на вопрос
        answer = home_page.get_answer_text(locator_answer)

        # проверь через assert, что полученное текстовое значение совпадает с ожидаемым
        expected_answer = 'Пока что нет! Но если что-то срочное — всегда можно позвонить в поддержку по красивому номеру 1010.'
        assert answer == expected_answer

    @allure.description('При нажатии на шестой вопрос раскрывается ответ')
    @allure.title('Проверяем текст ответа на вопрос 6')
    def test_sixth_question(self, driver):

        # Открыли страницу и приняли куки
        home_page = open_and_accept_cookies(driver, HomePage)

        # сохрани в переменную локатора значение вопроса
        locator_question = HomePageLocator.QUESTION_CHARGING 

        # Кликаем на первый вопрос выпадающего списка
        home_page.click_question_button(locator_question)

        # сохрани в переменную локатора значение вопроса
        locator_answer = HomePageLocator.ANSWER_CHARGING

        # сохрани в переменную ответ на вопрос
        answer = home_page.get_answer_text(locator_answer)

        # проверь через assert, что полученное текстовое значение совпадает с ожидаемым
        expected_answer = 'Самокат приезжает к вам с полной зарядкой. Этого хватает на восемь суток — даже если будете кататься без передышек и во сне. Зарядка не понадобится.'
        assert answer == expected_answer

    @allure.description('При нажатии на седьмой вопрос раскрывается ответ')
    @allure.title('Проверяем текст ответа на вопрос 7')
    def test_seventh_question(self, driver):

        # Открыли страницу и приняли куки
        home_page = open_and_accept_cookies(driver, HomePage)

        # сохрани в переменную локатора значение вопроса
        locator_question = HomePageLocator.QUESTION_CANCEL_ORDER 

        # Кликаем на первый вопрос выпадающего списка
        home_page.click_question_button(locator_question)

        # сохрани в переменную локатора значение вопроса
        locator_answer = HomePageLocator.ANSWER_CANCEL_ORDER

        # сохрани в переменную ответ на вопрос
        answer = home_page.get_answer_text(locator_answer)

        # проверь через assert, что полученное текстовое значение совпадает с ожидаемым
        expected_answer = 'Да, пока самокат не привезли. Штрафа не будет, объяснительной записки тоже не попросим. Все же свои.'
        assert answer == expected_answer

    @allure.description('При нажатии на восьмой вопрос раскрывается ответ')
    @allure.title('Проверяем текст ответа на вопрос 8')
    def test_eighth_question(self, driver):
        
        # Открыли страницу и приняли куки
        home_page = open_and_accept_cookies(driver, HomePage)

        # сохрани в переменную локатора значение вопроса
        locator_question = HomePageLocator.QUESTION_MKAD 

        # Кликаем на первый вопрос выпадающего списка
        home_page.click_question_button(locator_question)

        # сохрани в переменную локатора значение вопроса
        locator_answer = HomePageLocator.ANSWER_MKAD

        # сохрани в переменную ответ на вопрос
        answer = home_page.get_answer_text(locator_answer)

        # проверь через assert, что полученное текстовое значение совпадает с ожидаемым
        expected_answer = 'Да, обязательно. Всем самокатов! И Москве, и Московской области.'
        assert answer == expected_answer