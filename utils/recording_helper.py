import cv2
import numpy as np
import mss
import threading
import time
import os
from datetime import datetime

class RecordingHelper:
    def __init__(self, folder="test_videos"):
        self.folder = folder
        self.sct = mss.mss()

        # ✅ Safer monitor selection (full screen)
        self.monitor = self.sct.monitors[0]

        self.recording = False
        self.thread = None

        os.makedirs(self.folder, exist_ok=True)

    def _record(self, filename, duration=15):
        try:
            width = self.monitor["width"]
            height = self.monitor["height"]

            fourcc = cv2.VideoWriter_fourcc(*'XVID')
            out = cv2.VideoWriter(filename, fourcc, 8.0, (width, height))

            if not out.isOpened():
                print("❌ VideoWriter failed to open")
                return

            start_time = time.time()

            while self.recording and (time.time() - start_time < duration):
                img = np.array(self.sct.grab(self.monitor))
                frame = cv2.cvtColor(img, cv2.COLOR_BGRA2BGR)
                out.write(frame)

                time.sleep(0.1)  # ✅ reduces CPU usage

            out.release()
            cv2.destroyAllWindows()

        except Exception as e:
            print(f"⚠️ Recording error: {e}")

    def start_recording(self, duration=15, name_prefix="test"):
        try:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = os.path.join(self.folder, f"{name_prefix}_{timestamp}.avi")

            self.recording = True

            # ✅ daemon thread (prevents blocking)
            self.thread = threading.Thread(
                target=self._record,
                args=(filename, duration),
                daemon=True
            )
            self.thread.start()

            return filename

        except Exception as e:
            print(f"⚠️ Failed to start recording: {e}")
            return None

    def stop_recording(self):
        self.recording = False

        if self.thread and self.thread.is_alive():
            self.thread.join(timeout=5)  # ✅ avoid hanging