import cv2

# Mở 2 camera (ID 0 và 1, có thể thay đổi tùy máy)
cam_left = cv2.VideoCapture(0)
cam_right = cv2.VideoCapture(1)

while True:
    retL, frameL = cam_left.read()
    retR, frameR = cam_right.read()

    if not retL or not retR:
        print("Không đọc được camera")
        break

    # Hiển thị 2 cửa sổ
    cv2.imshow("Left Camera", frameL)
    cv2.imshow("Right Camera", frameR)

    # Nhấn ESC để thoát
    if cv2.waitKey(1) & 0xFF == 27:
        break

cam_left.release()
cam_right.release()
cv2.destroyAllWindows()
