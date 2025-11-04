import cv2

def find_cameras(max_tested=10):
    """
    Tìm các camera khả dụng trên máy.
    
    Args:
        max_tested (int): Số index tối đa sẽ thử (mặc định 10)
    
    Returns:
        List[int]: Danh sách các index camera có thể mở được
    """
    available_cams = []
    for i in range(max_tested):
        cap = cv2.VideoCapture(i)
        if cap.isOpened():
            ret, frame = cap.read()
            if ret:
                available_cams.append(i)
            cap.release()
    return available_cams


if __name__ == "__main__":
    cams = find_cameras()
    print("Các camera khả dụng:", cams)
