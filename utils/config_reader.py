import os
import json

class ConfigReader:
    _config = None

    @staticmethod
    def _load_config():
        if ConfigReader._config is None:
            config_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'testsetting.json')
            with open(config_path, 'r') as config_file:
                ConfigReader._config = json.load(config_file)
        return ConfigReader._config
    @staticmethod
    def url_base_shopee():
        return ConfigReader._load_config()["url_shopee"]
    @staticmethod
    def user_shopee():
        return ConfigReader._load_config()["credentials"]["username_shopee"]
    @staticmethod
    def password_shopee():
        return ConfigReader._load_config()["credentials"]["password_shopee"]
    @staticmethod
    def get_api_url():
        return ConfigReader._load_config()["api_url"]