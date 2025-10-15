import allure
from api.create_user_api import UserAPI
from common.config_reader import load_config
import time
import random
import string

# Load configuration
config = load_config()


def generate_unique_username(length=6):
    """Generate a unique username using timestamp + random chars"""
    timestamp = int(time.time())
    rand_str = ''.join(random.choices(string.ascii_lowercase, k=length))
    return f"user_{rand_str}_{timestamp}"


def generate_unique_email():
    """Generate a unique email using timestamp"""
    timestamp = int(time.time())
    rand_str = ''.join(random.choices(string.ascii_lowercase, k=5))
    return f"user_{rand_str}_{timestamp}@example.com"


@allure.feature("User Management")
@allure.story("Create User API")
class TestCreateUser:

    def run_case(self, case_key):
        """
        Helper to execute a test case based on YAML config
        Returns: response JSON and case dictionary
        """
        api = UserAPI()
        case = config["user_api"]["create_user"][case_key]

        # Dynamic username/email only for positive scenario
        if case_key == "positive":
            case["payload"]["username"] = generate_unique_username()
            case["payload"]["email"] = generate_unique_email()

        response = api.create_user(case["payload"], case["endpoint"])
        return response, case

    @allure.title("Create user with valid data")
    def test_create_user_valid(self):
        response, case = self.run_case("positive")
        body = response.json()

        assert response.status_code == case["expected"]["code"]
        assert body["msg"] == case["expected"]["msg"]

    @allure.title("Create user - missing username")
    def test_create_user_missing_username(self):
        response, case = self.run_case("missing_username")
        body = response.json()

        assert response.status_code == case["expected"]["code"]
        assert body["error"] == case["expected"]["error"]
        assert body["msg"] == case["expected"]["msg"]

    @allure.title("Create user - invalid email")
    def test_create_user_invalid_email(self):
        response, case = self.run_case("invalid_email")
        body = response.json()

        assert response.status_code == case["expected"]["code"]
        assert body["error"] == case["expected"]["error"]
        assert body["msg"] == case["expected"]["msg"]

    @allure.title("Create user - password too short")
    def test_create_user_password_too_short(self):
        response, case = self.run_case("password_too_short")
        body = response.json()

        assert response.status_code == case["expected"]["code"]
        assert body["error"] == case["expected"]["error"]
        assert body["msg"] == case["expected"]["msg"]
