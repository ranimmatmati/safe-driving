
import cv2
import time
from camera_manager import CameraManager


def test_camera():

    camera = CameraManager(source=0)

    try:
        camera.open()

        print("Waiting for camera frames...")

        for i in range(10):
            start = time.time()

            success, frame = camera.read()

            elapsed = time.time() - start

            if not success or frame is None:
                print(f"Frame {i + 1}: Failed")
                continue

            height, width = frame.shape[:2]

            print(
                f"Frame {i + 1}: "
                f"{width}x{height} | "
                f"Read time: {elapsed:.3f}s"
            )

            cv2.imshow("Camera Test", frame)

            if cv2.waitKey(100) & 0xFF == ord("q"):
                break

    except RuntimeError as error:
        print(error)

    finally:
        camera.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    test_camera()
