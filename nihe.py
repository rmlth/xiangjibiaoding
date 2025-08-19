import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

# 你的数据
D_values = np.array([
    210, 204.74, 200.45, 195.4, 188.72, 183.41, 178.09, 174.49, 170.2,
    164.8, 161.2, 156.09, 152.27, 147.82, 144.5, 140.8, 136.9,
   132.8, 128.9, 124.7, 120.9,116.8,112.8,108.9,104.7,101.2
])

K_values = np.array([
    1350.778, 1427.651, 1481.484, 1563.311, 1619.405, 1742.252, 1840.469,
    1971.903, 2044.362, 2140.293, 2271.107, 2416.025, 2544.363, 2674.424,
    2918.207,3070.635, 3279.938, 3467.707, 3648.263
    , 3919.043, 4199.513,4397.941,4772.523,5247.318,5625.334,6013.578
])

# 计算 S = K / D^2
S_values = K_values / (D_values ** 2)

# 拟合函数 D = a * S^(-b)
def model(S, a, b):
    return a * S**(-b)

popt, _ = curve_fit(model, S_values, D_values)
a, b = popt
print(f"拟合函数: D = {a:.2f} * S^(-{b:.2f})")

# 绘图验证拟合效果
S_test = np.linspace(min(S_values), max(S_values), 200)
D_pred = model(S_test, a, b)

plt.scatter(S_values, D_values, label="原始数据")
plt.plot(S_test, D_pred, 'r-', label=f"拟合曲线\na={a:.2f}, b={b:.2f}")
plt.xlabel("S = A_img / A_screen")
plt.ylabel("距离 D (mm)")
plt.legend()
plt.grid()
plt.title("S 与 距离D的拟合关系")
plt.show()