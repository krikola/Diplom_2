import pytest
import allure
import requests
from data.api import Endpoints, ResponseCode
from helpers.helpers import User


@pytest.fixture
def create_new_user():
    def _create_user(payload):
        with allure.step("Отправить POST запрос для создания пользователя"):
            response = requests.post(Endpoints.CREATING_USER, json=payload)
        return response
    return _create_user


@pytest.fixture
def user_with_cleanup():
    payload = User.create_data_correct_user()
    response = requests.post(Endpoints.CREATING_USER, json=payload)

    yield payload, response

    if response.status_code == ResponseCode.OK and response.json().get("success"):
        token = response.json()["accessToken"]
        requests.delete(
            Endpoints.DELETE_USER,
            headers={"Authorization": f"Bearer {token}"}
        )