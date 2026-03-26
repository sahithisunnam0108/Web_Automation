# import time
# from selenium.webdriver.common.by import By

# class LoginPage:
#     # Locators
#     USERNAME_INPUT = (By.XPATH, "//input[@type='text' and contains(@class, 'c3Bd2c')]")
#     REQUEST_OTP_BUTTON = (By.XPATH, "//button[text()='Request OTP']")
#     OTP_INPUTS = (By.XPATH, "//input[@type='text' and @maxlength='1']")  # 6 separate inputs
#     OTP_ERROR_MSG = (By.XPATH, "//div[contains(text(), 'invalid') or contains(text(), 'Invalid')]")
#     VERIFY_BUTTON = (By.XPATH, "//button[text()='Verify']")

#     def __init__(self, driver):
#         self.driver = driver

#     # Actions
#     def enter_username(self, phone):
#         elem = self.driver.find_element(*self.USERNAME_INPUT)
#         elem.clear()
#         for ch in phone:
#             elem.send_keys(ch)
#             time.sleep(0.1)

#     def click_request_otp(self):
#         self.driver.find_element(*self.REQUEST_OTP_BUTTON).click()

#     def enter_otp(self, otp):
#         inputs = self.driver.find_elements(*self.OTP_INPUTS)
#         for i, digit in enumerate(otp):
#             inputs[i].send_keys(digit)
#             time.sleep(0.1)

#     def click_verify(self):
#         self.driver.find_element(*self.VERIFY_BUTTON).click()

#     def is_invalid_otp_displayed(self):
#         try:
#             return self.driver.find_element(*self.OTP_ERROR_MSG).is_displayed()
#         except:
#             return False

import time
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class LoginPage:

    # Locators
    USERNAME_INPUT = (By.XPATH, "//input[@type='text' and contains(@class, 'c3Bd2c')]")
    REQUEST_OTP_BUTTON = (By.XPATH, "//button[text()='Request OTP']")
    OTP_INPUTS = (By.XPATH, "//input[@maxlength='1' and contains(@class,'uMHqnd')]")  # OTP fields
    VERIFY_BUTTON = (By.XPATH, "//button[text()='Verify']")
    OTP_ERROR_MSG = (By.XPATH, "//div[contains(text(),'invalid') or contains(text(),'Invalid')]")
    PHONE_ERROR_MSG = (By.XPATH, "//div[contains(text(),'Enter valid')]")  # adjust as per site
    TERMS_LINK = (By.XPATH, "//a[text()='Terms of Use']")
    PRIVACY_LINK = (By.XPATH, "//a[text()='Privacy Policy']")

    def __init__(self, driver):
        self.driver = driver

    # Actions
    def enter_username(self, phone):
        elem = self.driver.find_element(*self.USERNAME_INPUT)
        elem.clear()
        print(f"Typing phone number: {phone}")
        for ch in phone:
            elem.send_keys(ch)
            time.sleep(0.1)  # slow typing to see on UI

    def click_request_otp(self):
        print("Clicking Request OTP button")
        self.driver.find_element(*self.REQUEST_OTP_BUTTON).click()

    def enter_otp(self, otp):
        inputs = WebDriverWait(self.driver, 5).until(
            EC.presence_of_all_elements_located(self.OTP_INPUTS)
        )
        if len(inputs) < len(otp):
            raise IndexError("OTP input fields are fewer than OTP digits")
        print(f"Typing OTP: {otp}")
        for i, digit in enumerate(otp):
            inputs[i].send_keys(digit)
            time.sleep(0.1)  # slow typing

    def click_verify(self):
        print("Clicking Verify button")
        self.driver.find_element(*self.VERIFY_BUTTON).click()

    def is_invalid_otp_displayed(self, timeout=5):
        try:
            # wait for message to appear
            WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(self.OTP_ERROR_MSG)
            )
            return True
        except:
            return False

    def is_invalid_phone_displayed(self):
        try:
            return self.driver.find_element(*self.PHONE_ERROR_MSG).is_displayed()
        except:
            return False

    def check_terms_of_use(self):
        self.driver.find_element(*self.TERMS_LINK).click()

    def check_privacy_policy(self):
        self.driver.find_element(*self.PRIVACY_LINK).click()