from common.config_reader import load_config
import requests

config = load_config()
BASE_URL = config['environments'][config['current_env']]['base_url']

class UserAPI:
    def __init__(self):
        self.base = f"{BASE_URL}/api/v1/users"

    def create_user(self, payload, endpoint=""):
        url = f"{self.base}{endpoint}"
        return requests.post(url, json=payload)

    def get_user(self, endpoint=""):

        url = f"{self.base}/{endpoint}" if endpoint else self.base
        return requests.get(url)

    def update_user_details(self, payload, endpoint=""):
        url = f"{self.base}{endpoint}"
        return requests.put(url, json=payload)

    def delete_user(self, payload, endpoint):
        """Delete a user based on userId"""
        url = f"{self.base}{endpoint}"
        response = requests.delete(url, json=payload)
        return response

    def list_users(self, endpoint, params=None):
        url = f"{self.base}{endpoint}"
        return requests.get(url, params=params)