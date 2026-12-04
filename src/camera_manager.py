
import cv2


class CameraManager:
    def __init__(self, source=0, width=None, height=None):
        self.source = source
        self.camera = None
        self.width = width
        self.height = height

    def open(self):
        """Open a webcam, video file, or network stream."""

        self.camera = cv2.VideoCapture(self.source)
        if self.width:
            self.camera.set(cv2.CAP_PROP_FRAME_WIDTH, self.width)
        if self.height:
            self.camera.set(cv2.CAP_PROP_FRAME_HEIGHT, self.height)
        if not self.camera.isOpened():
            self.camera.release()
            self.camera = None
            raise RuntimeError(
                f"Cannot open video source: {self.source}"
            )

        print(f"Camera opened successfully: {self.source}")

    def read(self):
        """Read one frame from the source."""

        if self.camera is None or not self.camera.isOpened():
            return False, None

        success, frame = self.camera.read()

        return success, frame

    def release(self):
        """Release the camera."""

        if self.camera is not None:
            self.camera.release()
            self.camera = None

            print("Camera released.")
