import numpy as np
from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt

# 1. Chuẩn bị dữ liệu (Ví dụ)
# X: Biến độc lập (phải là mảng 2 chiều cho sklearn)
# Y: Biến phụ thuộc (mục tiêu)

Y = np.array([40, 45, 50, 55, 60, 63, 66, 70, 74, 77, 80, 85, 90, 95, 100, 105, 110, 115, 120, 125, 130, 135, 140, 145])
X = np.array([
    0.9921875, 0.8914388, 0.79871964, 0.72943795, 0.671875, 0.6402452,
    0.6170247, 0.5777995, 0.54823136, 0.5254991, 0.5143772, 0.4778646,
    0.4545356, 0.43001303, 0.40673828, 0.39057076, 0.37467447, 0.35454643,
    0.34320748, 0.3295356, 0.31195748, 0.30447048, 0.29866537, 0.28797743
]).reshape((-1, 1))
# 2. Tạo mô hình hồi quy tuyến tính
model = LinearRegression()

# 3. Huấn luyện mô hình (Fitting)
model.fit(X, Y)

# 4. Trích xuất các hệ số
# a: Hệ số góc (slope) - Tương ứng với 'a' trong y = ax + b
coefficient = model.coef_[0]

# b: Hệ số chặn (intercept) - Tương ứng với 'b' trong y = ax + b
intercept = model.intercept_

# 5. In kết quả phương trình
print(f"Hệ số góc (a): {coefficient:.4f}")
print(f"Hệ số chặn (b): {intercept:.4f}")
print("-" * 30)
print(f"Phương trình hồi quy tuyến tính: y = {coefficient:.4f} * x + {intercept:.4f}")
print("-" * 30)

# 6. Dự đoán giá trị (Tùy chọn)
Y_pred = model.predict(X)

# 7. Vẽ biểu đồ (Tùy chọn)
plt.scatter(X, Y, color='blue', label='Dữ liệu thực tế')
plt.plot(X, Y_pred, color='red', label='Đường hồi quy')
plt.title('Hồi quy tuyến tính')
plt.xlabel('Biến độc lập (X)')
plt.ylabel('Biến phụ thuộc (Y)')
plt.legend()
plt.grid(True)
plt.show()