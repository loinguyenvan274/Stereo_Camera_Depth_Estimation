# import json
# import numpy as np
# import matplotlib.pyplot as plt
# import pandas as pd

# # 1. Read JSON
# with open("data_tong_hop.json", 'r') as f:
#     data = json.load(f)

# # 2. Split
# Z_values = np.array([item[0] for item in data], dtype=float)   # Z thực tế
# Disp_values = np.array([item[1] for item in data], dtype=float)  # disparity

# # 3. Compute z_real = M / d
# M = 40.552589  # F*B
# z_real = np.array([np.around(M / d, 2) for d in Disp_values])

# # 4. Compute error
# abs_error = np.abs(z_real - Z_values)
# relative_error = np.around(abs_error / Z_values * 100, 2)

# # 5. Create analysis table
# df = pd.DataFrame({
#     "Z_real": z_real,
#     "Z_true": Z_values,
#     "Abs_Error": abs_error,
#     "Rel_Error(%)": relative_error
# })

# print(df)

import json
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

# 1. Read JSON
with open("danh_gia.json", 'r') as f:
    data = json.load(f)

# 2. Split
Z_values = np.array([item[0] for item in data], dtype=float)    # Z thực tế
Disp_values = np.array([item[1] for item in data], dtype=float) # disparity

# 3. Compute z_real = M / d
M = 40.552589  # F*B
z_real = np.array([np.around(M / d, 2) for d in Disp_values])

# 4. Compute errors
abs_error = np.abs(z_real - Z_values)
relative_error = np.abs(abs_error / Z_values)  # dạng decimal
mape = np.mean(relative_error) * 100           # %
mae = np.mean(abs_error)
accuracy = 100 - mape

print("\n===== EVALUATION RESULT =====")
print(f"MAE  (Mean Absolute Error) : {mae:.4f}")
print(f"MAPE (Mean Absolute % Error): {mape:.2f}%")
print(f"ACCURACY of System          : {accuracy:.2f}%")
print("================================\n")

# 5. Plot Z_real vs Z_true
plt.figure(figsize=(8, 5))
plt.plot(Z_values, label="Z_ tự do", marker='o')
plt.plot(z_real, label="Z_do_boi camera stereo", marker='o')
plt.title("Comparison between Z_real and Z_true")
plt.xlabel("Sample Index")
plt.ylabel("Distance (Z)")
plt.grid(True)
plt.legend()
plt.show()

