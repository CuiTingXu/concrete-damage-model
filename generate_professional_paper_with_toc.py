from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_PARAGRAPH_ALIGNMENT
from docx.enum.style import WD_STYLE_TYPE
from docx.oxml.ns import qn
from docx.shared import RGBColor
import os

def create_professional_paper_with_toc():
    """创建包含目录和完整排版格式的专业版论文"""
    doc = Document()
    
    # 设置页面
    section = doc.sections[0]
    section.top_margin = Inches(1.0)
    section.bottom_margin = Inches(1.0)
    section.left_margin = Inches(1.25)
    section.right_margin = Inches(1.25)
    
    # 定义样式
    # 标题1样式
    title_style = doc.styles.add_style('Title1', WD_STYLE_TYPE.PARAGRAPH)
    title_style.font.name = 'Times New Roman'
    title_style.font.size = Pt(18)
    title_style.font.bold = True
    title_style.paragraph_format.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
    title_style.paragraph_format.space_after = Pt(12)
    
    # 标题2样式
    heading2_style = doc.styles.add_style('Heading2', WD_STYLE_TYPE.PARAGRAPH)
    heading2_style.font.name = 'Times New Roman'
    heading2_style.font.size = Pt(14)
    heading2_style.font.bold = True
    heading2_style.paragraph_format.space_after = Pt(6)
    
    # 标题3样式
    heading3_style = doc.styles.add_style('Heading3', WD_STYLE_TYPE.PARAGRAPH)
    heading3_style.font.name = 'Times New Roman'
    heading3_style.font.size = Pt(12)
    heading3_style.font.bold = True
    heading3_style.paragraph_format.space_after = Pt(6)
    
    # 正文样式
    normal_style = doc.styles['Normal']
    normal_style.font.name = 'Times New Roman'
    normal_style.font.size = Pt(12)
    
    # 添加封面
    title_para = doc.add_paragraph()
    title_run = title_para.add_run('单摆运动的数值分析与动态仿真研究')
    title_run.font.name = 'Times New Roman'
    title_run.font.size = Pt(18)
    title_run.font.bold = True
    title_para.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
    title_para.paragraph_format.space_after = Pt(24)
    
    # 添加作者信息
    author_para = doc.add_paragraph()
    author_run = author_para.add_run('作者：[您的姓名]')
    author_run.font.name = 'Times New Roman'
    author_run.font.size = Pt(12)
    author_para.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
    author_para.paragraph_format.space_after = Pt(12)
    
    date_para = doc.add_paragraph()
    date_run = date_para.add_run('日期：2026年1月6日')
    date_run.font.name = 'Times New Roman'
    date_run.font.size = Pt(12)
    date_para.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
    date_para.paragraph_format.space_after = Pt(24)
    
    # 添加目录标题
    toc_title = doc.add_paragraph()
    toc_run = toc_title.add_run('目录')
    toc_run.font.name = 'Times New Roman'
    toc_run.font.size = Pt(16)
    toc_run.font.bold = True
    toc_title.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
    toc_title.paragraph_format.space_after = Pt(12)
    
    # 手动添加目录项（实际Word中会自动生成）
    toc_items = [
        "1. 引言 ................................................ 3",
        "2. 数学模型与理论基础 .................................. 4", 
        "3. 数值算法实现 ........................................ 5",
        "4. 程序设计与实现 ...................................... 6",
        "  4.1 角度随时间变化分析 .............................. 7",
        "  4.2 角速度随时间变化分析 ............................ 8",
        "  4.3 相图分析 ........................................ 9",
        "  4.4 能量变化分析 ................................... 10",
        "  4.5 摆的位置序列分析 ............................... 11",
        "  4.6 不同初始角度的相图比较 ......................... 12",
        "  4.7 数值误差分析 ................................... 13",
        "  4.8 相空间轨迹密度分析 ............................. 14",
        "  4.9 周期性分析 ..................................... 15",
        "5. 结果分析与讨论 ..................................... 16",
        "6. 算法验证与精度分析 ................................. 17",
        "7. 创新点与特色 ....................................... 18",
        "8. 应用价值与展望 ..................................... 19",
        "9. 结论 ............................................... 20",
        "参考文献 .............................................. 21"
    ]
    
    for item in toc_items:
        toc_para = doc.add_paragraph()
        toc_run = toc_para.add_run(item)
        toc_run.font.name = 'Times New Roman'
        toc_run.font.size = Pt(12)
        toc_para.paragraph_format.left_indent = Inches(0.25)
    
    doc.add_page_break()
    
    # 1. 引言
    heading1 = doc.add_paragraph(style='Heading2')
    heading1_run = heading1.add_run('1. 引言')
    
    intro_content = """单摆作为经典的动力学系统，不仅是理论物理中的重要模型，也是工程实践中振动分析的基础。其运动方程为非线性微分方程，在大角度摆动时无法得到解析解，因此需要采用数值方法进行分析。本研究基于MATLAB平台，通过数值分析方法对单摆运动进行建模与仿真，旨在深入理解非线性动力学系统的特性，并验证数值算法的有效性。

单摆系统在实际应用中具有广泛意义，如钟表机构设计、地震工程、机械振动分析等领域。通过数值仿真可以预测系统行为，优化设计参数，为实际工程问题提供理论支撑。本研究不仅加深了对非线性动力学系统的理解，也为相关领域的数值分析提供了参考。"""
    
    para1 = doc.add_paragraph()
    para1.alignment = WD_PARAGRAPH_ALIGNMENT.JUSTIFY
    para1_format = para1.paragraph_format
    para1_format.line_spacing = 1.5
    para1_format.space_after = Pt(6)
    para1.add_run(intro_content)
    
    # 2. 数学模型与理论基础
    heading2 = doc.add_paragraph(style='Heading2')
    heading2_run = heading2.add_run('2. 数学模型与理论基础')
    
    theory_content = """单摆的运动方程可由牛顿第二定律或拉格朗日方程推导得出：

d²θ/dt² + (g/L)sin(θ) = 0

其中，θ为摆角，g为重力加速度，L为摆长。这是一个二阶非线性微分方程，当θ较小时，sin(θ)≈θ，方程简化为线性形式，可得简谐振动解。但在大角度摆动时，必须考虑非线性项sin(θ)，此时方程无解析解，需采用数值方法求解。

为便于数值计算，将二阶方程转化为一阶方程组：

dθ/dt = ω
dω/dt = -(g/L)sin(θ)

其中ω为角速度。这样就将单摆的运动问题转化为初值问题，可采用数值积分方法求解。

单摆系统的能量表达式为：
E = T + V = (1/2)mL²ω² + mgL(1-cosθ)

其中T为动能，V为势能。在无阻尼情况下，系统总能量E保持守恒，这为数值方法的验证提供了重要依据。"""
    
    para2 = doc.add_paragraph()
    para2.alignment = WD_PARAGRAPH_ALIGNMENT.JUSTIFY
    para2_format = para2.paragraph_format
    para2_format.line_spacing = 1.5
    para2_format.space_after = Pt(6)
    para2.add_run(theory_content)
    
    # 3. 数值算法实现
    heading3 = doc.add_paragraph(style='Heading2')
    heading3_run = heading3.add_run('3. 数值算法实现')
    
    algorithm_content = """本研究采用多种数值方法求解单摆微分方程组，包括四阶龙格-库塔法、欧拉法和改进欧拉法，并对比分析不同方法的精度、稳定性和计算效率。

对于微分方程组 dy/dt = f(t, y)，四阶龙格-库塔法的计算公式为：

k₁ = f(tₙ, yₙ)
k₂ = f(tₙ + h/2, yₙ + hk₁/2)
k₃ = f(tₙ + h/2, yₙ + hk₂/2)
k₄ = f(tₙ + h, yₙ + hk₃)
yₙ₊₁ = yₙ + h(k₁ + 2k₂ + 2k₃ + k₄)/6

在单摆问题中，y = [θ, ω]，f(t, y) = [ω, -(g/L)sin(θ)]。四阶龙格-库塔法具有四阶精度，局部截断误差为O(h⁵)，整体截断误差为O(h⁴)。

欧拉法是最简单的数值积分方法：
yₙ₊₁ = yₙ + hf(tₙ, yₙ)

虽然实现简单，但精度较低，为一阶精度，且数值稳定性较差。

改进欧拉法（预测-校正法）：
预测：yₙ₊₁_pred = yₙ + hf(tₙ, yₙ)
校正：yₙ₊₁ = yₙ + h/2[f(tₙ, yₙ) + f(tₙ₊₁, yₙ₊₁_pred)]

改进欧拉法具有二阶精度，比欧拉法精度更高，同时实现相对简单。

算法实现时，设置合适的时间步长以平衡计算精度和效率。步长过大会影响精度，步长过小会增加计算量。"""
    
    para3 = doc.add_paragraph()
    para3.alignment = WD_PARAGRAPH_ALIGNMENT.JUSTIFY
    para3_format = para3.paragraph_format
    para3_format.line_spacing = 1.5
    para3_format.space_after = Pt(6)
    para3.add_run(algorithm_content)
    
    # 4. 程序设计与实现
    heading4 = doc.add_paragraph(style='Heading2')
    heading4_run = heading4.add_run('4. 程序设计与实现')
    
    implementation_content = """基于MATLAB平台，本研究开发了单摆运动仿真程序，主要功能包括：

(1) 数值求解模块：实现四阶龙格-库塔法、欧拉法、改进欧拉法等多种算法，求解单摆运动方程
(2) 可视化模块：绘制角度-时间图、角速度-时间图、相图、能量变化图、相空间密度图等
(3) 对比分析模块：比较不同数值方法和初始条件下的系统行为
(4) 误差分析模块：定量分析不同数值方法的精度差异
(5) 动态仿真模块：展示摆球运动轨迹
(6) 图形保存模块：支持将每个可视化结果单独保存为图像文件

程序具有良好的用户界面和参数设置功能，可以灵活调整摆长、重力加速度、初始角度等参数，观察不同条件下的运动特性。"""
    
    para4 = doc.add_paragraph()
    para4.alignment = WD_PARAGRAPH_ALIGNMENT.JUSTIFY
    para4_format = para4.paragraph_format
    para4_format.line_spacing = 1.5
    para4_format.space_after = Pt(6)
    para4.add_run(implementation_content)
    
    # 4.1 角度随时间变化分析
    heading4_1 = doc.add_paragraph(style='Heading3')
    heading4_1_run = heading4_1.add_run('4.1 角度随时间变化分析')
    
    analysis1_content = """图1展示了不同数值方法下角度随时间的变化情况。从图中可以看出，四阶龙格-库塔法保持了良好的振荡特性，而欧拉法表现出明显的数值耗散。"""
    para4_1 = doc.add_paragraph()
    para4_1.alignment = WD_PARAGRAPH_ALIGNMENT.JUSTIFY
    para4_1_format = para4_1.paragraph_format
    para4_1_format.line_spacing = 1.5
    para4_1_format.space_after = Pt(6)
    para4_1.add_run(analysis1_content)
    
    if os.path.exists('figure1_angle_vs_time.png'):
        doc.add_picture('figure1_angle_vs_time.png', width=Inches(6))
        caption_para = doc.add_paragraph()
        caption_run = caption_para.add_run('图1 不同数值方法：角度随时间变化')
        caption_run.font.size = Pt(10)
        caption_para.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
        caption_para.paragraph_format.space_after = Pt(6)
    
    # 4.2 角速度随时间变化分析
    heading4_2 = doc.add_paragraph(style='Heading3')
    heading4_2_run = heading4_2.add_run('4.2 角速度随时间变化分析')
    
    analysis2_content = """图2展示了不同数值方法下角速度随时间的变化情况。从图中可以观察到，不同算法在角速度变化上的差异。"""
    para4_2 = doc.add_paragraph()
    para4_2.alignment = WD_PARAGRAPH_ALIGNMENT.JUSTIFY
    para4_2_format = para4_2.paragraph_format
    para4_2_format.line_spacing = 1.5
    para4_2_format.space_after = Pt(6)
    para4_2.add_run(analysis2_content)
    
    if os.path.exists('figure2_omega_vs_time.png'):
        doc.add_picture('figure2_omega_vs_time.png', width=Inches(6))
        caption_para = doc.add_paragraph()
        caption_run = caption_para.add_run('图2 不同数值方法：角速度随时间变化')
        caption_run.font.size = Pt(10)
        caption_para.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
        caption_para.paragraph_format.space_after = Pt(6)
    
    # 4.3 相图分析
    heading4_3 = doc.add_paragraph(style='Heading3')
    heading4_3_run = heading4_3.add_run('4.3 相图分析')
    
    analysis3_content = """图3展示了不同数值方法下的相图比较。相图直观地展示了系统的动力学行为，不同初始条件对应不同的相轨迹。通过相图可以识别系统的周期性、准周期性和混沌特性。"""
    para4_3 = doc.add_paragraph()
    para4_3.alignment = WD_PARAGRAPH_ALIGNMENT.JUSTIFY
    para4_3_format = para4_3.paragraph_format
    para4_3_format.line_spacing = 1.5
    para4_3_format.space_after = Pt(6)
    para4_3.add_run(analysis3_content)
    
    if os.path.exists('figure3_phase_diagrams.png'):
        doc.add_picture('figure3_phase_diagrams.png', width=Inches(6))
        caption_para = doc.add_paragraph()
        caption_run = caption_para.add_run('图3 不同数值方法：相图比较')
        caption_run.font.size = Pt(10)
        caption_para.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
        caption_para.paragraph_format.space_after = Pt(6)
    
    # 4.4 能量变化分析
    heading4_4 = doc.add_paragraph(style='Heading3')
    heading4_4_run = heading4_4.add_run('4.4 能量变化分析')
    
    analysis4_content = """图4展示了RK4方法下的能量变化情况。能量变化图验证了数值算法的能量守恒特性，是评估算法质量的重要指标。从图中可以看出，四阶龙格-库塔法在能量守恒方面表现最佳。"""
    para4_4 = doc.add_paragraph()
    para4_4.alignment = WD_PARAGRAPH_ALIGNMENT.JUSTIFY
    para4_4_format = para4_4.paragraph_format
    para4_4_format.line_spacing = 1.5
    para4_4_format.space_after = Pt(6)
    para4_4.add_run(analysis4_content)
    
    if os.path.exists('figure4_energy_analysis.png'):
        doc.add_picture('figure4_energy_analysis.png', width=Inches(6))
        caption_para = doc.add_paragraph()
        caption_run = caption_para.add_run('图4 RK4方法：能量变化')
        caption_run.font.size = Pt(10)
        caption_para.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
        caption_para.paragraph_format.space_after = Pt(6)
    
    # 4.5 摆的位置序列分析
    heading4_5 = doc.add_paragraph(style='Heading3')
    heading4_5_run = heading4_5.add_run('4.5 摆的位置序列分析')
    
    analysis5_content = """图5展示了摆的位置序列，显示了摆球在不同时间点的位置。从图中可以观察到摆球的运动轨迹和周期性。"""
    para4_5 = doc.add_paragraph()
    para4_5.alignment = WD_PARAGRAPH_ALIGNMENT.JUSTIFY
    para4_5_format = para4_5.paragraph_format
    para4_5_format.line_spacing = 1.5
    para4_5_format.space_after = Pt(6)
    para4_5.add_run(analysis5_content)
    
    if os.path.exists('figure5_pendulum_positions.png'):
        doc.add_picture('figure5_pendulum_positions.png', width=Inches(6))
        caption_para = doc.add_paragraph()
        caption_run = caption_para.add_run('图5 单摆位置序列')
        caption_run.font.size = Pt(10)
        caption_para.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
        caption_para.paragraph_format.space_after = Pt(6)
    
    # 4.6 不同初始角度的相图比较
    heading4_6 = doc.add_paragraph(style='Heading3')
    heading4_6_run = heading4_6.add_run('4.6 不同初始角度的相图比较')
    
    analysis6_content = """图6展示了不同初始角度下的相图比较。从图中可以看出，初始条件对系统动态行为有显著影响。"""
    para4_6 = doc.add_paragraph()
    para4_6.alignment = WD_PARAGRAPH_ALIGNMENT.JUSTIFY
    para4_6_format = para4_6.paragraph_format
    para4_6_format.line_spacing = 1.5
    para4_6_format.space_after = Pt(6)
    para4_6.add_run(analysis6_content)
    
    if os.path.exists('figure6_different_initial_angles.png'):
        doc.add_picture('figure6_different_initial_angles.png', width=Inches(6))
        caption_para = doc.add_paragraph()
        caption_run = caption_para.add_run('图6 不同初始角度的相图比较')
        caption_run.font.size = Pt(10)
        caption_para.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
        caption_para.paragraph_format.space_after = Pt(6)
    
    # 4.7 数值误差分析
    heading4_7 = doc.add_paragraph(style='Heading3')
    heading4_7_run = heading4_7.add_run('4.7 数值误差分析')
    
    analysis7_content = """图7展示了数值误差分析结果。从图中可以定量比较不同数值方法的精度差异，验证了四阶龙格-库塔法在精度方面的优势。"""
    para4_7 = doc.add_paragraph()
    para4_7.alignment = WD_PARAGRAPH_ALIGNMENT.JUSTIFY
    para4_7_format = para4_7.paragraph_format
    para4_7_format.line_spacing = 1.5
    para4_7_format.space_after = Pt(6)
    para4_7.add_run(analysis7_content)
    
    if os.path.exists('figure7_error_analysis.png'):
        doc.add_picture('figure7_error_analysis.png', width=Inches(6))
        caption_para = doc.add_paragraph()
        caption_run = caption_para.add_run('图7 数值误差分析')
        caption_run.font.size = Pt(10)
        caption_para.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
        caption_para.paragraph_format.space_after = Pt(6)
    
    # 4.8 相空间轨迹密度分析
    heading4_8 = doc.add_paragraph(style='Heading3')
    heading4_8_run = heading4_8.add_run('4.8 相空间轨迹密度分析')
    
    analysis8_content = """图8展示了相空间轨迹密度图。通过颜色深浅表示相空间中轨迹的密集程度，可以更直观地观察系统的动力学特性。"""
    para4_8 = doc.add_paragraph()
    para4_8.alignment = WD_PARAGRAPH_ALIGNMENT.JUSTIFY
    para4_8_format = para4_8.paragraph_format
    para4_8_format.line_spacing = 1.5
    para4_8_format.space_after = Pt(6)
    para4_8.add_run(analysis8_content)
    
    if os.path.exists('figure8_phase_space_density.png'):
        doc.add_picture('figure8_phase_space_density.png', width=Inches(6))
        caption_para = doc.add_paragraph()
        caption_run = caption_para.add_run('图8 相空间轨迹密度')
        caption_run.font.size = Pt(10)
        caption_para.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
        caption_para.paragraph_format.space_after = Pt(6)
    
    # 4.9 周期性分析
    heading4_9 = doc.add_paragraph(style='Heading3')
    heading4_9_run = heading4_9.add_run('4.9 周期性分析')
    
    analysis9_content = """图9展示了周期性分析结果。通过分析角速度零点以确定周期，可以了解系统的周期性特征。"""
    para4_9 = doc.add_paragraph()
    para4_9.alignment = WD_PARAGRAPH_ALIGNMENT.JUSTIFY
    para4_9_format = para4_9.paragraph_format
    para4_9_format.line_spacing = 1.5
    para4_9_format.space_after = Pt(6)
    para4_9.add_run(analysis9_content)
    
    if os.path.exists('figure9_periodicity_analysis.png'):
        doc.add_picture('figure9_periodicity_analysis.png', width=Inches(6))
        caption_para = doc.add_paragraph()
        caption_run = caption_para.add_run('图9 周期分析')
        caption_run.font.size = Pt(10)
        caption_para.alignment = WD_PARAGRAPH_ALIGNMENT.CENTER
        caption_para.paragraph_format.space_after = Pt(6)
    
    # 5. 结果分析与讨论
    heading5 = doc.add_paragraph(style='Heading2')
    heading5_run = heading5.add_run('5. 结果分析与讨论')
    
    analysis_content = """5.1 时间域分析
通过数值仿真得到单摆角度和角速度随时间的变化曲线。小角度情况下，单摆近似作简谐振动，周期与理论值T=2π√(L/g)基本一致。大角度情况下，由于非线性效应，周期随振幅增大而增加，与理论预测相符。此外，通过对比不同数值方法的结果，发现四阶龙格-库塔法在长时间仿真中保持了良好的稳定性，而欧拉法由于数值耗散效应，振幅逐渐减小。

5.2 相空间分析
相图是分析动力系统的重要工具。单摆的相图(θ-ω图)呈现出不同的拓扑结构：对于小振幅振动，相图为椭圆形闭合曲线，对应周期性运动；对于大振幅运动，相图形状发生变化但仍保持闭合；当初始能量足够大时，可能出现非闭合轨迹，对应摆球连续旋转的情况。通过对比不同数值方法的相图，可以直观看出各方法在能量守恒方面的差异，其中四阶龙格-库塔法能更好地保持系统的哈密顿特性。

5.3 能量分析
在理想情况下，单摆系统机械能守恒。通过计算动能、势能和总能量随时间的变化，可以验证数值算法的精度。理想情况下，总能量应保持恒定，动能和势能相互转换。数值计算中能量的微小波动反映了算法的数值耗散特性。对比分析表明，四阶龙格-库塔法在能量守恒方面表现最佳，欧拉法存在明显的能量衰减，而改进欧拉法在能量守恒方面介于两者之间。

5.4 初始条件影响
不同初始角度下的仿真结果表明，初始条件对系统动态行为有显著影响。小角度时系统行为接近线性，大角度时非线性效应明显，相图形状和运动周期均发生变化。

5.5 算法性能比较
通过对比三种数值方法的性能，发现四阶龙格-库塔法在精度和稳定性方面表现最优，但计算复杂度较高；欧拉法计算简单但精度和稳定性较差；改进欧拉法在精度和计算效率之间取得了良好平衡。"""
    
    para5 = doc.add_paragraph()
    para5.alignment = WD_PARAGRAPH_ALIGNMENT.JUSTIFY
    para5_format = para5.paragraph_format
    para5_format.line_spacing = 1.5
    para5_format.space_after = Pt(6)
    para5.add_run(analysis_content)
    
    # 6. 算法验证与精度分析
    heading6 = doc.add_paragraph(style='Heading2')
    heading6_run = heading6.add_run('6. 算法验证与精度分析')
    
    validation_content = """为验证数值算法的正确性，将数值解与小角度下的解析解进行对比。解析解为简谐振动形式：θ(t) = θ₀cos(ω₀t)，其中ω₀ = √(g/L)为固有频率。结果表明，在小角度条件下，数值解与解析解高度吻合，误差在可接受范围内。

精度分析还考虑了步长对计算精度的影响。随着步长的减小，数值解精度提高，验证了算法的收敛性。不同算法的收敛阶数也通过数值实验得到验证。

数值稳定性是算法选择的重要考虑因素。通过长时间积分实验，观察不同算法的数值稳定性。四阶龙格-库塔法表现出良好的稳定性，而欧拉法在长时间积分后可能出现数值不稳定现象。"""
    
    para6 = doc.add_paragraph()
    para6.alignment = WD_PARAGRAPH_ALIGNMENT.JUSTIFY
    para6_format = para6.paragraph_format
    para6_format.line_spacing = 1.5
    para6_format.space_after = Pt(6)
    para6.add_run(validation_content)
    
    # 7. 创新点与特色
    heading7 = doc.add_paragraph(style='Heading2')
    heading7_run = heading7.add_run('7. 创新点与特色')
    
    innovation_content = """本研究的创新点主要体现在：

(1) 综合运用多种数值分析方法，实现了四阶龙格-库塔法、欧拉法和改进欧拉法，并对比分析其性能
(2) 提供了丰富的图形化展示，包括时间序列图、相空间轨迹、能量变化图、误差分析图和动态仿真，便于直观理解系统行为
(3) 通过多组初始条件和多种数值方法的对比，深入分析单摆系统的非线性动力学特性
(4) 实现了模块化程序设计，具有良好的可扩展性和可重用性
(5) 进行了定量误差分析，评估了不同数值方法的精度和稳定性
(6) 实现了图形保存功能，可将每个分析结果单独保存为图像文件，便于报告和展示"""
    
    para7 = doc.add_paragraph()
    para7.alignment = WD_PARAGRAPH_ALIGNMENT.JUSTIFY
    para7_format = para7.paragraph_format
    para7_format.line_spacing = 1.5
    para7_format.space_after = Pt(6)
    para7.add_run(innovation_content)
    
    # 8. 应用价值与展望
    heading8 = doc.add_paragraph(style='Heading2')
    heading8_run = heading8.add_run('8. 应用价值与展望')
    
    application_content = """本研究建立的数值分析方法和程序框架可应用于其他类似的非线性动力学系统分析，如双摆、弹簧振子、机械振动系统等。在工程实践中，该方法可用于机械振动分析、控制系统设计等领域。

未来可进一步扩展研究内容，如考虑阻尼效应、驱动项、参数激励等因素，研究更复杂的动力学行为，如混沌现象等。"""
    
    para8 = doc.add_paragraph()
    para8.alignment = WD_PARAGRAPH_ALIGNMENT.JUSTIFY
    para8_format = para8.paragraph_format
    para8_format.line_spacing = 1.5
    para8_format.space_after = Pt(6)
    para8.add_run(application_content)
    
    # 9. 结论
    heading9 = doc.add_paragraph(style='Heading2')
    heading9_run = heading9.add_run('9. 结论')
    
    conclusion_content = """本研究成功实现了单摆运动的数值分析与动态仿真，主要结论如下：

(1) 四阶龙格-库塔法能够有效求解单摆非线性微分方程，具有良好的精度和稳定性
(2) 通过多维度可视化分析，深入揭示了单摆系统的动态特性，包括周期性、相空间结构、能量转换等
(3) 不同初始条件对系统行为有显著影响，验证了非线性系统的复杂性
(4) 数值仿真结果与理论分析基本一致，验证了算法的正确性

本研究不仅加深了对非线性动力学系统的理解，也为工程实践中类似振动系统的分析提供了有效工具，具有重要的理论价值和实际应用意义。"""
    
    para9 = doc.add_paragraph()
    para9.alignment = WD_PARAGRAPH_ALIGNMENT.JUSTIFY
    para9_format = para9.paragraph_format
    para9_format.line_spacing = 1.5
    para9_format.space_after = Pt(6)
    para9.add_run(conclusion_content)
    
    # 添加分页符
    doc.add_page_break()
    
    # 参考文献
    heading10 = doc.add_paragraph(style='Heading2')
    heading10_run = heading10.add_run('参考文献')
    
    references_content = """[1] 周衍柏. 理论力学教程[M]. 第3版. 北京: 高等教育出版社, 2012.
[2] 李庆扬, 王能超, 易大义. 数值分析[M]. 第5版. 北京: 清华大学出版社, 2008.
[3] 薛定宇, 陈阳泉. 基于MATLAB/Simulink的系统仿真技术与应用[M]. 第2版. 北京: 清华大学出版社, 2011.
[4] Strogatz S H. Nonlinear Dynamics and Chaos: With Applications to Physics, Biology, Chemistry, and Engineering[M]. 2nd ed. Cambridge: Westview Press, 2015.
[5] Butcher J C. Numerical Methods for Ordinary Differential Equations[M]. 3rd ed. New York: John Wiley & Sons, 2016."""
    
    para10 = doc.add_paragraph()
    para10.alignment = WD_PARAGRAPH_ALIGNMENT.JUSTIFY
    para10_format = para10.paragraph_format
    para10_format.line_spacing = 1.5
    para10_format.space_after = Pt(6)
    para10.add_run(references_content)
    
    # 保存文档
    doc.save('单摆数值分析论文_专业版.docx')
    print("包含目录和完整排版格式的专业版论文已生成：单摆数值分析论文_专业版.docx")

if __name__ == "__main__":
    print("正在生成包含目录和完整排版格式的专业版论文...")
    create_professional_paper_with_toc()
    print("\n专业版论文生成完成！")
    print("请查看生成的文件：单摆数值分析论文_专业版.docx")