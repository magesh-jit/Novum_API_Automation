import pytest
import allure
from api.create_user_api import UserAPI
from common.config_reader import load_config

config = load_config()

@allure.feature("Delete User API")
class TestDeleteUser:

    @allure.title("Delete user - positive scenario")
    def test_delete_user_positive(self):
        api = UserAPI()
        case = config["user_api"]["delete_user"]["positive"]

        response = api.delete_user(case["payload"], case["endpoint"])
        body = response.json()

        assert response.status_code == case["expected"]["code"]
        assert body["message"] == case["expected"]["message"]
        assert body["deleted"] == case["expected"]["deleted"]

    @allure.title("Delete user - missing ID")
    def test_delete_user_missing_id(self):
        api = UserAPI()
        case = config["user_api"]["delete_user"]["missing_id"]

        response = api.delete_user(case["payload"], case["endpoint"])
        body = response.json()

        assert response.status_code == case["expected"]["code"]
        assert body["error"] == case["expected"]["error"]

    @allure.title("Delete user - invalid ID")
    def test_delete_user_invalid_id(self):
        api = UserAPI()
        case = config["user_api"]["delete_user"]["invalid_id"]

        response = api.delete_user(case["payload"], case["endpoint"])
        body = response.json()

        assert response.status_code == case["expected"]["code"]
        assert body["error"] == case["expected"]["error"]

    @allure.title("Delete user - user not found")
    def test_delete_user_not_found(self):
        api = UserAPI()
        case = config["user_api"]["delete_user"]["user_not_found"]

        response = api.delete_user(case["payload"], case["endpoint"])
        body = response.json()

        assert response.status_code == case["expected"]["code"]
        assert body["error"] == case["expected"]["error"]
