import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class Config:
    ENV = os.getenv("ENV")
    PHONE_NUMBER = os.getenv("PHONE_NUMBER")
    ADMIN_PHONE_NUMBER = os.getenv("ADMIN_PHONE_NUMBER")
    TEST_SUITE = os.getenv("TEST_SUITE")
    TOPIC = os.getenv("TOPIC")
    RECREATE_DATA = os.getenv("RECREATE_DATA")
    LP_ID = os.getenv("LP_ID")
    RELEASE = os.getenv("RELEASE")
    TEST_RUN_ID = os.getenv("TEST_RUN_ID")

    from utils.config import Config

print(Config.ENV)
print(Config.PHONE_NUMBER)