from telepot.namedtuple import KeyboardButton, ReplyKeyboardMarkup


def clown():
    markup = ReplyKeyboardMarkup(keyboard=[
        ['Еще!'],
    ],
        resize_keyboard=False)
    return markup

def base():
    markup = ReplyKeyboardMarkup(keyboard=[
        ['Авторизация'],
        ['Оплата общежития'],
        ['Графики работ', 'Комендант'],
        ['Студсовет', 'Сообщить о проблеме'],
    ],
        resize_keyboard=True)
    return markup


def pay():
    markup = ReplyKeyboardMarkup(keyboard=[
        ['Отправить чек'],
        ['Посмотреть свой долг'],
#        ['Номер договора'],
        ['Назад'],
    ],
        resize_keyboard=True)
    return markup


def base_reg():
    markup = ReplyKeyboardMarkup(keyboard=[
        ['Обновить данные'],
        ['Оплата общежития'],
        ['Графики работ', 'Комендант'],
        ['Студсовет', 'Сообщить о проблеме'],
    ],
        resize_keyboard=True)
    return markup

def work():
    markup = ReplyKeyboardMarkup(keyboard=[
        ['Смена белья', 'Прачка', 'Душ'],
        ['Гости', 'Зал'],
        ['Назад'],
    ],
        resize_keyboard=True)
    return markup
