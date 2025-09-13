import allure

from data.data import generate_email, generate_password, REGISTERED_USER
from data.responses import ALREADY_REGISTERED_ERROR, SUCCESSFUL_REGISTRATION


class TestSignUp:

    @allure.title('Проверка регистрации пользователя')
    def test_sing_up_user_with_new_email(self, qa_desk):
        email = generate_email()
        passw = generate_password()
        data = {
            'email': email,
            'password': passw,
            'submitPassword': passw
        }
        with allure.step('Создаем пользователя с ранее незарегистрированным email'):
            response = qa_desk.post_sign_up(json=data)
        with allure.step('Проверяем, что пользователь создан'):
            assert response == SUCCESSFUL_REGISTRATION

    @allure.title('Проверка регистрации пользователя с ранее зарегистрированным email')
    def test_sing_up_user_with_existing_email(self, qa_desk):
        data = {
            'email': REGISTERED_USER['email'],
            'password': REGISTERED_USER['password'],
            'submitPassword': REGISTERED_USER['password']
        }
        with allure.step('Создаем пользователя с ранее зарегистрированным email'):
            response = qa_desk.post_sign_up(json=data)
        with allure.step('Проверяем, что пользователь не создан'):
            assert response == ALREADY_REGISTERED_ERROR
