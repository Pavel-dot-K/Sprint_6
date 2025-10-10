import allure
import pytest
from locators_module.locators_home import HomePageLocator
from utils.data import AnswerData

class TestFAQ:

    # 8 кейсов с вопросами/ответами и ключами в AnswerData
    test_cases = [
        (
            HomePageLocator.QUESTION_HOW_TO_PAY,
            HomePageLocator.ANSWER_HOW_TO_PAY,
            "answer_1",
            "Вопрос 1"
        ),
        (
            HomePageLocator.QUESTION_I_WANT_SEVERAL,
            HomePageLocator.ANSWER_I_WANT_SEVERAL,
            "answer_2",
            "Вопрос 2"
        ),
        (
            HomePageLocator.QUESTION_RENTAL_TIME,
            HomePageLocator.ANSWER_RENTAL_TIME,
            "answer_3",
            "Вопрос 3"
        ),
        (
            HomePageLocator.QUESTION_RIGHT_FOR_TODAY,
            HomePageLocator.ANSWER_RIGHT_FOR_TODAY,
            "answer_4",
            "Вопрос 4"
        ),
        (
            HomePageLocator.QUESTION_EXTEND_RETURN,
            HomePageLocator.ANSWER_EXTEND_RETURN,
            "answer_5",
            "Вопрос 5"
        ),
        (
            HomePageLocator.QUESTION_CHARGING,
            HomePageLocator.ANSWER_CHARGING,
            "answer_6",
            "Вопрос 6"
        ),
        (
            HomePageLocator.QUESTION_CANCEL_ORDER,
            HomePageLocator.ANSWER_CANCEL_ORDER,
            "answer_7",
            "Вопрос 7"
        ),
        (
            HomePageLocator.QUESTION_MKAD,
            HomePageLocator.ANSWER_MKAD,
            "answer_8",
            "Вопрос 8"
        ),
    ]

    @pytest.mark.parametrize(
        "locator_question, locator_answer, answer_key, test_label",
        test_cases,
        ids=[f"FAQ: {case[3]}" for case in test_cases]
    )
    @allure.title('При нажатии на вопрос раскрывается ответ')
    @allure.description('Проверяем текст ответа по всем вопросам')
    def test_question_answer(self, open_and_accept_cookies, locator_question, locator_answer, answer_key, test_label):
        # Открыли страницу и приняли куки
        home_page = open_and_accept_cookies

        # Кликаем на заданный вопрос
        home_page.click_question_button(locator_question)

        # Получаем текст ответа
        answer_text = home_page.get_answer_text(locator_answer)

        # Динамически задаём заголовок и описание для текущего кейса
        allure.dynamic.title(f"FAQ - {test_label}")

        # Сверяем с ожидаемым
        expected = AnswerData.answer[answer_key]
        assert answer_text == expected