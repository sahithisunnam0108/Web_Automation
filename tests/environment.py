# import sys
# import os
# from datetime import datetime
# from utils.driver.webdriver import get_driver
# from helpers.screenshot_helper import ScreenshotHelper
# from utils.config.applicationLaunch import AppConfig
# from utils.recording_helper import RecordingHelper  # <-- our new recording class

# # Add project root to Python path so imports work
# project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
# if project_root not in sys.path:
#     sys.path.insert(0, project_root)

# # Initialize global recording helper
# recording_helper = RecordingHelper(folder="test_videos")

# def before_scenario(context, scenario):
#     """
#     Runs before every scenario.
#     Initializes WebDriver, opens base URL, and starts screen recording.
#     """
#     context.driver = get_driver()
#     base_url = AppConfig.get_base_url()
#     context.driver.get(base_url)

#     # Start recording
#     scenario_name = scenario.name.replace(" ", "_")
#     context.video_file = recording_helper.start_recording(
#         duration=600,  # max duration in seconds
#         name_prefix=scenario_name
#     )

# def after_scenario(context, scenario):
#     """
#     Runs after every scenario.
#     Stops recording, captures screenshot on failure, and closes the browser.
#     """
#     try:
#         # Stop video recording
#         recording_helper.stop_recording()
#         print(f"Scenario '{scenario.name}' recording saved at: {context.video_file}")

#         # Capture screenshot if scenario failed
#         if scenario.status == "failed":
#             ScreenshotHelper.capture(context.driver, scenario.name)
#     finally:
#         # Ensure browser closes
#         if hasattr(context, "driver") and context.driver:
#             context.driver.quit()


import sys
import os
import re
from datetime import datetime
from utils.driver.webdriver import get_driver
from helpers.screenshot_helper import ScreenshotHelper
from utils.config.applicationLaunch import AppConfig
from utils.recording_helper import RecordingHelper

# Add project root to Python path
project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

# Initialize recording helper
recording_helper = RecordingHelper(folder="test_videos")


def sanitize_filename(name):
    """Remove invalid characters from filename"""
    return re.sub(r'[<>:"/\\\\|?*]', '_', name)


def before_scenario(context, scenario):
    """
    Setup before each scenario:
    - Launch browser
    - Open base URL
    - Start recording
    """
    context.driver = get_driver()
    base_url = AppConfig.get_base_url()
    context.driver.get(base_url)

    # Safe scenario name
    scenario_name = sanitize_filename(scenario.name)

    try:
        context.video_file = recording_helper.start_recording(
            duration=600,
            name_prefix=scenario_name
        )
    except Exception as e:
        print(f"⚠️ Recording failed to start: {e}")
        context.video_file = None


def after_scenario(context, scenario):
    """
    Teardown after each scenario:
    - Stop recording
    - Save/delete video based on result
    - Capture screenshot on failure
    - Quit driver
    """
    try:
        # Stop recording safely
        try:
            recording_helper.stop_recording()
        except Exception as e:
            print(f"⚠️ Recording stop failed: {e}")

        # Handle results
        if scenario.status == "failed":
            print(f"❌ Scenario FAILED: {scenario.name}")

            # Capture screenshot
            ScreenshotHelper.capture(context.driver, scenario.name)

            if context.video_file:
                print(f"🎥 Video saved: {context.video_file}")

        else:
            print(f"✅ Scenario PASSED: {scenario.name}")

            # Delete video if passed
            if context.video_file and os.path.exists(context.video_file):
                os.remove(context.video_file)

    finally:
        # Always close browser
        if hasattr(context, "driver") and context.driver:
            context.driver.quit()