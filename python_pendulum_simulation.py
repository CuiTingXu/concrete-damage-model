import numpy as np
import matplotlib.pyplot as plt
from matplotlib import rcParams

# 设置中文字体支持
rcParams['font.sans-serif'] = ['SimHei', 'Arial Unicode MS', 'DejaVu Sans']
rcParams['axes.unicode_minus'] = False

def runge_kutta_pendulum(t, theta0, omega0, g, L):
    """
    使用四阶龙格-库塔法求解单摆方程
    """
    n = len(t)
    theta = np.zeros(n)
    omega = np.zeros(n)
    
    theta[0] = theta0
    omega[0] = omega0
    
    for i in range(n-1):
        dt = t[i+1] - t[i]
        
        # 计算k值 (四阶龙格-库塔法)
        k1_theta = omega[i]
        k1_omega = -(g/L) * np.sin(theta[i])
        
        k2_theta = omega[i] + 0.5*dt*k1_omega
        k2_omega = -(g/L) * np.sin(theta[i] + 0.5*dt*k1_theta)
        
        k3_theta = omega[i] + 0.5*dt*k2_omega
        k3_omega = -(g/L) * np.sin(theta[i] + 0.5*dt*k2_theta)
        
        k4_theta = omega[i] + dt*k3_omega
        k4_omega = -(g/L) * np.sin(theta[i] + dt*k3_theta)
        
        # 更新值
        theta[i+1] = theta[i] + (dt/6) * (k1_theta + 2*k2_theta + 2*k3_theta + k4_theta)
        omega[i+1] = omega[i] + (dt/6) * (k1_omega + 2*k2_omega + 2*k3_omega + k4_omega)
    
    return theta, omega

def euler_method_pendulum(t, theta0, omega0, g, L):
    """
    使用欧拉法求解单摆方程
    """
    n = len(t)
    theta = np.zeros(n)
    omega = np.zeros(n)
    
    theta[0] = theta0
    omega[0] = omega0
    
    for i in range(n-1):
        dt = t[i+1] - t[i]
        
        # 欧拉法更新
        dtheta = omega[i]
        domega = -(g/L) * np.sin(theta[i])
        
        theta[i+1] = theta[i] + dt * dtheta
        omega[i+1] = omega[i] + dt * domega
    
    return theta, omega

def improved_euler_method_pendulum(t, theta0, omega0, g, L):
    """
    使用改进欧拉法求解单摆方程
    """
    n = len(t)
    theta = np.zeros(n)
    omega = np.zeros(n)
    
    theta[0] = theta0
    omega[0] = omega0
    
    for i in range(n-1):
        dt = t[i+1] - t[i]
        
        # 预测步
        theta_pred = theta[i] + dt * omega[i]
        omega_pred = omega[i] + dt * (-(g/L) * np.sin(theta[i]))
        
        # 校正步
        theta[i+1] = theta[i] + dt/2 * (omega[i] + omega_pred)
        omega[i+1] = omega[i] + dt/2 * (-(g/L) * np.sin(theta[i]) - (g/L) * np.sin(theta_pred))
    
    return theta, omega

def plot_pendulum_positions(theta_vals, L):
    """
    绘制摆的位置序列
    """
    fig, ax = plt.subplots(figsize=(10, 8))
    for i in range(len(theta_vals)):
        x = L * np.sin(theta_vals[i])
        y = -L * np.cos(theta_vals[i])
        ax.plot([0, x], [0, y], 'o-', color='#4A90E2', linewidth=2, markersize=6)  # 摆线和摆球
    
    ax.set_xlim([-L*1.2, L*1.2])
    ax.set_ylim([-L*1.2, L*0.2])
    ax.set_title('单摆位置序列', fontsize=14, fontweight='bold')
    ax.set_xlabel('x (m)', fontsize=12)
    ax.set_ylabel('y (m)', fontsize=12)
    ax.grid(True, linestyle='--', alpha=0.6)
    ax.set_aspect('equal')
    plt.tight_layout()
    plt.savefig('python_figure5_pendulum_positions.png', dpi=300, bbox_inches='tight')
    plt.show()

def compare_phase_diagrams(g, L, t):
    """
    比较不同初始角度的相图
    """
    initial_angles = [np.pi/6, np.pi/3, np.pi/2, 2*np.pi/3]
    colors = ['#FF6B35', '#F7931E', '#00A1CB', '#006E90']
    
    fig, ax = plt.subplots(figsize=(10, 8))
    
    for i, theta0 in enumerate(initial_angles):
        theta, omega = runge_kutta_pendulum(t, theta0, 0, g, L)
        ax.plot(theta, omega, color=colors[i], linewidth=2, label=f'θ₀={theta0:.2f} rad')
    
    ax.set_title('不同初始角度的相图比较', fontsize=14, fontweight='bold')
    ax.set_xlabel('角度 (rad)', fontsize=12)
    ax.set_ylabel('角速度 (rad/s)', fontsize=12)
    ax.legend(fontsize=10)
    ax.grid(True, linestyle='--', alpha=0.6)
    ax.set_aspect('equal', adjustable='box')
    plt.tight_layout()
    plt.savefig('python_figure6_different_initial_angles.png', dpi=300, bbox_inches='tight')
    plt.show()

def main():
    print("单摆数值分析与动态仿真 (Python版)")
    print("比较不同数值方法的性能...")
    
    # 参数设置
    g = 9.8  # 重力加速度 (m/s^2)
    L = 1.0  # 摆长 (m)
    
    # 初始条件
    theta0 = np.pi/3  # 初始角度 (弧度)
    omega0 = 0        # 初始角速度 (弧度/秒)
    
    # 时间设置
    t_start = 0
    t_end = 10
    dt = 0.01  # 时间步长
    t = np.arange(t_start, t_end, dt)
    
    # 使用多种数值方法求解单摆方程
    theta_rk4, omega_rk4 = runge_kutta_pendulum(t, theta0, omega0, g, L)
    theta_euler, omega_euler = euler_method_pendulum(t, theta0, omega0, g, L)
    theta_ieuler, omega_ieuler = improved_euler_method_pendulum(t, theta0, omega0, g, L)
    
    # 计算能量
    kinetic_energy_rk4 = 0.5 * omega_rk4**2
    potential_energy_rk4 = g/L * (1 - np.cos(theta_rk4))
    total_energy_rk4 = kinetic_energy_rk4 + potential_energy_rk4
    
    # 计算误差
    error_euler = np.abs(theta_rk4 - theta_euler)
    error_ieuler = np.abs(theta_rk4 - theta_ieuler)
    
    # 创建综合分析图
    fig, axes = plt.subplots(3, 3, figsize=(18, 15))
    fig.suptitle('单摆数值分析综合结果 (Python版)', fontsize=16, fontweight='bold')
    
    # 子图1：不同数值方法的角度随时间变化比较
    axes[0,0].plot(t, theta_rk4, color='#004C97', linewidth=2, label='四阶龙格-库塔法')
    axes[0,0].plot(t, theta_euler, color='#F05945', linewidth=1.5, linestyle='--', label='欧拉法')
    axes[0,0].plot(t, theta_ieuler, color='#9F2B68', linewidth=1.5, linestyle='-.', label='改进欧拉法')
    axes[0,0].set_title('不同数值方法：角度随时间变化', fontsize=12, fontweight='bold')
    axes[0,0].set_xlabel('时间 (s)')
    axes[0,0].set_ylabel('角度 (rad)')
    axes[0,0].legend(fontsize=9)
    axes[0,0].grid(True, linestyle='--', alpha=0.6)
    
    # 子图2：不同数值方法的角速度随时间变化比较
    axes[0,1].plot(t, omega_rk4, color='#004C97', linewidth=2, label='四阶龙格-库塔法')
    axes[0,1].plot(t, omega_euler, color='#F05945', linewidth=1.5, linestyle='--', label='欧拉法')
    axes[0,1].plot(t, omega_ieuler, color='#9F2B68', linewidth=1.5, linestyle='-.', label='改进欧拉法')
    axes[0,1].set_title('不同数值方法：角速度随时间变化', fontsize=12, fontweight='bold')
    axes[0,1].set_xlabel('时间 (s)')
    axes[0,1].set_ylabel('角速度 (rad/s)')
    axes[0,1].legend(fontsize=9)
    axes[0,1].grid(True, linestyle='--', alpha=0.6)
    
    # 子图3：不同数值方法的相图比较
    axes[0,2].plot(theta_rk4, omega_rk4, color='#004C97', linewidth=2, label='四阶龙格-库塔法')
    axes[0,2].plot(theta_euler, omega_euler, color='#F05945', linewidth=1.5, linestyle='--', label='欧拉法')
    axes[0,2].plot(theta_ieuler, omega_ieuler, color='#9F2B68', linewidth=1.5, linestyle='-.', label='改进欧拉法')
    axes[0,2].set_title('不同数值方法：相图比较', fontsize=12, fontweight='bold')
    axes[0,2].set_xlabel('角度 (rad)')
    axes[0,2].set_ylabel('角速度 (rad/s)')
    axes[0,2].legend(fontsize=9)
    axes[0,2].grid(True, linestyle='--', alpha=0.6)
    axes[0,2].set_aspect('equal', adjustable='box')
    
    # 子图4：RK4方法的能量变化
    axes[1,0].plot(t, kinetic_energy_rk4, color='#0074D9', linewidth=2, label='动能')
    axes[1,0].plot(t, potential_energy_rk4, color='#FF4136', linewidth=2, label='势能')
    axes[1,0].plot(t, total_energy_rk4, color='#B10DC9', linewidth=2, linestyle='--', label='总能量')
    axes[1,0].set_title('RK4方法：能量变化', fontsize=12, fontweight='bold')
    axes[1,0].set_xlabel('时间 (s)')
    axes[1,0].set_ylabel('能量')
    axes[1,0].legend(fontsize=9)
    axes[1,0].grid(True, linestyle='--', alpha=0.6)
    
    # 子图5：摆的位置序列（RK4方法）
    theta_subset = theta_rk4[::50]  # 每50个点取一个
    for i in range(len(theta_subset)):
        x = L * np.sin(theta_subset[i])
        y = -L * np.cos(theta_subset[i])
        axes[1,1].plot([0, x], [0, y], 'o-', color='#4A90E2', linewidth=1.5, markersize=4)
    axes[1,1].set_xlim([-L*1.2, L*1.2])
    axes[1,1].set_ylim([-L*1.2, L*0.2])
    axes[1,1].set_title('单摆位置序列', fontsize=12, fontweight='bold')
    axes[1,1].set_xlabel('x (m)')
    axes[1,1].set_ylabel('y (m)')
    axes[1,1].grid(True, linestyle='--', alpha=0.6)
    axes[1,1].set_aspect('equal', adjustable='box')
    
    # 子图6：不同初始角度的相图比较
    initial_angles = [np.pi/6, np.pi/3]
    colors = ['#FF6B35', '#00A1CB']
    for i, angle in enumerate(initial_angles):
        theta_temp, omega_temp = runge_kutta_pendulum(t, angle, 0, g, L)
        axes[1,2].plot(theta_temp, omega_temp, color=colors[i], linewidth=2, label=f'θ₀={angle:.2f}')
    axes[1,2].set_title('不同初始角度的相图比较', fontsize=12, fontweight='bold')
    axes[1,2].set_xlabel('角度 (rad)')
    axes[1,2].set_ylabel('角速度 (rad/s)')
    axes[1,2].legend(fontsize=9)
    axes[1,2].grid(True, linestyle='--', alpha=0.6)
    axes[1,2].set_aspect('equal', adjustable='box')
    
    # 子图7：数值误差分析
    axes[2,0].plot(t, error_euler, color='#F05945', linewidth=2, label='欧拉法误差')
    axes[2,0].plot(t, error_ieuler, color='#9F2B68', linewidth=2, label='改进欧拉法误差')
    axes[2,0].set_title('数值误差分析', fontsize=12, fontweight='bold')
    axes[2,0].set_xlabel('时间 (s)')
    axes[2,0].set_ylabel('角度误差 (rad)')
    axes[2,0].legend(fontsize=9)
    axes[2,0].grid(True, linestyle='--', alpha=0.6)
    
    # 子图8：相空间轨迹密度
    step = max(1, len(theta_rk4)//200)  # 限制点的数量
    im = axes[2,1].scatter(theta_rk4[::step], omega_rk4[::step], c=omega_rk4[::step], 
                          cmap='jet', s=10, alpha=0.6, edgecolors='none')
    axes[2,1].set_title('相空间轨迹密度', fontsize=12, fontweight='bold')
    axes[2,1].set_xlabel('角度 (rad)')
    axes[2,1].set_ylabel('角速度 (rad/s)')
    axes[2,1].grid(True, linestyle='--', alpha=0.6)
    plt.colorbar(im, ax=axes[2,1])
    
    # 子图9：周期性分析
    # 寻找角速度的零点以确定周期
    zero_crossings = np.where(np.diff(np.sign(omega_rk4)))[0]
    if len(zero_crossings) > 1:
        periods = np.diff(t[zero_crossings[::2]])  # 取每两个零点的间隔作为周期
        if len(periods) > 0:
            axes[2,2].bar(range(1, len(periods)+1), periods, color='#2ECC40', edgecolor='black', alpha=0.7)
            axes[2,2].set_title('周期分析', fontsize=12, fontweight='bold')
            axes[2,2].set_xlabel('周期序号')
            axes[2,2].set_ylabel('周期 (s)')
        else:
            axes[2,2].text(0.5, 0.5, '未检测到\n周期性', horizontalalignment='center', 
                           verticalalignment='center', transform=axes[2,2].transAxes, fontsize=12)
            axes[2,2].set_title('周期分析', fontsize=12, fontweight='bold')
    else:
        axes[2,2].text(0.5, 0.5, '未检测到\n周期性', horizontalalignment='center', 
                       verticalalignment='center', transform=axes[2,2].transAxes, fontsize=12)
        axes[2,2].set_title('周期分析', fontsize=12, fontweight='bold')
    
    axes[2,2].grid(True, linestyle='--', alpha=0.6)
    
    plt.tight_layout()
    plt.savefig('python_comprehensive_analysis.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    # 保存单独的图形
    # 图1：角度随时间变化
    plt.figure(figsize=(10, 6))
    plt.plot(t, theta_rk4, color='#004C97', linewidth=2, label='四阶龙格-库塔法')
    plt.plot(t, theta_euler, color='#F05945', linewidth=1.5, linestyle='--', label='欧拉法')
    plt.plot(t, theta_ieuler, color='#9F2B68', linewidth=1.5, linestyle='-.', label='改进欧拉法')
    plt.title('不同数值方法：角度随时间变化', fontsize=14, fontweight='bold')
    plt.xlabel('时间 (s)', fontsize=12)
    plt.ylabel('角度 (rad)', fontsize=12)
    plt.legend(fontsize=10)
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.tight_layout()
    plt.savefig('python_figure1_angle_vs_time.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    # 图2：角速度随时间变化
    plt.figure(figsize=(10, 6))
    plt.plot(t, omega_rk4, color='#004C97', linewidth=2, label='四阶龙格-库塔法')
    plt.plot(t, omega_euler, color='#F05945', linewidth=1.5, linestyle='--', label='欧拉法')
    plt.plot(t, omega_ieuler, color='#9F2B68', linewidth=1.5, linestyle='-.', label='改进欧拉法')
    plt.title('不同数值方法：角速度随时间变化', fontsize=14, fontweight='bold')
    plt.xlabel('时间 (s)', fontsize=12)
    plt.ylabel('角速度 (rad/s)', fontsize=12)
    plt.legend(fontsize=10)
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.tight_layout()
    plt.savefig('python_figure2_omega_vs_time.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    # 图3：相图比较
    plt.figure(figsize=(10, 8))
    plt.plot(theta_rk4, omega_rk4, color='#004C97', linewidth=2, label='四阶龙格-库塔法')
    plt.plot(theta_euler, omega_euler, color='#F05945', linewidth=1.5, linestyle='--', label='欧拉法')
    plt.plot(theta_ieuler, omega_ieuler, color='#9F2B68', linewidth=1.5, linestyle='-.', label='改进欧拉法')
    plt.title('不同数值方法：相图比较', fontsize=14, fontweight='bold')
    plt.xlabel('角度 (rad)', fontsize=12)
    plt.ylabel('角速度 (rad/s)', fontsize=12)
    plt.legend(fontsize=10)
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.axis('equal')
    plt.tight_layout()
    plt.savefig('python_figure3_phase_diagrams.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    # 图4：能量变化
    plt.figure(figsize=(10, 6))
    plt.plot(t, kinetic_energy_rk4, color='#0074D9', linewidth=2, label='动能')
    plt.plot(t, potential_energy_rk4, color='#FF4136', linewidth=2, label='势能')
    plt.plot(t, total_energy_rk4, color='#B10DC9', linewidth=2, linestyle='--', label='总能量')
    plt.title('RK4方法：能量变化', fontsize=14, fontweight='bold')
    plt.xlabel('时间 (s)', fontsize=12)
    plt.ylabel('能量', fontsize=12)
    plt.legend(fontsize=10)
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.tight_layout()
    plt.savefig('python_figure4_energy_analysis.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    # 图5：摆的位置序列
    plot_pendulum_positions(theta_rk4[::50], L)
    
    # 图6：不同初始角度的相图比较
    compare_phase_diagrams(g, L, t)
    
    # 图7：误差分析
    plt.figure(figsize=(10, 6))
    plt.plot(t, error_euler, color='#F05945', linewidth=2, label='欧拉法误差')
    plt.plot(t, error_ieuler, color='#9F2B68', linewidth=2, label='改进欧拉法误差')
    plt.title('数值误差分析', fontsize=14, fontweight='bold')
    plt.xlabel('时间 (s)', fontsize=12)
    plt.ylabel('角度误差 (rad)', fontsize=12)
    plt.legend(fontsize=10)
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.tight_layout()
    plt.savefig('python_figure7_error_analysis.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    # 图8：相空间密度
    plt.figure(figsize=(10, 8))
    step = max(1, len(theta_rk4)//500)
    im = plt.scatter(theta_rk4[::step], omega_rk4[::step], c=omega_rk4[::step], 
                     cmap='jet', s=20, alpha=0.6, edgecolors='none')
    plt.colorbar(im)
    plt.title('相空间轨迹密度', fontsize=14, fontweight='bold')
    plt.xlabel('角度 (rad)', fontsize=12)
    plt.ylabel('角速度 (rad/s)', fontsize=12)
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.tight_layout()
    plt.savefig('python_figure8_phase_space_density.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    # 图9：周期分析
    plt.figure(figsize=(10, 6))
    if len(zero_crossings) > 1:
        periods = np.diff(t[zero_crossings[::2]])
        if len(periods) > 0:
            plt.bar(range(1, len(periods)+1), periods, color='#2ECC40', edgecolor='black', alpha=0.7)
            plt.title('周期分析', fontsize=14, fontweight='bold')
            plt.xlabel('周期序号', fontsize=12)
            plt.ylabel('周期 (s)', fontsize=12)
        else:
            plt.text(0.5, 0.5, '未检测到周期性', horizontalalignment='center', 
                     verticalalignment='center', transform=plt.gca().transAxes, fontsize=14)
            plt.title('周期分析', fontsize=14, fontweight='bold')
    else:
        plt.text(0.5, 0.5, '未检测到周期性', horizontalalignment='center', 
                 verticalalignment='center', transform=plt.gca().transAxes, fontsize=14)
        plt.title('周期分析', fontsize=14, fontweight='bold')
    
    plt.grid(True, linestyle='--', alpha=0.6)
    plt.tight_layout()
    plt.savefig('python_figure9_periodicity_analysis.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    print("单摆仿真完成！")
    print(f"仿真时间: {t_end:.2f} 秒")
    print(f"时间步长: {dt:.3f} 秒")
    print(f"总步数: {len(t)}")
    print("已保存9个单独的图形文件")

if __name__ == "__main__":
    main()