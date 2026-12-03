"""环境验证脚本（D1 第 1 天用）

用途：确认 Python 和三个库都装好了，且能真的算出东西、画出图。
用法：把本文件复制到英文路径下，例如 D:/work/robot-sim/check_env.py
      然后在该目录下运行：  python check_env.py
预期：打印四行版本号、旋转验证 [0. 1.]、同目录出现一张 check_env.png
"""

import os
import sys

import numpy as np
import scipy
import matplotlib

matplotlib.use("Agg")  # 不弹窗，直接存图，避免各种后端问题
import matplotlib.pyplot as plt

# ---- 1. 四个版本号 ----
print("Python      :", sys.version.split()[0])
print("numpy       :", np.__version__)
print("scipy       :", scipy.__version__)
print("matplotlib  :", matplotlib.__version__)

# ---- 2. 旋转验证：绕原点转 90 度，(1,0) 应该变成 (0,1) ----
th = np.deg2rad(90.0)
R = np.array([[np.cos(th), -np.sin(th)],
              [np.sin(th),  np.cos(th)]])
v = R @ np.array([1.0, 0.0])
print("旋转验证    :", np.round(v, 6), "  <- 应该是 [0. 1.]")

# ---- 3. 画一张图并存成 png ----
plt.rcParams["font.sans-serif"] = ["Microsoft YaHei"]  # 中文不乱码
plt.rcParams["axes.unicode_minus"] = False             # 负号不乱码

x = np.linspace(-3, 3, 200)
plt.figure(figsize=(6, 4))
plt.plot(x, x ** 2, label="y = x²")
plt.plot(x, -x ** 2, label="y = -x²")
plt.xlabel("x")
plt.ylabel("y")
plt.title("环境验证：抛物线")
plt.legend()
plt.grid(alpha=0.3)

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "check_env.png")
plt.savefig(out, dpi=120, bbox_inches="tight")
print("图已保存    :", out)
print("\n如果上面四行版本号都出来了、旋转验证是 [0. 1.]、png 也生成了，环境就算通了。")
