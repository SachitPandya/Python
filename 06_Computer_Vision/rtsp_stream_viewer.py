"""Show a live RTSP camera stream in a window. Press q to quit.

Set the stream URL (including any username/password) in the RTSP_URL
environment variable rather than writing it in this file.
"""
import os
import cv2

rtsp_url = os.environ.get("RTSP_URL", "rtsp://192.168.1.86:8554/robot_1_camera_0?byPassMe=true")
cap=cv2.VideoCapture(rtsp_url,cv2.CAP_DSHOW)
while True:
    ret,frame=cap.read()
    if not ret:
        print("OOPS!!")
        break
    cv2.imshow("Broad",frame)

    if cv2.waitKey(1)& 0XFF==ord("q"):
        print("Quit")
        break
cap.release()
cv2.destroyAllWindows()