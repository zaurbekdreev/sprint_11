import allure
import pytest
from api.service import qa_desk_api, Service
from data.data import generate_email, generate_password, ITEM


@pytest.fixture()
def qa_desk() -> Service:
    return qa_desk_api


@pytest.fixture
def new_user(qa_desk):
    with allure.step('Создаем ноговго пользователя'):
        email = generate_email()
        passw = generate_password()
        data = {
            'email': email,
            'password': passw,
            'submitPassword': passw
        }
        *_, body = qa_desk.post_sign_up(json=data)
        return body


@pytest.fixture
def token_and_offer_id(new_user, qa_desk):
    with allure.step('Создаем объявление новым пользователем'):
        token = new_user['access_token']['access_token']
        headers = {'Authorization': f'Bearer {token}'}
        qa_desk.post_listing(headers=headers, files=ITEM)
        _, body = qa_desk.get_listing(headers=headers)
        offer, *_ = body['offers']
        return token, offer['id']
