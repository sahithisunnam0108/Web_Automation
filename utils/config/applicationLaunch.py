import os
from dotenv import load_dotenv

load_dotenv()


class AppConfig:

    ENV = os.getenv("ENV")

    CONFIG = {

        "dev": {
            "BASE_URL": "https://dev.example.com",
            "ADMIN_URL": "https://dev-admin.example.com",
            "API_URL": "https://dev-api.example.com"
        },

        "stage": {
            "BASE_URL": "https://www.flipkart.com/account/login",
            "ADMIN_URL": "https://stage-admin.example.com",
            "API_URL": "https://stage-api.example.com"
        },

        "prod": {
            "BASE_URL": "https://prod.example.com",
            "ADMIN_URL": "https://prod-admin.example.com",
            "API_URL": "https://prod-api.example.com"
        }
    }

    # Validate ENV
    if not ENV:
        raise Exception("ENV is not defined in the .env file")

    if ENV not in CONFIG:
        raise Exception(f"Invalid ENV '{ENV}'. Valid values are: {list(CONFIG.keys())}")

    @classmethod
    def get_url(cls, url_type):

        return cls.CONFIG[cls.ENV][url_type]

    @classmethod
    def get_base_url(cls):
        return cls.get_url("BASE_URL")

    @classmethod
    def get_admin_url(cls):
        return cls.get_url("ADMIN_URL")

    @classmethod
    def get_api_url(cls):
        return cls.get_url("API_URL")