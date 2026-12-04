# coding: utf-8
import numpy as np
import matplotlib.pyplot as plt

# 创建数据
x = np.arange(0, 6, 0.1) # 从 0 到 6，以 0.1 为间隔生成
y1 = np.sin(x)
y2 = np.cos(x)

# 绘制图表
plt.plot(x, y1, label="sin")
plt.plot(x, y2, linestyle = "--", label="cos")
plt.xlabel("x") # x 轴标签
plt.ylabel("y") # y 轴标签
plt.title('sin & cos')
plt.legend()
plt.show()