from behave import given, when, then
from utils.config.applicationLaunch import AppConfig
from pages.login_page import LoginPage

@given('The user has opened the Flipkart login page')
def step_open_login_page(context):
    print("STEP: Opening Flipkart login page")
    base_url = AppConfig.get_base_url()
    context.driver.get(base_url)
    context.login_page = LoginPage(context.driver)

@when('The user enters a valid phone number "{phone}"')
def step_enter_phone(context, phone):
    print(f"STEP: Entering valid phone number {phone}")
    context.login_page.enter_username(phone)

@when('The user enters an invalid phone number "{phone}"')
def step_enter_invalid_phone(context, phone):
    print(f"STEP: Entering invalid phone number {phone}")
    context.login_page.enter_username(phone)

@when('The user clicks on "Request OTP" button')
def step_click_request_otp(context):
    context.login_page.click_request_otp()

@when('The user enters a random OTP "{otp}"')
def step_enter_random_otp(context, otp):
    context.login_page.enter_otp(otp)
    context.login_page.click_verify()

@then('An invalid OTP error should be displayed')
def step_check_invalid_otp(context):
    print("STEP: Verifying invalid OTP message is displayed")
    assert context.login_page.is_invalid_otp_displayed(), "Invalid OTP message not shown"

@then('An error message should be displayed')
def step_check_invalid_phone(context):
    print("STEP: Verifying invalid phone number message is displayed")
    assert context.login_page.is_invalid_phone_displayed(), "Invalid phone message not shown"