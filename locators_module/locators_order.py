from selenium.webdriver.common.by import By
class OrderPageLocator:

    # Селектор для поля Имя
    FIRST_NAME_INPUT = [By.XPATH, ".//input[contains(@placeholder,'Имя')]"]

    # Селектор для поля Фамилия
    LAST_NAME_INPUT = [By.XPATH, ".//input[contains(@placeholder,'Фамилия')]"]

    # Селектор для поля Адрес
    ADDRESS_INPUT = [By.XPATH, ".//input[contains(@placeholder,'Адрес')]"]

    # Селектор для поля Метро
    SUBWAY_FIELD = [By.XPATH, ".//input[contains(@placeholder,'метро')]"]  # /parent::div

    @staticmethod
    def SUBWAY_HINT_BUTTON(subway_name: str):
        return [By.XPATH, f".//div[text()='{subway_name}']/parent::button"]

    # Селектор для поля Номер телефона
    TELEPHONE_NUMBER_FIELD = [By.XPATH, ".//input[contains(@placeholder,'Телефон')]"]

    # Селектор для кнопки Далее
    NEXT_BUTTON = [By.XPATH, ".//button[text()='Далее']"]

    # Селектор для кнопки Назад
    BACK_BUTTON = [By.XPATH, ".//button[text()='Назад']"]

    # Селектор для поля Дата
    DATE_FIELD = [By.XPATH, ".//input[contains(@placeholder,'Когда')]"]

    # Селекторы для поля Срок аренды
    RENTAL_PERIOD_FIELD = [By.XPATH, ".//span[@class='Dropdown-arrow']"]
    RENTAL_PERIOD_LIST = [By.XPATH, ".//div[@class='Dropdown-option']"]

    # Селектор для поля Выбор цвета
    COLOR_CHECKBOXES = [By.XPATH, ".//div[contains(text(),'Цвет')]/parent::div//input"]

    # Селектор для поля Коментарий для курьера
    COMMENT_FOR_COURIER_FIELD = [By.XPATH, ".//input[contains(@placeholder,'Комментарий для курьера')]"]

    # Селектор для кнопки Заказать
    ORDER_BUTTON = [By.XPATH, ".//button[text()='Назад']/parent::div/button[text()='Заказать']"]

    # Селектор для кнопки Да, в окне подтверщдения заказа
    ACCEPT_ORDER_BUTTON = [By.XPATH, ".//button[text()='Да']"]

    # Селектор для окна Заказ оформлен
    ORDER_MODAL = [By.CSS_SELECTOR, "div.Order_Modal__YZ-d3"]

    # Селектор для заголовка окна Заказ оформлен
    ORDER_HEADER = [By.CSS_SELECTOR, "div.Order_ModalHeader__3FDaJ"]