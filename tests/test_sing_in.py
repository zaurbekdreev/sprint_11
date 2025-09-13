import allure

from data.data import REGISTERED_USER, generate_email, generate_password
from data.responses import SUCCESSFUL_SIGN_IN, AUTH_ERROR
from conftest import qa_desk


class TestSignIn:

    @allure.title('Проверка успешного входа пользователя')
    def test_sing_in_existing_user(self, qa_desk):
        with allure.step('Логинимся с валидными данными'):
            response = qa_desk.post_sing_in(json=REGISTERED_USER)
        with allure.step('Проверяем, что вход успешный'):
            assert response == SUCCESSFUL_SIGN_IN

    @allure.title('Проверка входа незарегистрированного пользователя')
    def test_sing_in_non_existing_user(self, qa_desk):
        email = generate_email()
        passw = generate_password()
        data = {
            'email': email,
            'password': passw
        }
        with allure.step('Логинимся с невалидными данными'):
            response = qa_desk.post_sing_in(json=data)
        with allure.step('Проверяем, что вход не прошел'):
            assert response == AUTH_ERROR
