from utils.comparable_object import ComparableObject

ALREADY_REGISTERED_ERROR = (400, {'statusCode': 400, 'message': 'Почта уже используется'})
SUCCESSFUL_REGISTRATION = (201, ComparableObject())
SUCCESSFUL_SIGN_IN = (201, ComparableObject())
AUTH_ERROR = (404, {'statusCode': 404, 'message': 'Логин или пароль неверны'})
NEW_ADD_CREATED = (201, {'id': ComparableObject(), 'name': 'BMW X', 'category': 'Авто', 'condition': 'Новый', 'city': 'Москва', 'description': 'Brand new', 'price': 1000, 'owner': ComparableObject(), 'updatedAt': ComparableObject(), 'createdAt': ComparableObject(), 'img1': None, 'img2': None, 'img3': None, 'isFavorite': None})
LIST_OF_OFFERS = (200, {'offers': [{'id': ComparableObject(), 'name': 'BMW X', 'category': 'Авто', 'condition': 'Новый', 'city': 'Москва', 'description': 'Brand new', 'price': 1000, 'owner': ComparableObject(), 'updatedAt': ComparableObject(), 'createdAt': ComparableObject(), 'img1': None, 'img2': None, 'img3': None, 'isFavorite': None}], 'totalPages': 1})
OFFER_EDIT_ERROR = (401, {'message': 'Оффер не найден или у вас нет прав на его редактирование', 'error': 'Unauthorized', 'statusCode': 401})
SUCCESSFUL_OFFER_UPDATE = (200, {'id': ComparableObject(), 'price': 2000, 'name': 'Upd: BMW X', 'category': 'Хобби', 'condition': 'Б/У', 'city': 'Санкт-Петербург', 'description': 'Upd: Brand new', 'img1': None, 'img2': None, 'img3': None, 'isFavorite': None, 'owner': ComparableObject(), 'createdAt': ComparableObject(), 'updatedAt': ComparableObject()})
LIST_OF_OFFERS_UPDATED = (200, {'offers': [{'id': ComparableObject(), 'name': 'Upd: BMW X', 'category': 'Хобби', 'condition': 'Б/У', 'city': 'Санкт-Петербург', 'description': 'Upd: Brand new', 'price': 2000, 'owner': ComparableObject(), 'updatedAt': ComparableObject(), 'createdAt': ComparableObject(), 'img1': None, 'img2': None, 'img3': None, 'isFavorite': None}], 'totalPages': 1})
SUCCESSFUL_OFFER_DELETION = (200, {'message': 'Объявление удалено успешно'})