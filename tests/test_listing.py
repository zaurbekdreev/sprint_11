import allure
from data.data import ITEM, ITEM_UPDATED
from data.responses import *


class TestListing:

    @allure.title('Проверка создания объявления')
    def test_offer_creation(self, new_user, qa_desk):
        token = new_user['access_token']['access_token']
        headers = {'Authorization': f'Bearer {token}'}
        with allure.step('Создаем объявление'):
            response = qa_desk.post_listing(headers=headers, files=ITEM)
        with allure.step('Проверяем, что объявление создано'):
            assert response == NEW_ADD_CREATED

    @allure.title('Проверка получения списка объявлений')
    def test_get_offers(self, token_and_offer_id, qa_desk):
        token, _ = token_and_offer_id
        headers = {'Authorization': f'Bearer {token}'}
        with allure.step('Запрашиваем список объявлений'):
            response = qa_desk.get_listing(headers=headers)
        with allure.step('Проверяем, что список объявлений получен'):
            assert response == LIST_OF_OFFERS

    @allure.title('Проверка редактирования оффера')
    def test_edit_offer(self, token_and_offer_id, qa_desk):
        token, offer_id = token_and_offer_id
        headers = {'Authorization': f'Bearer {token}'}
        with allure.step('Редактируем объявление'):
            response = qa_desk.edit_listing(headers=headers, id_=offer_id, files=ITEM_UPDATED)
        with allure.step('Проверяем, что объявление отредактировано'):
            assert response == SUCCESSFUL_OFFER_UPDATE

    @allure.title('Проверка редактирования оффера созданный другим пользователем')
    def test_edit_offer_of_another_user(self, token_and_offer_id, qa_desk):
        token, offer_id = token_and_offer_id
        headers = {'Authorization': f'Bearer {token}'}
        with allure.step('Редактируем объявление созданное другим пользователем'):
            response = qa_desk.edit_listing(headers=headers, id_=1, files=ITEM_UPDATED)
        with allure.step('Проверяем, ошибку при попытке редактирования объявления'):
            assert response == OFFER_EDIT_ERROR

    @allure.title('Проверка списка объявлений после редактирования оффера')
    def test_get_edited_offers(self, token_and_offer_id, qa_desk):
        token, offer_id = token_and_offer_id
        headers = {'Authorization': f'Bearer {token}'}
        with allure.step('Редактируем объявление'):
            qa_desk.edit_listing(headers=headers, id_=offer_id, files=ITEM_UPDATED)
        with allure.step('Запрашиваем список объявлений'):
            response = qa_desk.get_listing(headers=headers)
        with allure.step('Проверяем, что отредактированное объявление получено в списке объявлений'):
            assert response == LIST_OF_OFFERS_UPDATED

    @allure.title('Проверка удаления оффера')
    def test_delete_offer(self, token_and_offer_id, qa_desk):
        token, offer_id = token_and_offer_id
        headers = {'Authorization': f'Bearer {token}'}
        with allure.step('Удаляем объявление'):
            response = qa_desk.delete_listing(headers=headers, id_=offer_id)
        with allure.step('Проверяем, что удаление объявления прошло успешно'):
            assert response == SUCCESSFUL_OFFER_DELETION
