import allure
import pytest
from api.create_user_api import UserAPI
from common.config_reader import load_config

config = load_config()

@allure.feature("User Management")
@allure.story("Get User API")
class TestGetUser:

    @allure.title("Get user - positive scenario")
    def test_get_user_positive(self):
        api = UserAPI()
        case = config["user_api"]["get_user"]["positive"]
        response = api.get_user(case["endpoint"])
        body = response.json()
        assert response.status_code == case["expected"]["code"]
        assert body["msg"] == case["expected"]["msg"]

    @allure.title("Get user - non-existent user")
    def test_get_user_non_existent(self):
        api = UserAPI()
        case = config["user_api"]["get_user"]["non_existent"]
        response = api.get_user(case["endpoint"])
        body = response.json()
        assert response.status_code == case["expected"]["code"]
        assert body["msg"] == case["expected"]["msg"]

    @allure.title("Get user - invalid user ID")
    def test_get_user_invalid_id(self):
        api = UserAPI()
        case = config["user_api"]["get_user"]["invalid_id"]
        response = api.get_user(case["endpoint"])
        body = response.json()
        assert response.status_code == case["expected"]["code"]
        assert body["msg"] == case["expected"]["msg"]

    @allure.title("Get user - missing user ID")
    def test_get_user_missing_id(self):
        api = UserAPI()
        case = config["user_api"]["get_user"]["missing_id"]
        response = api.get_user(case["endpoint"])
        body = response.json()
        assert response.status_code == case["expected"]["code"]
        assert body["msg"] == case["expected"]["msg"]
