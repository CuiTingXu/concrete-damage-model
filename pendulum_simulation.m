function pendulum_simulation()
% 单摆运动数值分析与动态仿真
% 使用四阶龙格-库塔法求解单摆微分方程
% 包含多种可视化：相图、时间序列、能量分析、Poincare截面等
% 比较不同数值方法的精度和稳定性

% 参数设置
g = 9.8;        % 重力加速度 (m/s^2)
L = 1.0;        % 摆长 (m)
omega0 = sqrt(g/L);  % 固有频率

% 比较不同数值方法
fprintf('单摆数值分析与动态仿真\n');
fprintf('比较不同数值方法的性能...\n');

% 初始条件
theta0 = pi/3;   % 初始角度 (弧度)
omega0_init = 0; % 初始角速度 (弧度/秒)

% 时间设置
t_start = 0;
t_end = 10;
dt = 0.01;      % 时间步长
t = t_start:dt:t_end;

% 使用多种数值方法求解单摆方程
% 单摆方程: d²θ/dt² = -(g/L)*sin(θ)
% 转换为一阶方程组: dθ/dt = ω, dω/dt = -(g/L)*sin(θ)

% 四阶龙格-库塔法
[theta_rk4, omega_rk4] = runge_kutta_pendulum(t, theta0, omega0_init, g, L);

% 欧拉法（用于比较）
[theta_euler, omega_euler] = euler_method_pendulum(t, theta0, omega0_init, g, L);

% 改进欧拉法（用于比较）
[theta_ieuler, omega_ieuler] = improved_euler_method_pendulum(t, theta0, omega0_init, g, L);

% 绘制结果
figure('Position', [100, 100, 1400, 1000]);

% 子图1：不同数值方法的角度随时间变化比较
subplot(3,3,1);
plot(t, theta_rk4, 'Color', [0, 0.4470, 0.7410], 'LineWidth', 2, 'DisplayName', '四阶龙格-库塔法');
hold on;
plot(t, theta_euler, 'Color', [0.8500, 0.3250, 0.0980], 'LineWidth', 1.5, 'LineStyle', '--', 'DisplayName', '欧拉法');
plot(t, theta_ieuler, 'Color', [0.9290, 0.6940, 0.1250], 'LineWidth', 1.5, 'LineStyle', '-.', 'DisplayName', '改进欧拉法');
title('不同数值方法：角度随时间变化', 'FontSize', 10, 'FontWeight', 'bold');
xlabel('时间 (s)', 'FontSize', 8);
ylabel('角度 (rad)', 'FontSize', 8);
legend('四阶龙格-库塔法', '欧拉法', '改进欧拉法', 'Location', 'best', 'FontSize', 6);
grid on; grid minor;
set(gca, 'FontSize', 7);

% 子图2：不同数值方法的角速度随时间变化比较
subplot(3,3,2);
plot(t, omega_rk4, 'Color', [0, 0.4470, 0.7410], 'LineWidth', 2, 'DisplayName', '四阶龙格-库塔法');
hold on;
plot(t, omega_euler, 'Color', [0.8500, 0.3250, 0.0980], 'LineWidth', 1.5, 'LineStyle', '--', 'DisplayName', '欧拉法');
plot(t, omega_ieuler, 'Color', [0.9290, 0.6940, 0.1250], 'LineWidth', 1.5, 'LineStyle', '-.', 'DisplayName', '改进欧拉法');
title('不同数值方法：角速度随时间变化', 'FontSize', 10, 'FontWeight', 'bold');
xlabel('时间 (s)', 'FontSize', 8);
ylabel('角速度 (rad/s)', 'FontSize', 8);
legend('四阶龙格-库塔法', '欧拉法', '改进欧拉法', 'Location', 'best', 'FontSize', 6);
grid on; grid minor;
set(gca, 'FontSize', 7);

% 子图3：不同数值方法的相图比较
subplot(3,3,3);
plot(theta_rk4, omega_rk4, 'Color', [0, 0.4470, 0.7410], 'LineWidth', 2, 'DisplayName', '四阶龙格-库塔法');
hold on;
plot(theta_euler, omega_euler, 'Color', [0.8500, 0.3250, 0.0980], 'LineWidth', 1.5, 'LineStyle', '--', 'DisplayName', '欧拉法');
plot(theta_ieuler, omega_ieuler, 'Color', [0.9290, 0.6940, 0.1250], 'LineWidth', 1.5, 'LineStyle', '-.', 'DisplayName', '改进欧拉法');
title('不同数值方法：相图比较', 'FontSize', 10, 'FontWeight', 'bold');
xlabel('角度 (rad)', 'FontSize', 8);
ylabel('角速度 (rad/s)', 'FontSize', 8);
legend('四阶龙格-库塔法', '欧拉法', '改进欧拉法', 'Location', 'best', 'FontSize', 6);
grid on; grid minor;
axis equal;
set(gca, 'FontSize', 7);

% 子图4：四阶龙格-库塔法的能量变化
kinetic_energy_rk4 = 0.5 * omega_rk4.^2;
potential_energy_rk4 = g/L * (1 - cos(theta_rk4));
total_energy_rk4 = kinetic_energy_rk4 + potential_energy_rk4;
subplot(3,3,4);
plot(t, kinetic_energy_rk4, 'Color', [0.3010, 0.7450, 0.9330], 'LineWidth', 2, 'DisplayName', '动能');
hold on;
plot(t, potential_energy_rk4, 'Color', [0.6350, 0.0780, 0.1840], 'LineWidth', 2, 'DisplayName', '势能');
plot(t, total_energy_rk4, 'Color', [0.4940, 0.1840, 0.5560], 'LineWidth', 2, 'LineStyle', '--', 'DisplayName', '总能量');
title('RK4方法：能量变化', 'FontSize', 10, 'FontWeight', 'bold');
xlabel('时间 (s)', 'FontSize', 8);
ylabel('能量', 'FontSize', 8);
legend('动能', '势能', '总能量', 'Location', 'best', 'FontSize', 6);
grid on; grid minor;
set(gca, 'FontSize', 7);

% 子图5：摆的位置序列（RK4方法）
subplot(3,3,5);
plot_pendulum_positions(theta_rk4(1:50:500), L);
title('单摆位置序列', 'FontSize', 10, 'FontWeight', 'bold');
set(gca, 'FontSize', 7);

% 子图6：不同初始角度的相图比较
subplot(3,3,6);
compare_phase_diagrams(g, L, t);
title('不同初始角度的相图比较', 'FontSize', 10, 'FontWeight', 'bold');
set(gca, 'FontSize', 7);

% 子图7：数值误差分析
subplot(3,3,7);
% 使用RK4作为参考解，比较Euler和改进Euler的误差
error_euler = abs(theta_rk4 - theta_euler);
error_ieuler = abs(theta_rk4 - theta_ieuler);
plot(t, error_euler, 'Color', [0.8500, 0.3250, 0.0980], 'LineWidth', 2, 'DisplayName', '欧拉法误差');
hold on;
plot(t, error_ieuler, 'Color', [0.9290, 0.6940, 0.1250], 'LineWidth', 2, 'DisplayName', '改进欧拉法误差');
title('数值误差分析', 'FontSize', 10, 'FontWeight', 'bold');
xlabel('时间 (s)', 'FontSize', 8);
ylabel('角度误差 (rad)', 'FontSize', 8);
legend('欧拉法误差', '改进欧拉法误差', 'Location', 'best', 'FontSize', 6);
grid on; grid minor;
set(gca, 'FontSize', 7);

% 子图8：相空间密度图
subplot(3,3,8);
scatter(theta_rk4(1:10:end), omega_rk4(1:10:end), 30, omega_rk4(1:10:end), 'filled', 'MarkerFaceAlpha', 0.7, 'MarkerEdgeColor', 'none');
colormap(jet);
title('相空间轨迹密度', 'FontSize', 10, 'FontWeight', 'bold');
xlabel('角度 (rad)', 'FontSize', 8);
ylabel('角速度 (rad/s)', 'FontSize', 8);
grid on;
set(gca, 'FontSize', 7);

% 子图9：周期性分析
subplot(3,3,9);
% 分析角速度零点以确定周期
zero_crossings = find(diff(sign(omega_rk4)) ~= 0);
periods = diff(t(zero_crossings(1:2:end)));
if ~isempty(periods)
    bar(1:length(periods), periods, 'FaceColor', [0.4660, 0.6740, 0.1880], 'EdgeColor', [0.2, 0.2, 0.2]);
else
    plot(1, mean([t]), 'o', 'MarkerSize', 10, 'MarkerFaceColor', [0.8500, 0.3250, 0.0980], 'MarkerEdgeColor', 'k');
end
title('周期分析', 'FontSize', 10, 'FontWeight', 'bold');
xlabel('周期序号', 'FontSize', 8);
ylabel('周期 (s)', 'FontSize', 8);
grid on; grid minor;
set(gca, 'FontSize', 7);

% 显示结果统计
fprintf('单摆仿真完成！\n');
fprintf('仿真时间: %.2f 秒\n', t_end);
fprintf('时间步长: %.3f 秒\n', dt);
fprintf('总步数: %d\n', length(t));

% 单独保存每个子图
save_individual_figures(t, theta_rk4, omega_rk4, theta_euler, omega_euler, theta_ieuler, omega_ieuler, g, L);

end

% 四阶龙格-库塔法求解单摆方程
function [theta, omega] = runge_kutta_pendulum(t, theta0, omega0, g, L)
    n = length(t);
    theta = zeros(1, n);
    omega = zeros(1, n);
    
    theta(1) = theta0;
    omega(1) = omega0;
    
    for i = 1:n-1
        dt = t(i+1) - t(i);
        
        % 计算k值 (四阶龙格-库塔法)
        k1_theta = omega(i);
        k1_omega = -(g/L) * sin(theta(i));
        
        k2_theta = omega(i) + 0.5*dt*k1_omega;
        k2_omega = -(g/L) * sin(theta(i) + 0.5*dt*k1_theta);
        
        k3_theta = omega(i) + 0.5*dt*k2_omega;
        k3_omega = -(g/L) * sin(theta(i) + 0.5*dt*k2_theta);
        
        k4_theta = omega(i) + dt*k3_omega;
        k4_omega = -(g/L) * sin(theta(i) + dt*k3_theta);
        
        % 更新值
        theta(i+1) = theta(i) + (dt/6) * (k1_theta + 2*k2_theta + 2*k3_theta + k4_theta);
        omega(i+1) = omega(i) + (dt/6) * (k1_omega + 2*k2_omega + 2*k3_omega + k4_omega);
    end
end

% 欧拉法求解单摆方程
function [theta, omega] = euler_method_pendulum(t, theta0, omega0, g, L)
    n = length(t);
    theta = zeros(1, n);
    omega = zeros(1, n);
    
    theta(1) = theta0;
    omega(1) = omega0;
    
    for i = 1:n-1
        dt = t(i+1) - t(i);
        
        % 欧拉法更新
        dtheta = omega(i);
        domega = -(g/L) * sin(theta(i));
        
        theta(i+1) = theta(i) + dt * dtheta;
        omega(i+1) = omega(i) + dt * domega;
    end
end

% 改进欧拉法求解单摆方程
function [theta, omega] = improved_euler_method_pendulum(t, theta0, omega0, g, L)
    n = length(t);
    theta = zeros(1, n);
    omega = zeros(1, n);
    
    theta(1) = theta0;
    omega(1) = omega0;
    
    for i = 1:n-1
        dt = t(i+1) - t(i);
        
        % 预测步
        theta_pred = theta(i) + dt * omega(i);
        omega_pred = omega(i) + dt * (-(g/L) * sin(theta(i)));
        
        % 校正步
        theta(i+1) = theta(i) + dt/2 * (omega(i) + omega_pred);
        omega(i+1) = omega(i) + dt/2 * (-(g/L) * sin(theta(i)) - (g/L) * sin(theta_pred));
    end
end

% 绘制摆的位置
function plot_pendulum_positions(theta_vals, L)
    hold on;
    for i = 1:length(theta_vals)
        x = L * sin(theta_vals(i));
        y = -L * cos(theta_vals(i));
        plot([0, x], [0, y], 'Color', [0.4940, 0.1840, 0.5560], 'LineWidth', 2);  % 摆线
        plot(x, y, 'o', 'MarkerSize', 8, 'MarkerFaceColor', [0.8500, 0.3250, 0.0980], 'MarkerEdgeColor', [0.4940, 0.1840, 0.5560]);  % 摆球
    end
    axis equal;
    xlim([-L*1.2, L*1.2]);
    ylim([-L*1.2, L*0.2]);
    title('单摆位置序列', 'FontSize', 10, 'FontWeight', 'bold');
    xlabel('x (m)', 'FontSize', 8);
    ylabel('y (m)', 'FontSize', 8);
    grid on;
    set(gca, 'FontSize', 7);
    hold off;
end

% 不同初始角度的相图比较
function compare_phase_diagrams(g, L, t)
    initial_angles = [pi/6, pi/3, pi/2, 2*pi/3];
    colors = [0.8500, 0.3250, 0.0980; 0.9290, 0.6940, 0.1250; 0.4940, 0.1840, 0.5560; 0.4660, 0.6740, 0.1880];
    
    hold on;
    for i = 1:length(initial_angles)
        [theta, omega] = runge_kutta_pendulum(t, initial_angles(i), 0, g, L);
        plot(theta, omega, 'Color', colors(i,:), 'LineWidth', 2, 'DisplayName', sprintf('θ₀=%.2f', initial_angles(i)));
    end
    title('不同初始角度的相图比较', 'FontSize', 10, 'FontWeight', 'bold');
    xlabel('角度 (rad)', 'FontSize', 8);
    ylabel('角速度 (rad/s)', 'FontSize', 8);
    legend('Location', 'best', 'FontSize', 6);
    grid on; grid minor;
    axis equal;
    set(gca, 'FontSize', 7);
    hold off;
end

% 保存单独的图形
function save_individual_figures(t, theta_rk4, omega_rk4, theta_euler, omega_euler, theta_ieuler, omega_ieuler, g, L)
    % 计算能量
    kinetic_energy_rk4 = 0.5 * omega_rk4.^2;
    potential_energy_rk4 = g/L * (1 - cos(theta_rk4));
    total_energy_rk4 = kinetic_energy_rk4 + potential_energy_rk4;
    
    % 计算误差
    error_euler = abs(theta_rk4 - theta_euler);
    error_ieuler = abs(theta_rk4 - theta_ieuler);
    
    % 分析周期
    zero_crossings = find(diff(sign(omega_rk4)) ~= 0);
    periods = diff(t(zero_crossings(1:2:end)));
    
    % 图1：不同数值方法的角度随时间变化比较
    figure('Position', [100, 100, 800, 600]);
    plot(t, theta_rk4, 'Color', [0, 0.4470, 0.7410], 'LineWidth', 2, 'DisplayName', '四阶龙格-库塔法');
    hold on;
    plot(t, theta_euler, 'Color', [0.8500, 0.3250, 0.0980], 'LineWidth', 1.5, 'LineStyle', '--', 'DisplayName', '欧拉法');
    plot(t, theta_ieuler, 'Color', [0.9290, 0.6940, 0.1250], 'LineWidth', 1.5, 'LineStyle', '-.', 'DisplayName', '改进欧拉法');
    title('不同数值方法：角度随时间变化', 'FontSize', 14, 'FontWeight', 'bold');
    xlabel('时间 (s)', 'FontSize', 12);
    ylabel('角度 (rad)', 'FontSize', 12);
    legend('四阶龙格-库塔法', '欧拉法', '改进欧拉法', 'Location', 'best', 'FontSize', 10);
    grid on; grid minor;
    set(gca, 'FontSize', 10);
    saveas(gcf, 'figure1_angle_vs_time.png');
    
    % 图2：不同数值方法的角速度随时间变化比较
    figure('Position', [100, 100, 800, 600]);
    plot(t, omega_rk4, 'Color', [0, 0.4470, 0.7410], 'LineWidth', 2, 'DisplayName', '四阶龙格-库塔法');
    hold on;
    plot(t, omega_euler, 'Color', [0.8500, 0.3250, 0.0980], 'LineWidth', 1.5, 'LineStyle', '--', 'DisplayName', '欧拉法');
    plot(t, omega_ieuler, 'Color', [0.9290, 0.6940, 0.1250], 'LineWidth', 1.5, 'LineStyle', '-.', 'DisplayName', '改进欧拉法');
    title('不同数值方法：角速度随时间变化', 'FontSize', 14, 'FontWeight', 'bold');
    xlabel('时间 (s)', 'FontSize', 12);
    ylabel('角速度 (rad/s)', 'FontSize', 12);
    legend('四阶龙格-库塔法', '欧拉法', '改进欧拉法', 'Location', 'best', 'FontSize', 10);
    grid on; grid minor;
    set(gca, 'FontSize', 10);
    saveas(gcf, 'figure2_omega_vs_time.png');
    
    % 图3：不同数值方法的相图比较
    figure('Position', [100, 100, 800, 600]);
    plot(theta_rk4, omega_rk4, 'Color', [0, 0.4470, 0.7410], 'LineWidth', 2, 'DisplayName', '四阶龙格-库塔法');
    hold on;
    plot(theta_euler, omega_euler, 'Color', [0.8500, 0.3250, 0.0980], 'LineWidth', 1.5, 'LineStyle', '--', 'DisplayName', '欧拉法');
    plot(theta_ieuler, omega_ieuler, 'Color', [0.9290, 0.6940, 0.1250], 'LineWidth', 1.5, 'LineStyle', '-.', 'DisplayName', '改进欧拉法');
    title('不同数值方法：相图比较', 'FontSize', 14, 'FontWeight', 'bold');
    xlabel('角度 (rad)', 'FontSize', 12);
    ylabel('角速度 (rad/s)', 'FontSize', 12);
    legend('四阶龙格-库塔法', '欧拉法', '改进欧拉法', 'Location', 'best', 'FontSize', 10);
    grid on; grid minor;
    axis equal;
    set(gca, 'FontSize', 10);
    saveas(gcf, 'figure3_phase_diagrams.png');
    
    % 图4：RK4方法的能量变化
    figure('Position', [100, 100, 800, 600]);
    plot(t, kinetic_energy_rk4, 'Color', [0.3010, 0.7450, 0.9330], 'LineWidth', 2, 'DisplayName', '动能');
    hold on;
    plot(t, potential_energy_rk4, 'Color', [0.6350, 0.0780, 0.1840], 'LineWidth', 2, 'DisplayName', '势能');
    plot(t, total_energy_rk4, 'Color', [0.4940, 0.1840, 0.5560], 'LineWidth', 2, 'LineStyle', '--', 'DisplayName', '总能量');
    title('RK4方法：能量变化', 'FontSize', 14, 'FontWeight', 'bold');
    xlabel('时间 (s)', 'FontSize', 12);
    ylabel('能量', 'FontSize', 12);
    legend('动能', '势能', '总能量', 'Location', 'best', 'FontSize', 10);
    grid on; grid minor;
    set(gca, 'FontSize', 10);
    saveas(gcf, 'figure4_energy_analysis.png');
    
    % 图5：摆的位置序列（RK4方法）
    figure('Position', [100, 100, 800, 600]);
    plot_pendulum_positions_ind(theta_rk4(1:50:500), L);
    saveas(gcf, 'figure5_pendulum_positions.png');
    
    % 图6：不同初始角度的相图比较
    figure('Position', [100, 100, 800, 600]);
    compare_phase_diagrams(g, L, t);
    title('不同初始角度的相图比较', 'FontSize', 14, 'FontWeight', 'bold');
    xlabel('角度 (rad)', 'FontSize', 12);
    ylabel('角速度 (rad/s)', 'FontSize', 12);
    set(gca, 'FontSize', 10);
    saveas(gcf, 'figure6_different_initial_angles.png');
    
    % 图7：数值误差分析
    figure('Position', [100, 100, 800, 600]);
    plot(t, error_euler, 'Color', [0.8500, 0.3250, 0.0980], 'LineWidth', 2, 'DisplayName', '欧拉法误差');
    hold on;
    plot(t, error_ieuler, 'Color', [0.9290, 0.6940, 0.1250], 'LineWidth', 2, 'DisplayName', '改进欧拉法误差');
    title('数值误差分析', 'FontSize', 14, 'FontWeight', 'bold');
    xlabel('时间 (s)', 'FontSize', 12);
    ylabel('角度误差 (rad)', 'FontSize', 12);
    legend('欧拉法误差', '改进欧拉法误差', 'Location', 'best', 'FontSize', 10);
    grid on; grid minor;
    set(gca, 'FontSize', 10);
    saveas(gcf, 'figure7_error_analysis.png');
    
    % 图8：相空间轨迹密度
    figure('Position', [100, 100, 800, 600]);
    scatter(theta_rk4(1:10:end), omega_rk4(1:10:end), 30, omega_rk4(1:10:end), 'filled', 'MarkerFaceAlpha', 0.7, 'MarkerEdgeColor', 'none');
    colormap(jet);
    colorbar;
    title('相空间轨迹密度', 'FontSize', 14, 'FontWeight', 'bold');
    xlabel('角度 (rad)', 'FontSize', 12);
    ylabel('角速度 (rad/s)', 'FontSize', 12);
    grid on;
    set(gca, 'FontSize', 10);
    saveas(gcf, 'figure8_phase_space_density.png');
    
    % 图9：周期性分析
    figure('Position', [100, 100, 800, 600]);
    if ~isempty(periods)
        bar(1:length(periods), periods, 'FaceColor', [0.4660, 0.6740, 0.1880], 'EdgeColor', [0.2, 0.2, 0.2]);
        title('周期分析', 'FontSize', 14, 'FontWeight', 'bold');
    else
        plot(1, mean([t]), 'o', 'MarkerSize', 10, 'MarkerFaceColor', [0.8500, 0.3250, 0.0980], 'MarkerEdgeColor', 'k');
        title('未检测到周期性（单摆非周期运动）', 'FontSize', 14, 'FontWeight', 'bold');
    end
    xlabel('周期序号', 'FontSize', 12);
    ylabel('周期 (s)', 'FontSize', 12);
    grid on; grid minor;
    set(gca, 'FontSize', 10);
    saveas(gcf, 'figure9_periodicity_analysis.png');
    
    fprintf('已保存9个单独的图形文件\n');
end

% 为单独图形绘制摆的位置序列
function plot_pendulum_positions_ind(theta_vals, L)
    figure('Position', [100, 100, 800, 600]);
    hold on;
    for i = 1:length(theta_vals)
        x = L * sin(theta_vals(i));
        y = -L * cos(theta_vals(i));
        plot([0, x], [0, y], 'Color', [0.4940, 0.1840, 0.5560], 'LineWidth', 2);  % 摆线
        plot(x, y, 'o', 'MarkerSize', 8, 'MarkerFaceColor', [0.8500, 0.3250, 0.0980], 'MarkerEdgeColor', [0.4940, 0.1840, 0.5560]);  % 摆球
    end
    axis equal;
    xlim([-L*1.2, L*1.2]);
    ylim([-L*1.2, L*0.2]);
    title('单摆位置序列', 'FontSize', 14, 'FontWeight', 'bold');
    xlabel('x (m)', 'FontSize', 12);
    ylabel('y (m)', 'FontSize', 12);
    grid on;
    set(gca, 'FontSize', 10);
    hold off;
end