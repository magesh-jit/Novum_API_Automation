# testcases/test_list_users.py

import allure
from api.create_user_api import UserAPI
from common.config_reader import load_config

config = load_config()

@allure.feature("List Users API")
class TestListUsers:

    @allure.title("List users - positive scenario")
    def test_list_users_positive(self):
        api = UserAPI()
        case = config["user_api"]["list_users"]["positive"]

        response = api.list_users(case["endpoint"], case["params"])
        body = response.json()

        assert response.status_code == case["expected"]["code"]
        assert body["msg"] == case["expected"]["msg"]
        assert body["data"]["total"] == case["expected"]["total"]

    @allure.title("List users - invalid page number")
    def test_list_users_invalid_page(self):
        api = UserAPI()
        case = config["user_api"]["list_users"]["invalid_page"]

        response = api.list_users(case["endpoint"], case["params"])
        body = response.json()

        assert response.status_code == case["expected"]["code"]
        assert body["msg"] == case["expected"]["msg"]

    @allure.title("List users - page size exceeds limit")
    def test_list_users_size_exceeds_limit(self):
        api = UserAPI()
        case = config["user_api"]["list_users"]["size_exceeds_limit"]

        response = api.list_users(case["endpoint"], case["params"])
        body = response.json()

        assert response.status_code == case["expected"]["code"]
        assert body["msg"] == case["expected"]["msg"]

    @allure.title("List users - keyword too short")
    def test_list_users_keyword_too_short(self):
        api = UserAPI()
        case = config["user_api"]["list_users"]["keyword_too_short"]

        response = api.list_users(case["endpoint"], case["params"])
        body = response.json()

        assert response.status_code == case["expected"]["code"]
        assert body["msg"] == case["expected"]["msg"]
