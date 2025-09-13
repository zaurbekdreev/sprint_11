from datetime import datetime

from faker import Faker

fake = Faker()


def get_timestamp():
    return int(datetime.now().timestamp() * 1000000)


def generate_email():
    return f'{fake.first_name()}_{fake.last_name()}_{get_timestamp()}@yandex.ru'


def generate_password():
    return fake.password(length=8)


REGISTERED_USER = {
    'email': 'zdreev@yandex.ru',
    'password': '12345678'
}

ITEM = {
    "name": (None, 'BMW X'),
    "category": (None, "Авто"),
    "condition": (None, "Новый"),
    "city": (None, "Москва"),
    "description": (None, 'Brand new'),
    "price": (None, 1000)
}

ITEM_UPDATED = {
    "name": (None, 'Upd: BMW X'),
    "category": (None, "Хобби"),
    "condition": (None, "Б/У"),
    "city": (None, "Санкт-Петербург"),
    "description": (None, 'Upd: Brand new'),
    "price": (None, 2000)
}
