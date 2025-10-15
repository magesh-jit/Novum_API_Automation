import allure
from api.create_user_api import UserAPI
from common.config_reader import load_config

config = load_config()

@allure.feature("User Management")
@allure.story("Update User API")
class TestUpdateUser:

    @allure.title("Update user with valid data")
    def test_update_user_valid(self):
        api = UserAPI()
        case = config["user_api"]["update_user"]["positive"]

        response = api.update_user_details(case["payload"], case["endpoint"])
        body = response.json()

        assert response.status_code == case["expected"]["code"]
        assert body["message"] == case["expected"]["message"]
        assert body["updated"] == case["expected"]["updated"]

    @allure.title("Update user - missing username")
    def test_update_user_missing_username(self):
        api = UserAPI()
        case = config["user_api"]["update_user"]["missing_username"]

        response = api.update_user_details(case["payload"], case["endpoint"])
        body = response.json()

        assert response.status_code == case["expected"]["code"]
        assert body["error"] == case["expected"]["error"]

    @allure.title("Update user - invalid email")
    def test_update_user_invalid_email(self):
        api = UserAPI()
        case = config["user_api"]["update_user"]["invalid_email"]

        response = api.update_user_details(case["payload"], case["endpoint"])
        body = response.json()

        assert response.status_code == case["expected"]["code"]
        assert body["error"] == case["expected"]["error"]

    @allure.title("Update user - password too short")
    def test_update_user_password_too_short(self):
        api = UserAPI()
        case = config["user_api"]["update_user"]["password_too_short"]

        response = api.update_user_details(case["payload"], case["endpoint"])
        body = response.json()

        assert response.status_code == case["expected"]["code"]
        assert body["error"] == case["expected"]["error"]
