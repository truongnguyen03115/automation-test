import pytest
import requests
from utils.api_helper import APIHelper as ApiHelper
from utils.config_reader import ConfigReader


@pytest.mark.api
class TestAPI:
    def test_get_endpoint(self):
        api = ApiHelper(ConfigReader.get_api_url())

        resp = api.get("/users")

        assert resp.status_code == 200

        data = resp.json()
        assert isinstance(data, list)

        found = False
        for user in data:
            if user["email"] == "Sincere@april.biz":
                found = True
                break

        assert found, "Expected user not found"
