import cv2 #OpenCV
from AsciiRenderer import AsciiRenderer

renderer = AsciiRenderer()

video_capture = cv2.VideoCapture(0)

while video_capture.isOpened():
    is_ok, frame = video_capture.read()

    if not is_ok:
        break


    ascii_frame = renderer.render(frame)

    cv2.imshow("AsciiRenderer", ascii_frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

video_capture.release()
cv2.destroyAllWindows()