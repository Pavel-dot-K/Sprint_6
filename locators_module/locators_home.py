from selenium.webdriver.common.by import By
class HomePageLocator:


    # Локаторы для выпадающего списка "Сколько это стоит? И как оплатить?"
    QUESTION_HOW_TO_PAY = (By.ID, "accordion__heading-0") 
    ANSWER_HOW_TO_PAY = (By.CSS_SELECTOR, "div#accordion__panel-0[data-accordion-component='AccordionItemPanel'] > p")


    # Локаторы для выпадающего списка "Хочу сразу несколько самокатов! Так можно?"
    QUESTION_I_WANT_SEVERAL = (By.ID, "accordion__heading-1") 
    ANSWER_I_WANT_SEVERAL = (By.CSS_SELECTOR, "div#accordion__panel-1[data-accordion-component='AccordionItemPanel'] > p")


    # Локаторы для выпадающего списка "Как рассчитывается время аренды?"
    QUESTION_RENTAL_TIME = (By.ID, "accordion__heading-2") 
    ANSWER_RENTAL_TIME = (By.CSS_SELECTOR, "div#accordion__panel-2[data-accordion-component='AccordionItemPanel'] > p")


    # Локаторы для выпадающего списка "Можно ли заказать самокат прямо на сегодня?"
    QUESTION_RIGHT_FOR_TODAY = (By.ID, "accordion__heading-3") 
    ANSWER_RIGHT_FOR_TODAY = (By.CSS_SELECTOR, "div#accordion__panel-3[data-accordion-component='AccordionItemPanel'] > p")


    # Локаторы для выпадающего списка "Можно ли продлить заказ или вернуть самокат раньше?"
    QUESTION_EXTEND_RETURN = (By.ID, "accordion__heading-4") 
    ANSWER_EXTEND_RETURN = (By.CSS_SELECTOR, "div#accordion__panel-4[data-accordion-component='AccordionItemPanel'] > p")


    # Локаторы для выпадающего списка "Вы привозите зарядку вместе с самокатом?"
    QUESTION_CHARGING = (By.ID, "accordion__heading-5")
    ANSWER_CHARGING = (By.CSS_SELECTOR, "div#accordion__panel-5[data-accordion-component='AccordionItemPanel'] > p")


    # Локаторы для выпадающего списка "Можно ли отменить заказ?"
    QUESTION_CANCEL_ORDER = (By.ID, "accordion__heading-6")
    ANSWER_CANCEL_ORDER = (By.CSS_SELECTOR, "div#accordion__panel-6[data-accordion-component='AccordionItemPanel'] > p")


    # Локаторы для выпадающего списка "Я жиЗу за МКАДом, привезёте?"
    QUESTION_MKAD = (By.ID, "accordion__heading-7")
    ANSWER_MKAD = (By.CSS_SELECTOR, "div#accordion__panel-7[data-accordion-component='AccordionItemPanel'] > p")


    # Локатор для принятия "Куки"
    COOKIE_ACCEPT_BUTTON = [By.XPATH, ".//button[text()='да все привыкли']"]

    # Локатор для верхней кнопки Заказать
    TOP_ORDER_BUTTON = [By.XPATH, ".//div[starts-with(@class, 'Header')]/button[text()='Заказать']"]

    # Локатор для нижней кнопки Заказать
    BOTTOM_ORDER_BUTTON = [By.XPATH, ".//div[starts-with(@class, 'Home')]/button[text()='Заказать']"]
    
    # Логотип для лого Яндекс
    YANDEX_LOGO = (By.XPATH, "//a[@class='Header_LogoYandex__3TSOI']")

    # Селектор для лого Самокат
    SCOOTER_LOGO = (By.CSS_SELECTOR, "a.Header_LogoScooter__3lsAR")