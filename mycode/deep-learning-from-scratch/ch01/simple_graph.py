# coding: utf-8
import matplotlib.pyplot as plt
import numpy as np

# 创建数据
x = np.arange(0, 6, 0.1) # 从 0 到 6，以 0.1 为间隔生成
y = np.sin(x)

# 绘制图表
plt.plot(x, y)
plt.show()