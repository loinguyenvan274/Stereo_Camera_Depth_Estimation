# import json

# import numpy as np

# with open("data_tong_hop.json", 'r') as f:
#     data = json.load(f)

# for i in range (0, len(data)):
#     print("Z = ", data[i][0], "cm, disp = ", data[i][1])
#     print("")


import json
import numpy as np
import matplotlib.pyplot as plt

# 1. Đọc dữ liệu từ file JSON
with open("data_tong_hop.json", 'r') as f:
    data = json.load(f)

# 2. Phân tách dữ liệu
Z_values = np.array([item[0] for item in data], dtype=float)   # Z
Disp_values = np.array([item[1] for item in data], dtype=float)  # disparity

# ==========================
# 3. Least Squares để tìm M
# ==========================
# M = mean(Z * d)
M = np.mean(Z_values * Disp_values)
print(f"\n>>> M (Least Squares) = {M:.6f}")

# 4. Vẽ đồ thị
plt.figure(figsize=(10, 6))
plt.scatter(Disp_values, Z_values, label='Data', color='blue')
plt.plot(Disp_values, Z_values, '--', color='red', alpha=0.6)

plt.title('Quan hệ giữa Disparity và Z')
plt.xlabel('Disparity (pixel)')
plt.ylabel('Depth Z (cm)')
plt.gca().invert_xaxis()
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.show()
