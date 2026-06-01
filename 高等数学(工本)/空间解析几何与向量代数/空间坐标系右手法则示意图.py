import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from mpl_toolkits.mplot3d import Axes3D
import matplotlib

# 设置中文字体，防止乱码
plt.rcParams['font.sans-serif'] = ['SimHei']  # 用来正常显示中文标签
plt.rcParams['axes.unicode_minus'] = False  # 用来正常显示负号

# 创建图形和3D坐标轴
fig = plt.figure(figsize=(16, 10))

# 1. 右手坐标系示意图
ax1 = fig.add_subplot(231, projection='3d')
ax1.set_title("1. 右手坐标系", fontsize=12, fontweight='bold')
ax1.set_xlabel('X')
ax1.set_ylabel('Y')
ax1.set_zlabel('Z')
ax1.set_xlim([-1, 1])
ax1.set_ylim([-1, 1])
ax1.set_zlim([-1, 1])
ax1.view_init(elev=20, azim=30)

# 绘制坐标轴
ax1.quiver(0, 0, 0, 1, 0, 0, color='r', arrow_length_ratio=0.1, label='X')
ax1.quiver(0, 0, 0, 0, 1, 0, color='g', arrow_length_ratio=0.1, label='Y')
ax1.quiver(0, 0, 0, 0, 0, 1, color='b', arrow_length_ratio=0.1, label='Z')

# 添加轴标签
ax1.text(1.1, 0, 0, 'X', fontsize=12, color='r')
ax1.text(0, 1.1, 0, 'Y', fontsize=12, color='g')
ax1.text(0, 0, 1.1, 'Z', fontsize=12, color='b')

# 绘制右手示意图
# 简单的手掌轮廓
theta = np.linspace(0, 2*np.pi, 20)
x_hand = 0.3 * np.cos(theta) - 0.2
y_hand = 0.3 * np.sin(theta) + 0.2
z_hand = np.zeros_like(theta)
ax1.plot(x_hand, y_hand, z_hand, 'k-', linewidth=1, alpha=0.5)

# 手指示意
ax1.quiver(-0.2, 0.5, 0, 0.3, 0, 0, color='k', arrow_length_ratio=0.1, linewidth=1, alpha=0.5)
ax1.text(0.1, 0.5, 0, '拇指=Z', fontsize=8)
ax1.quiver(0.5, 0.2, 0, 0, 0.3, 0, color='k', arrow_length_ratio=0.1, linewidth=1, alpha=0.5)
ax1.text(0.5, 0.5, 0, '食指=Y', fontsize=8)
ax1.quiver(0.5, -0.2, 0, 0, 0, 0.3, color='k', arrow_length_ratio=0.1, linewidth=1, alpha=0.5)
ax1.text(0.5, -0.2, 0.3, '中指=X', fontsize=8)

# 2. 绕Z轴旋转
ax2 = fig.add_subplot(232, projection='3d')
ax2.set_title("2. 绕Z轴旋转", fontsize=12, fontweight='bold')
ax2.set_xlabel('X')
ax2.set_ylabel('Y')
ax2.set_zlabel('Z')
ax2.set_xlim([-1.5, 1.5])
ax2.set_ylim([-1.5, 1.5])
ax2.set_zlim([-0.5, 1])

# 3. 绕X轴旋转
ax3 = fig.add_subplot(233, projection='3d')
ax3.set_title("3. 绕X轴旋转", fontsize=12, fontweight='bold')
ax3.set_xlabel('X')
ax3.set_ylabel('Y')
ax3.set_zlabel('Z')
ax3.set_xlim([-0.5, 1])
ax3.set_ylim([-1.5, 1.5])
ax3.set_zlim([-1.5, 1.5])

# 4. 绕Y轴旋转
ax4 = fig.add_subplot(234, projection='3d')
ax4.set_title("4. 绕Y轴旋转", fontsize=12, fontweight='bold')
ax4.set_xlabel('X')
ax4.set_ylabel('Y')
ax4.set_zlabel('Z')
ax4.set_xlim([-1.5, 1.5])
ax4.set_ylim([-0.5, 1])
ax4.set_zlim([-1.5, 1.5])

# 5. 向量叉积示例
ax5 = fig.add_subplot(235, projection='3d')
ax5.set_title("5. 向量叉积: a × b = c", fontsize=12, fontweight='bold')
ax5.set_xlabel('X')
ax5.set_ylabel('Y')
ax5.set_zlabel('Z')
ax5.set_xlim([-1, 2])
ax5.set_ylim([-1, 2])
ax5.set_zlim([-1, 2])

# 6. 旋转方向定义
ax6 = fig.add_subplot(236, projection='3d')
ax6.set_title("6. 旋转方向定义", fontsize=12, fontweight='bold')
ax6.set_xlabel('X')
ax6.set_ylabel('Y')
ax6.set_zlabel('Z')
ax6.set_xlim([-1.5, 1.5])
ax6.set_ylim([-1.5, 1.5])
ax6.set_zlim([-0.5, 1.5])

# 动画更新函数
def update(frame):
    angle = frame * 0.1
    
    # 清除之前的绘图
    for ax in [ax2, ax3, ax4, ax5, ax6]:
        ax.cla()
    
    # 设置每个子图的标题和标签
    ax2.set_title("2. 绕Z轴旋转", fontsize=12, fontweight='bold')
    ax2.set_xlabel('X')
    ax2.set_ylabel('Y')
    ax2.set_zlabel('Z')
    ax2.set_xlim([-1.5, 1.5])
    ax2.set_ylim([-1.5, 1.5])
    ax2.set_zlim([-0.5, 1])
    
    ax3.set_title("3. 绕X轴旋转", fontsize=12, fontweight='bold')
    ax3.set_xlabel('X')
    ax3.set_ylabel('Y')
    ax3.set_zlabel('Z')
    ax3.set_xlim([-0.5, 1])
    ax3.set_ylim([-1.5, 1.5])
    ax3.set_zlim([-1.5, 1.5])
    
    ax4.set_title("4. 绕Y轴旋转", fontsize=12, fontweight='bold')
    ax4.set_xlabel('X')
    ax4.set_ylabel('Y')
    ax4.set_zlabel('Z')
    ax4.set_xlim([-1.5, 1.5])
    ax4.set_ylim([-0.5, 1])
    ax4.set_zlim([-1.5, 1.5])
    
    ax5.set_title("5. 向量叉积: a × b = c", fontsize=12, fontweight='bold')
    ax5.set_xlabel('X')
    ax5.set_ylabel('Y')
    ax5.set_zlabel('Z')
    ax5.set_xlim([-1, 2])
    ax5.set_ylim([-1, 2])
    ax5.set_zlim([-1, 2])
    
    ax6.set_title("6. 旋转方向定义", fontsize=12, fontweight='bold')
    ax6.set_xlabel('X')
    ax6.set_ylabel('Y')
    ax6.set_zlabel('Z')
    ax6.set_xlim([-1.5, 1.5])
    ax6.set_ylim([-1.5, 1.5])
    ax6.set_zlim([-0.5, 1.5])
    
    # 2. 绕Z轴旋转可视化
    # 绘制坐标轴
    ax2.quiver(0, 0, 0, 1, 0, 0, color='r', arrow_length_ratio=0.1, alpha=0.5)
    ax2.quiver(0, 0, 0, 0, 1, 0, color='g', arrow_length_ratio=0.1, alpha=0.5)
    ax2.quiver(0, 0, 0, 0, 0, 1, color='b', arrow_length_ratio=0.1, alpha=0.5)
    
    # 绘制旋转箭头
    arrow_x = np.cos(angle)
    arrow_y = np.sin(angle)
    ax2.quiver(0, 0, 0, arrow_x, arrow_y, 0, 
               color='purple', arrow_length_ratio=0.1, linewidth=2)
    
    # 绘制旋转圆弧
    theta = np.linspace(0, angle, 50)
    arc_x = 0.8 * np.cos(theta)
    arc_y = 0.8 * np.sin(theta)
    ax2.plot(arc_x, arc_y, 0, 'r--', linewidth=1)
    
    ax2.text(arrow_x*1.2, arrow_y*1.2, 0, '逆时针\n旋转', 
             fontsize=8, ha='center', color='purple')
    ax2.text(0, 0, 1.1, '从Z+方向看', fontsize=9, ha='center')
    
    # 3. 绕X轴旋转可视化
    ax3.quiver(0, 0, 0, 1, 0, 0, color='r', arrow_length_ratio=0.1, alpha=0.5)
    ax3.quiver(0, 0, 0, 0, 1, 0, color='g', arrow_length_ratio=0.1, alpha=0.5)
    ax3.quiver(0, 0, 0, 0, 0, 1, color='b', arrow_length_ratio=0.1, alpha=0.5)
    
    # 绘制旋转箭头
    arrow_y = np.cos(angle)
    arrow_z = np.sin(angle)
    ax3.quiver(0, 0, 0, 0, arrow_y, arrow_z, 
               color='purple', arrow_length_ratio=0.1, linewidth=2)
    
    # 绘制旋转圆弧
    theta = np.linspace(0, angle, 50)
    arc_y = 0.8 * np.cos(theta)
    arc_z = 0.8 * np.sin(theta)
    ax3.plot(np.zeros_like(theta), arc_y, arc_z, 'g--', linewidth=1)
    
    ax3.text(0, arrow_y*1.2, arrow_z*1.2, '逆时针\n旋转', 
             fontsize=8, ha='center', color='purple')
    ax3.text(1.1, 0, 0, '从X+方向看', fontsize=9, ha='center')
    
    # 4. 绕Y轴旋转可视化
    ax4.quiver(0, 0, 0, 1, 0, 0, color='r', arrow_length_ratio=0.1, alpha=0.5)
    ax4.quiver(0, 0, 0, 0, 1, 0, color='g', arrow_length_ratio=0.1, alpha=0.5)
    ax4.quiver(0, 0, 0, 0, 0, 1, color='b', arrow_length_ratio=0.1, alpha=0.5)
    
    # 绘制旋转箭头
    arrow_z = np.cos(angle)
    arrow_x = np.sin(angle)
    ax4.quiver(0, 0, 0, arrow_x, 0, arrow_z, 
               color='purple', arrow_length_ratio=0.1, linewidth=2)
    
    # 绘制旋转圆弧
    theta = np.linspace(0, angle, 50)
    arc_x = 0.8 * np.sin(theta)
    arc_z = 0.8 * np.cos(theta)
    ax4.plot(arc_x, np.zeros_like(theta), arc_z, 'b--', linewidth=1)
    
    ax4.text(arrow_x*1.2, 0, arrow_z*1.2, '逆时针\n旋转', 
             fontsize=8, ha='center', color='purple')
    ax4.text(0, 1.1, 0, '从Y+方向看', fontsize=9, ha='center')
    
    # 5. 向量叉积可视化
    # 定义向量
    a = np.array([1.5, 0, 0])  # 沿X轴的向量
    b = np.array([0, 1.5, 0])  # 沿Y轴的向量
    c = np.cross(a, b)  # 叉积结果
    
    # 绘制坐标轴
    ax5.quiver(0, 0, 0, 2, 0, 0, color='r', arrow_length_ratio=0.05, alpha=0.3)
    ax5.quiver(0, 0, 0, 0, 2, 0, color='g', arrow_length_ratio=0.05, alpha=0.3)
    ax5.quiver(0, 0, 0, 0, 0, 2, color='b', arrow_length_ratio=0.05, alpha=0.3)
    
    # 绘制向量a, b, c
    ax5.quiver(0, 0, 0, a[0], a[1], a[2], 
               color='red', arrow_length_ratio=0.1, linewidth=3)
    ax5.quiver(0, 0, 0, b[0], b[1], b[2], 
               color='green', arrow_length_ratio=0.1, linewidth=3)
    ax5.quiver(0, 0, 0, c[0], c[1], c[2], 
               color='blue', arrow_length_ratio=0.1, linewidth=3)
    
    # 添加向量标签
    ax5.text(a[0]/2, a[1]/2, a[2]/2, 'a', fontsize=12, color='red')
    ax5.text(b[0]/2, b[1]/2, b[2]/2, 'b', fontsize=12, color='green')
    ax5.text(c[0]/2, c[1]/2, c[2]/2, 'c = a×b', fontsize=12, color='blue')
    
    # 绘制a和b所在的平面
    xx, yy = np.meshgrid(np.linspace(-0.5, 1.5, 2), np.linspace(-0.5, 1.5, 2))
    zz = np.zeros_like(xx)
    ax5.plot_surface(xx, yy, zz, alpha=0.2, color='yellow')
    
    # 添加右手法则示意图
    ax5.text(0, 0, 1.8, '右手定则:', fontsize=10, ha='center')
    ax5.text(0, 0, 1.5, '食指→a, 中指→b, 拇指→c', fontsize=8, ha='center')
    
    # 6. 旋转方向定义可视化
    ax6.quiver(0, 0, 0, 1, 0, 0, color='r', arrow_length_ratio=0.1, alpha=0.5)
    ax6.quiver(0, 0, 0, 0, 1, 0, color='g', arrow_length_ratio=0.1, alpha=0.5)
    ax6.quiver(0, 0, 0, 0, 0, 1, color='b', arrow_length_ratio=0.1, alpha=0.5)
    
    # 绘制旋转方向
    t = np.linspace(0, 2*np.pi, 100)
    circle_x = np.cos(t)
    circle_y = np.sin(t)
    circle_z = np.zeros_like(t)
    ax6.plot(circle_x, circle_y, circle_z, 'k-', alpha=0.5)
    
    # 绘制旋转方向箭头
    arrow_angle = angle * 2
    arrow_start = 0.2
    arrow_end = 0.8
    arrow_x_start = arrow_start * np.cos(arrow_angle)
    arrow_y_start = arrow_start * np.sin(arrow_angle)
    arrow_x_end = arrow_end * np.cos(arrow_angle)
    arrow_y_end = arrow_end * np.sin(arrow_angle)
    
    ax6.quiver(arrow_x_start, arrow_y_start, 0, 
               arrow_x_end-arrow_x_start, arrow_y_end-arrow_y_start, 0,
               color='orange', arrow_length_ratio=0.2, linewidth=2)
    
    # 添加旋转方向标签
    ax6.text(1, 1, 0, '逆时针为正', fontsize=10, color='orange', ha='center')
    ax6.text(0, 0, 1.3, '从轴正方向看', fontsize=9, ha='center')
    ax6.text(0, 0, 1.1, '逆时针为正方向', fontsize=8, ha='center', color='orange')
    
    return []

# 创建动画
ani = FuncAnimation(fig, update, frames=np.arange(0, 63), interval=50)

# 调整布局
plt.tight_layout()

# 显示动画
plt.show()

# 如果需要保存为gif文件，可以取消下面的注释
# ani.save('3d_coordinate_system_win.gif', writer='pillow', fps=20)