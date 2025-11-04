#       ▄▀▄       ▄▀▄
#      ▄█░░▀▀▀▀▀░░█▄
# ▄▄  █░░░░░░░░░░░█  ▄▄
#█▄▄█ █░░▀░░┬░░▀░░█ █▄▄█

###################################
##### Authors:                  #####
##### Stephane Vujasinovic      #####
##### Frederic Uhrweiller       #####
#####                           #####
##### Creation: 2017            #####
###################################


#***********************
#**** Main Programm ****
#***********************

# Nhập gói thư viện
import numpy as np
import cv2
from openpyxl import Workbook # Được sử dụng để ghi dữ liệu vào tệp Excel
from sklearn.preprocessing import normalize
import json

# Lọc (Filtering)
kernel= np.ones((3,3),np.uint8)

# file để lưu dữ liệu hiệu chuẩn
json_file = 'stereo_calib_data_ver_3.json'
count = 35

cap_ZD = []
khoang_cach_do = 0
buoc_nhay = 0
def view_toa_do(event,x,y,flags,param):
    if event == cv2.EVENT_LBUTTONDOWN:
        print("Toa do: ", x, y)

def coords_mouse_disp(event,x,y,flags,param):
    global count, khoang_cach_do, buoc_nhay, cap_ZD
    # if event == cv2.EVENT_LBUTTONDBLCLK:
    if event == cv2.EVENT_LBUTTONDOWN:
        #print x,y,disp[y,x],filteredImg[y,x]
        average=0
        for u in range (-1,2):
            for v in range (-1,2):
                average += disp[y+u,x+v]
        average=average/9
        print( str(count)+' Average Disparity: '+ str(average))
        # count += 3
        # print('$$Next measure at: '+str(count))

        # Distance= -593.97*average**(3) + 1506.8*average**(2) - 1373.1*average + 522.06
        # ----------------------------
        # cap_ZD.append([khoang_cach_do, average])
        # print("da luu du lieu ZD, D = ", khoang_cach_do, "cm, disp = ", average)
        # print("")
        # khoang_cach_do += buoc_nhay
        # print("khoang cach do tiep theo: ", khoang_cach_do, "cm")
        # ----------------------------
        # M = 40.72962588 # F*B
        M = 40.552589 # F*B

        Distance = M/average
        Distance= np.around(Distance,decimals=2)
        print('Distance: '+ str(Distance)+' cm')
        
# Phần này phải được bỏ comment nếu bạn muốn thực hiện các phép đo và lưu trữ chúng trong excel
##        ws.append([counterdist, average])
##        print('Measure at '+str(counterdist)+' cm, the dispasrity is ' + str(average))
##        if (counterdist <= 85):
##            counterdist += 3
##        elif(counterdist <= 120):
##            counterdist += 5
##        else:
##            counterdist += 10
##        print('Next distance to measure: '+str(counterdist)+'cm')

# Hàm callback cho sự kiện nhấp chuột
wb=Workbook()
ws=wb.active  

# #*************************************************
# #***** Parameters for Distortion Calibration *****
# #*************************************************

# # Tiêu chí kết thúc
# criteria =(cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 30, 0.001)
# criteria_stereo= (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 30, 0.001)

# # Chuẩn bị các điểm đối tượng (object points)
# objp = np.zeros((9*6,3), np.float32)
# objp[:,:2] = np.mgrid[0:9,0:6].T.reshape(-1,2)

# # Các mảng để lưu trữ các điểm đối tượng và các điểm ảnh từ tất cả các hình ảnh
# objpoints= []   # Các điểm 3D trong không gian thực
# imgpointsR= []  # Các điểm 2D trong mặt phẳng ảnh
# imgpointsL= []

# # Bắt đầu hiệu chỉnh từ máy ảnh
# print('Starting calibration for the 2 cameras... ')
# # Gọi tất cả các hình ảnh đã lưu
# for i in range(0,200):   # Đặt số lượng hình ảnh bạn đã chụp để hiệu chỉnh vào giữa range(0,?) khi bắt đầu từ số hình ảnh 0
#     t= str(i)
#     ChessImaR= cv2.imread('./anh_hieu_chinh_ver_2/chessboard-R'+t+'.png',0)     # Phía bên phải
#     ChessImaL= cv2.imread('./anh_hieu_chinh_ver_2/chessboard-L'+t+'.png',0)     # Phía bên trái
#     retR, cornersR = cv2.findChessboardCorners(ChessImaR,
#                                                  (9,6),None)  # Xác định số góc bàn cờ chúng ta đang tìm
#     retL, cornersL = cv2.findChessboardCorners(ChessImaL,
#                                                  (9,6),None)  # Phía bên trái
#     if (True == retR) & (True == retL):
#         objpoints.append(objp)
#         cv2.cornerSubPix(ChessImaR,cornersR,(11,11),(-1,-1),criteria)
#         cv2.cornerSubPix(ChessImaL,cornersL,(11,11),(-1,-1),criteria)
#         imgpointsR.append(cornersR)
#         imgpointsL.append(cornersL)

# # Xác định các giá trị mới cho các tham số khác nhau
# #   Phía bên phải
# retR, mtxR, distR, rvecsR, tvecsR = cv2.calibrateCamera(objpoints,
#                                                          imgpointsR,
#                                                          ChessImaR.shape[::-1],None,None)
# hR,wR= ChessImaR.shape[:2]
# OmtxR, roiR= cv2.getOptimalNewCameraMatrix(mtxR,distR,
#                                                  (wR,hR),1,(wR,hR))

# #   Phía bên trái
# retL, mtxL, distL, rvecsL, tvecsL = cv2.calibrateCamera(objpoints,
#                                                          imgpointsL,
#                                                          ChessImaL.shape[::-1],None,None)
# hL,wL= ChessImaL.shape[:2]
# OmtxL, roiL= cv2.getOptimalNewCameraMatrix(mtxL,distL,(wL,hL),1,(wL,hL))

# print('Cameras Ready to use')

# #********************************************
# #***** Calibrate the Cameras for Stereo *****
# #********************************************

# # Hàm StereoCalibrate
# # flags = 0
# # flags |= cv2.CALIB_FIX_INTRINSIC
# # flags |= cv2.CALIB_FIX_PRINCIPAL_POINT
# # flags |= cv2.CALIB_USE_INTRINSIC_GUESS
# # flags |= cv2.CALIB_FIX_FOCAL_LENGTH
# # flags |= cv2.CALIB_FIX_ASPECT_RATIO
# # flags |= cv2.CALIB_ZERO_TANGENT_DIST
# # flags |= cv2.CALIB_RATIONAL_MODEL
# # flags |= cv2.CALIB_SAME_FOCAL_LENGTH
# # flags |= cv2.CALIB_FIX_K3
# # flags |= cv2.CALIB_FIX_K4
# # flags |= cv2.CALIB_FIX_K5
# retS, MLS, dLS, MRS, dRS, R, T, E, F= cv2.stereoCalibrate(objpoints,
#                                                          imgpointsL,
#                                                          imgpointsR,
#                                                          mtxL,
#                                                          distL,
#                                                          mtxR,
#                                                          distR,
#                                                          ChessImaR.shape[::-1],
#                                                          criteria = criteria_stereo,
#                                                          flags = cv2.CALIB_FIX_INTRINSIC)

# # Hàm StereoRectify
# rectify_scale= 0 # nếu 0 ảnh bị cắt, nếu 1 ảnh không bị cắt
# RL, RR, PL, PR, Q, roiL, roiR= cv2.stereoRectify(MLS, dLS, MRS, dRS,
#                                                  ChessImaR.shape[::-1], R, T,
#                                                  rectify_scale,(0,0))  # tham số cuối cùng là alpha, nếu 0= bị cắt, nếu 1= không bị cắt
# # Hàm initUndistortRectifyMap
# Left_Stereo_Map= cv2.initUndistortRectifyMap(MLS, dLS, RL, PL,
#                                              ChessImaR.shape[::-1], cv2.CV_16SC2)    # cv2.CV_16SC2 định dạng này cho phép chương trình hoạt động nhanh hơn
# Right_Stereo_Map= cv2.initUndistortRectifyMap(MRS, dRS, RR, PR,
#                                               ChessImaR.shape[::-1], cv2.CV_16SC2)

# # Save the calibration results for later use (we won't do the calibration at each execution)
# calib_data = {'MLS': MLS.tolist(),
#               'dLS': dLS.tolist(),
#               'MRS': MRS.tolist(),
#               'dRS': dRS.tolist(),
#               'R': R.tolist(),
#               'T': T.tolist(),
#               'RL': RL.tolist(),
#               'RR': RR.tolist(),
#               'PL': PL.tolist(),
#               'PR': PR.tolist(),
#               'Q': Q.tolist()}

# with open(json_file, 'w', encoding='utf-8') as f:
#     json.dump(calib_data, f,indent =4)          

#*******************************************
#***** Parameters for the StereoVision *****
#*******************************************

# Load the calibration results from the json file
with open(json_file, 'r', encoding='utf-8') as f:
    calib_data = json.load(f)
MLS = np.array(calib_data['MLS'])
dLS = np.array(calib_data['dLS'])
MRS = np.array(calib_data['MRS'])
dRS = np.array(calib_data['dRS'])
R = np.array(calib_data['R'])
T = np.array(calib_data['T'])
RL = np.array(calib_data['RL'])
RR = np.array(calib_data['RR'])
PL = np.array(calib_data['PL'])
PR = np.array(calib_data['PR'])
Q = np.array(calib_data['Q'])


# fx = PL[0, 0]
# B = abs(T[0, 0])
# print('Focal length (fx): ', fx, " ")
# print('Baseline (B): ', B, " ")

# Hàm initUndistortRectifyMap (edit)
Left_Stereo_Map= cv2.initUndistortRectifyMap(MLS, dLS, RL, PL,
                                             (640,480), cv2.CV_16SC2)    # cv2.CV_16SC2 định dạng này cho phép chương trình hoạt động nhanh hơn
Right_Stereo_Map= cv2.initUndistortRectifyMap(MRS, dRS, RR, PR,
                                              (640,480), cv2.CV_16SC2)
# edit start
# Right_Stereo_Map= cv2.initUndistortRectifyMap(MLS, dLS, RL, PL,
#                                              (640,480), cv2.CV_16SC2)
# Left_Stereo_Map= cv2.initUndistortRectifyMap(MRS, dRS, RR, PR,
#                                               (640,480), cv2.CV_16SC2)
# edit end

# # # # # # #
# chỉnh     #
# # # # # # #
cv2.namedWindow("Filtered Depth", cv2.WINDOW_NORMAL)
cv2.resizeWindow("Filtered Depth", 800, 400)

# Tạo trackbars cho các tham số
cv2.createTrackbar("blockSize", "Filtered Depth", 3, 21, lambda x: None)
cv2.createTrackbar("numDisp", "Filtered Depth", 11, 15, lambda x: None)
cv2.createTrackbar("uniqueness", "Filtered Depth", 15, 30, lambda x: None)
cv2.createTrackbar("lambda", "Filtered Depth", 80000, 120000, lambda x: None)
cv2.createTrackbar("sigma", "Filtered Depth", 18, 50, lambda x: None)  # *10 để dễ kéo
cv2.createTrackbar("minDisparity", "Filtered Depth", 0, 200, lambda x: None)
# # # # # # #
# chỉnh     #
# # # # # # #


# # Tạo StereoSGBM và chuẩn bị tất cả các tham số
# window_size = 3
# min_disp = 0
# num_disp = 16*9
# # num_disp = 192
# stereo = cv2.StereoSGBM_create(minDisparity = min_disp,
#     numDisparities = num_disp,
#     blockSize = window_size,
#     uniquenessRatio = 15,
#     speckleWindowSize = 100,
#     speckleRange = 32,
#     disp12MaxDiff = 5,
#     P1 = 8*3*window_size**2,
#     P2 = 32*3*window_size**2)

# # Được sử dụng cho hình ảnh đã lọc
# stereoR=cv2.ximgproc.createRightMatcher(stereo) # Tạo một stereo khác cho bên phải lần này

# # Tham số Bộ lọc WLS
# lmbda = 80000
# sigma = 1.8
# visual_multiplier = 1.0
 
# wls_filter = cv2.ximgproc.createDisparityWLSFilter(matcher_left=stereo)
# wls_filter.setLambda(lmbda)
# wls_filter.setSigmaColor(sigma)

#*************************************
#***** Starting the StereoVision *****
#*************************************

# Gọi hai camera
CamR= cv2.VideoCapture(0)   # Nếu 0 là Camera phải và nếu 2 là Camera trái
CamL= cv2.VideoCapture(1)

while True:
    window_size = cv2.getTrackbarPos("blockSize", "Filtered Depth")
    if window_size % 2 == 0:
        window_size += 1  # blockSize phải là số lẻ

    num_disp = cv2.getTrackbarPos("numDisp", "Filtered Depth") * 16
    num_disp = max(16, num_disp)  # tránh 0

    uniqueness = cv2.getTrackbarPos("uniqueness", "Filtered Depth")
    lmbda = cv2.getTrackbarPos("lambda", "Filtered Depth")
    sigma = cv2.getTrackbarPos("sigma", "Filtered Depth") / 10.0
    min_disp = cv2.getTrackbarPos("minDisparity", "Filtered Depth")


    num_disp = num_disp - min_disp
    if num_disp % 16 != 0:
        num_disp += 16 - (num_disp % 16)
    # Cập nhật các tham số trong StereoSGBM
    stereo = cv2.StereoSGBM_create(
        minDisparity=min_disp,
        numDisparities=num_disp,
        blockSize=window_size,
        uniquenessRatio=uniqueness,
        speckleWindowSize=100,
        speckleRange=32,
        disp12MaxDiff=5,
        P1=8*3*window_size**2,
        P2=32*3*window_size**2,
        mode=cv2.STEREO_SGBM_MODE_SGBM_3WAY
    )
    stereoR=cv2.ximgproc.createRightMatcher(stereo)
    
    wls_filter = cv2.ximgproc.createDisparityWLSFilter(matcher_left=stereo)
    wls_filter.setLambda(lmbda)
    wls_filter.setSigmaColor(sigma)

    # Bắt đầu đọc hình ảnh Camera
    retR, frameR= CamR.read()
    retL, frameL= CamL.read()


    # Chỉnh sửa hình ảnh về xoay và căn chỉnh
    Left_nice= cv2.remap(frameL,Left_Stereo_Map[0],Left_Stereo_Map[1], interpolation = cv2.INTER_LANCZOS4, borderMode = cv2.BORDER_CONSTANT)  # Chỉnh sửa hình ảnh bằng các tham số hiệu chỉnh được tìm thấy trong quá trình khởi tạo
    Right_nice= cv2.remap(frameR,Right_Stereo_Map[0],Right_Stereo_Map[1], interpolation = cv2.INTER_LANCZOS4, borderMode = cv2.BORDER_CONSTANT)

   # Vẽ các đường màu đỏ
    # for line in range(0, int(Right_nice.shape[0]/20)): # Vẽ các đường trên hình ảnh. Số lượng đường được xác định bởi Kích thước hình ảnh/20
    #     Left_nice[line*20,:]= (0,0,255)
    #     Right_nice[line*20,:]= (0,0,255)

    # for line in range(0, int(frameR.shape[0]/20)): # Vẽ các đường trên hình ảnh. Số lượng đường được xác định bởi Kích thước hình ảnh/20
    #     frameL[line*20,:]= (0,255,0)
    #     frameR[line*20,:]= (0,255,0)    

    both = np.hstack((Left_nice, Right_nice))
    for y in range(0, both.shape[0], 40):  # Vẽ các đường ngang cách nhau 40 px
        cv2.line(both, (0, y), (both.shape[1], y), (0, 255, 0), 1)

    # cv2.imshow("Rectified Pair", both)
            
    # Hiển thị hình ảnh đã khử méo (Undistorted images)
    #cv2.imshow('Both Images', np.hstack([Left_nice, Right_nice]))
    #cv2.imshow('Normal', np.hstack([frameL, frameR]))

    # Chuyển đổi từ màu (BGR) sang xám
    grayR= cv2.cvtColor(Right_nice,cv2.COLOR_BGR2GRAY)
    grayL= cv2.cvtColor(Left_nice,cv2.COLOR_BGR2GRAY)

    # Tính toán 2 hình ảnh cho Depth_image (ảnh độ sâu)
    disp= stereo.compute(grayL,grayR).astype(np.float32)/ 16
    dispL= disp
    dispR= stereoR.compute(grayR,grayL)
    dispL= np.int16(dispL)
    dispR= np.int16(dispR)

    disp_vis = cv2.normalize(disp, None, 0, 255, cv2.NORM_MINMAX)
    disp_vis = np.uint8(disp_vis)
    cv2.imshow('Disparity', cv2.applyColorMap(disp_vis, cv2.COLORMAP_OCEAN))

    # Sử dụng bộ lọc WLS
    filteredImg= wls_filter.filter(dispL,grayL,None,dispR)
    filteredImg = cv2.normalize(src=filteredImg, dst=filteredImg, beta=0, alpha=255, norm_type=cv2.NORM_MINMAX)
    filteredImg = np.uint8(filteredImg)
    # cv2.imshow('Disparity Map', filteredImg)
    disp= ((disp.astype(np.float32)/ 16)-min_disp)/num_disp # Phép tính cho phép chúng ta có giá trị 0 cho đối tượng xa nhất có thể phát hiện

##    # Thay đổi kích thước hình ảnh để thực thi nhanh hơn
##    dispR= cv2.resize(disp,None,fx=0.7, fy=0.7, interpolation = cv2.INTER_AREA)

    # Lọc kết quả với bộ lọc đóng (closing filter)
    closing= cv2.morphologyEx(disp,cv2.MORPH_CLOSE, kernel) # Áp dụng bộ lọc hình thái để đóng các lỗ "đen" nhỏ trong ảnh (Loại bỏ nhiễu) 

    # Bản đồ màu (Colors map)
    dispc= (closing-closing.min())*255
    dispC= dispc.astype(np.uint8)                          # Chuyển đổi loại ma trận từ float32 sang uint8, bằng cách này bạn có thể hiển thị kết quả bằng hàm cv2.imshow()
    disp_Color= cv2.applyColorMap(dispC,cv2.COLORMAP_OCEAN)      # Thay đổi Màu của Hình ảnh thành Color_Map Ocean
    filt_Color= cv2.applyColorMap(filteredImg,cv2.COLORMAP_OCEAN)

    # Hiển thị kết quả cho Depth_image
    # cv2.imshow('Disparity', disp)
    #cv2.imshow('Closing',closing)
    #cv2.imshow('Color Depth',disp_Color)
    # cv2.imshow('Filtered Color Depth',filt_Color)
    # cv2.imshow('Real Color Image (Right)', Left_nice)

    # Nhấp chuột
    # cv2.setMouseCallback("Filtered Color Depth",coords_mouse_disp,filt_Color)
    cv2.imshow("view Toa Do", both)   # hoặc cv2.namedWindow("view Toa Do")
    cv2.setMouseCallback("view Toa Do", view_toa_do, both)

    
    # Kết thúc Chương trình
    if cv2.waitKey(1) & 0xFF == ord(' '):
        break
    # ====== Them cac chuc nang moi o day ======
    if cv2.waitKey(1) & 0xFF == ord('b'):
        print("loai bo cap ZD hien tai")
        cap_ZD.pop()
        # In du lieu ZD da luu  
        for i in range (0, len(cap_ZD)):
            print("D = ", cap_ZD[i][0], "cm, disp = ", cap_ZD[i][1])
        print("")
    if cv2.waitKey(1) & 0xFF == ord('u'):
        print("Cập nhật bước nhảy")
        buoc_nhay = int(input("Nhập bước nhảy (cm): "))
        print("cap nhat khoang cach do: ")
        khoang_cach_do = int(input("Nhập khoảng cách đo ban đầu (cm): "))
        print("")
        print("Bước nhảy đã được cập nhật: ", buoc_nhay, "cm")
        print("Khoảng cách đo ban đầu đã được cập nhật: ", khoang_cach_do, "cm")

    if cv2.waitKey(1) & 0xFF == ord('s'):
        cap_ZD_serializable = []
        for distance, disparity in cap_ZD:
            # Chuyển đổi mỗi phần tử (khoảng cách và độ chênh lệch) sang float tiêu chuẩn
            d_float = float(distance) if hasattr(distance, 'item') else distance
            disp_float = float(disparity) if hasattr(disparity, 'item') else disparity
            
            # Ghi chú: Sử dụng .item() là cách chuẩn của NumPy để lấy giá trị float/int Python.
            # Nếu đó là một list (có thể chứa các phần tử float32), bạn cần duyệt qua nó.
            
            cap_ZD_serializable.append([d_float, disp_float])

        with open("data_zd1.json", 'w', encoding='utf-8') as f:
            # Sử dụng list đã chuyển đổi
            json.dump(cap_ZD_serializable, f, indent=4)
        print("Du lieu ZD da duoc luu vao file data_zd.json\n")
        
    if cv2.waitKey(1) & 0xFF == ord('v'):
        print("Du lieu ZD hien tai: ")
        for i in range (0, len(cap_ZD)):
            print("D = ", cap_ZD[i][0], "cm, disp = ", cap_ZD[i][1])
        print("")
        



# Lưu excel
##wb.save("data4.xlsx")

# Giải phóng Camera
CamR.release()
CamL.release()
cv2.destroyAllWindows()