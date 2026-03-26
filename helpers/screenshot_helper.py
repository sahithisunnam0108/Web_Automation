import os
from datetime import datetime


class ScreenshotHelper:

    SNAPSHOT_DIR = "Snapshot"

    @staticmethod
    def capture(driver, name="screenshot"):

        # Create folder if it doesn't exist
        if not os.path.exists(ScreenshotHelper.SNAPSHOT_DIR):
            os.makedirs(ScreenshotHelper.SNAPSHOT_DIR)

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

        file_name = f"{name}_{timestamp}.png"

        file_path = os.path.join(ScreenshotHelper.SNAPSHOT_DIR, file_name)

        driver.save_screenshot(file_path)

        return file_path