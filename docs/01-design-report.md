# 5V 输入、20MHz 50Ω 正弦波分立晶体振荡器 —— 详细电路设计文档

> **项目规格**：+5.0V 直流单电源供电 | 20.000 MHz 正弦波输出 | 50Ω 射频同轴匹配（SMA）| 全分立三极管架构

---

## 1. 设计目标与实测仿真指标总览

本项目面向射频本振（LO）、时钟参考源及模拟实验教学场景，采用全分立通用三极管（`MMBT3904` / `2N3904`）实现一款**低功耗、高纯度、抗负载牵引的 20 MHz 50Ω 射频正弦波晶体振荡器**。

| 指标项 | 设计目标 | 仿真验证结果（[verify_oscillator.py](file:///home/ubuntu/cppro/zhendang/sim/verify_oscillator.py)） | 达成状态 |
| :--- | :--- | :--- | :---: |
| 供电电压 $V_{CC}$ | 5.0 V DC（±5%） | 5.00 V DC | 达标 |
| 整机总电流 / 功耗 | < 30 mA / < 150 mW | **18.94 mA / 94.7 mW** | 优 |
| 标称输出频率 $f_0$ | 20.000 MHz | **20.0000 MHz**（`CT1=39pF` 标称偏置仅 +4.7 ppm） | 达标 |
| 频率微调范围（`CT1` 10–50pF） | ≥ ±40 ppm | **+199 ppm ~ -27 ppm**（轻松归零晶振容差） | 优 |
| 小信号负阻起振裕量 $|R_{neg}|/R_m$ | ≥ 5× | **6.9×**（$R_{neg} = -207.7\ \Omega$ vs $R_m = 30\ \Omega$） | 优 |
| 晶体激励功率 $P_{xtal}$ | ≤ 250 µW（HC-49S 上限 500 µW） | **166.4 µW**（非线性时域稳态值） | 优 |
| 50Ω 负载输出幅度与功率 | ≥ +2 dBm（~0.8 Vpp） | **+3.34 dBm（0.960 Vpp / 0.328 Vrms）** | 达标 |
| 输出端口回波损耗 $S_{22}$ @ 20MHz | ≤ -15 dB（VSWR ≤ 1.43） | **-18.5 dB（VSWR = 1.270）** | 优 |
| 负载牵引（50Ω → 开路 / 短路） | ≤ ±2 ppm | **±0.195 ppm（仅 ±3.9 Hz）** | 极优 |
| 二次谐波抑制（40 MHz） | ≤ -40 dBc | **-44.2 dBc** | 优 |
| 三次谐波抑制（60 MHz） | ≤ -55 dBc | **-72.8 dBc** | 极优 |
| 总谐波失真（THD） | ≤ 1.0% | **0.618%** | 优 |

---

## 2. 系统架构与完整电路原理图

![5V 20MHz 50Ω 正弦波分立晶体振荡器原理图](images/schematic.svg)

整机划分为 **5 个功能模块**（全部采用同一型号高频 NPN 晶体管 `MMBT3904`，简化采购与备料）：

1. **双级磁珠电源滤波网络（`FB1`, `FB2`, `C1–C3`, `C6–C7`, `C15–C16`）**：
   - `FB1` + `C1/C2/C3` 滤除外部 5V 电源纹波与开关电源高频噪声；
   - `FB2` + `C6/C7` 专供第一级振荡核心 `VCC_OSC`，将输出级 `Q3`（13.4 mA）的射频电流脉冲与 `Q1` 隔离，防止电源调制引入边带杂散与近端相位噪声。
2. **第一级：共集电极型 BJT Colpitts 晶体振荡核心（`Q1`）**：
   - `Q1` 集电极经 `C6/C7` 交流接地，石英晶体 `Y1` 与串联微调电容 `CT1` 接在基极与地之间，由 `C4`（33pF）和 `C5`（82pF）构成电容三点式反馈分压器；
   - 偏置电流仅 **0.73 mA**，兼顾低闪烁噪声（低相噪）、高负阻起振裕量（6.9×）与安全晶体激励功率（166 µW）。
3. **第二级：Class-A 负反馈共发射极缓冲放大级（`Q2`）**：
   - 通过 `C8`（68 pF）从 `Q1` 发射极轻耦合取样，利用未旁路发射极负反馈电阻 `R6`（82 Ω）大幅提升输入阻抗（$|Z_{in}| \approx 650\ \Omega$）并抑制级间线性失真，提供约 **3.2×（+10 dB）** 电压增益。
4. **第三级：Class-A 射极跟随器与 50Ω 匹配级（`Q3` + `R12`）**：
   - 偏置在 **13.4 mA** 静态电流，确保驱动 50Ω 负载时全程严格工作于甲类线性区，不发生削波；
   - `Q3` 射极输出内阻仅约 `4–6 Ω`，串联 `R12`（43 Ω 1%）后与后级 5 阶滤波器共同构成精准 50Ω 射频源阻抗；
   - `Q2` + `Q3` 两级缓冲提供极高反向隔离度，使 SMA 端在 50Ω / 开路 / 短路切换时的频率牵引低至 **±0.195 ppm**。
5. **第四级：5 阶 50Ω 切比雪夫低通滤波器（`C12–L1–C13–L2–C14`）**：
   - 因为自限幅 BJT 振荡器原始输出存在约 `-13 dBc` 的二次谐波，经截止频率约 23 MHz 的 5 阶 π 型 50Ω 滤波器后，40 MHz 二次谐波额外衰减 **31.7 dB**、60 MHz 三次谐波额外衰减 **51.5 dB**，最终在 SMA 端口输出 THD 仅 **0.62%** 的纯净 20 MHz 正弦波。

---

## 3. 逐级理论计算与工程推导

### 3.1 直流偏置工作点（$V_{CC} = 5.00\text{ V}$）

假设 `MMBT3904` 典型参数 $\beta \approx 200$、$V_T = 25.85\text{ mV}$、$I_S = 6.734\text{ fA}$：

1. **第一级 `Q1`（$R_1=15\text{ k}\Omega, R_2=10\text{ k}\Omega, R_3=1.8\text{ k}\Omega$）**：
   $$V_{TH1} = 5.0 \times \frac{10}{15 + 10} = 2.00\text{ V}, \quad R_{TH1} = R_1 \| R_2 = 6.0\text{ k}\Omega$$
   $$I_{E1} = \frac{V_{TH1} - V_{BE1}}{R_3 + R_{TH1}/(\beta + 1)} \approx \frac{2.00 - 0.66}{1800 + 30} \approx \mathbf{0.73\text{ mA}}$$
   $$V_{E1} = 1.32\text{ V}, \quad V_{B1} = 1.98\text{ V}, \quad V_{CE1} = 5.00 - 1.32 = 3.68\text{ V}, \quad P_{Q1} = 2.7\text{ mW}$$

2. **第二级 `Q2`（$R_4=15\text{ k}\Omega, R_5=6.8\text{ k}\Omega, R_6=82\ \Omega, R_7=120\ \Omega, R_8=390\ \Omega$）**：
   $$V_{TH2} = 5.0 \times \frac{6.8}{15 + 6.8} = 1.56\text{ V}, \quad R_{E2,DC} = R_6 + R_7 = 202\ \Omega$$
   $$I_{E2} \approx \frac{1.56 - 0.70}{202 + 4679/201} \approx \mathbf{3.82\text{ mA}}$$
   $$V_{E2} = 0.77\text{ V}, \quad V_{C2} = 5.00 - 3.80\text{ mA} \times 390\ \Omega = \mathbf{3.52\text{ V}}, \quad V_{CE2} = 2.75\text{ V}$$
   - `Q2` 集电极动态摆幅约 $\pm 1.1\text{ V}$（在 `2.4 V ~ 4.6 V` 之间），上下均留有充足线性余量。

3. **第三级 `Q3`（$R_9=4.7\text{ k}\Omega, R_{10}=4.7\text{ k}\Omega, R_{11}=120\ \Omega$）**：
   $$V_{TH3} = 2.50\text{ V}, \quad R_{TH3} = 2.35\text{ k}\Omega$$
   $$I_{E3} \approx \frac{2.50 - 0.73}{120 + 2350/201} \approx \mathbf{13.43\text{ mA}}$$
   $$V_{E3} = 1.61\text{ V}, \quad V_{CE3} = 3.39\text{ V}, \quad P_{Q3} = 45.3\text{ mW} \ll 300\text{ mW (SOT-23限值)}$$
   - 50Ω 满载输出时，`Q3` 峰值交流负载电流约 $I_{ac,pk} \approx 1.0\text{ V}_p / (43 + 50)\ \Omega \approx 10.7\text{ mA} < 13.43\text{ mA}$，严格保持甲类导通。

4. **整机直流总耗电**：
   $$I_{total} = I_{E1} + I_{E2} + I_{E3} + I_{div} \approx 0.73 + 3.82 + 13.43 + 0.96 = \mathbf{18.94\text{ mA}} \quad (94.7\text{ mW @ 5.0 V})$$

---

### 3.2 20MHz Colpitts 负阻裕量与负载电容精确匹配

20.000 MHz 基频 AT 切晶体（$C_L = 18\text{ pF}$）典型等效参数：$R_m = 30\ \Omega$（最大 $40\ \Omega$）、$C_m = 12\text{ fF}$、$L_m \approx 5.280\text{ mH}$、$C_0 = 4.0\text{ pF}$、空载品质因数 $Q_u \approx 22,100$。

在 20 MHz 下，不能忽略 `MMBT3904` 的扩散与结电容 $C_\pi = \tau_F g_m + C_{je} \approx 15.6\text{ pF}$ 和 $C_\mu \approx 1.5\text{ pF}$。考虑上述寄生电容、偏置电阻及 `Q2` 折算负载后，精确复数导纳求解结果如下：

- **小信号负阻**：从晶体动态支路看入的等效负阻为 $R_{neg} = \mathbf{-207.7\ \Omega}$。
- **起振安全裕量**：$|R_{neg}| / R_m = 207.7 / 30 = \mathbf{6.9\times}$（即便遇到最差 $R_m = 40\ \Omega$ 的晶体，裕量仍有 $5.2\times$，完全满足工业级 $\ge 5\times$ 低温可靠起振要求）。
- **串联微调电容 `CT1` 的核心作用**：
  在大信号稳态下，由于 $g_m$ 自动压缩，振荡器端口自身的等效电容 $C_{osc} \approx 32\text{ pF}$ 高于晶振标称 $C_L = 18\text{ pF}$。通过在 `Y1` 与地之间串联 `CT1`（10~50 pF 可调，标称 39 pF）：
  $$C_{L,eff} = \frac{C_{osc} \cdot C_{T1}}{C_{osc} + C_{T1}} \approx \frac{32.1 \times 39}{32.1 + 39} = \mathbf{17.62\text{ pF}} \approx 18\text{ pF}$$
  晶振实际振荡频率相对 20.000000 MHz 的初始偏差仅 **+4.7 ppm**，微调 `CT1` 即可在 **+199 ppm 至 -27 ppm** 范围内平滑精确校准至 20.000000 MHz！

![微调电容 CT1 频率校准曲线与负阻裕量](images/trimmer_calibration_curve.png)

---

### 3.3 5 阶 50Ω 切比雪夫低通滤波器与端口匹配

选用全 E12 标准件的 5 阶 π 型 50Ω 切比雪夫低通滤波器（计入 0805 绕线电感 20 MHz 实测品质因数 $Q_L = 40$ 对应的串联损耗 $R_L \approx 1.48\ \Omega$）：

$$C_{12} = 180\text{ pF}, \quad L_1 = 470\text{ nH}, \quad C_{13} = 330\text{ pF}, \quad L_2 = 470\text{ nH}, \quad C_{14} = 180\text{ pF}$$

频域 S 参数分析结果如下图所示：
- **20 MHz 通带**：插损 $S_{21} = \mathbf{-0.58\text{ dB}}$；结合 `Q3` + `R12`（43 Ω）后的整机 SMA 输出端回波损耗 $S_{22} = \mathbf{-18.5\text{ dB}}$（VSWR = 1.27）。
- **40 MHz（2 次谐波）**：衰减 **-31.7 dB**。
- **60 MHz（3 次谐波）**：衰减 **-51.5 dB**。

![5阶50Ω低通滤波器幅频与输出回波损耗曲线](images/lpf_frequency_response.png)

---

## 4. 非线性时域瞬态与 FFT 频谱验证

通过 [verify_oscillator.py](file:///home/ubuntu/cppro/zhendang/sim/verify_oscillator.py) 对包含真实 Ebers-Moll 指数非线性的 `Q1` Colpitts 核心及后级传递链路进行了刚性微分方程（`Radau` + 解析雅可比）时域瞬态求解与 FFT 谐波分析：

- **波形纯度对比**：滤波前原始波形受 BJT 自动偏置限幅影响，二次谐波为 `-13.4 dBc`、三次谐波为 `-26.2 dBc`；经 5 阶 50Ω LPF 滤除后，SMA 端最终输出二次谐波降至 **-44.2 dBc**、三次谐波降至 **-72.8 dBc**、四次谐波 **-94.3 dBc**，总谐波失真 **THD = 0.618%**。
- **输出电平**：50Ω 端接负载下实测峰值对峰值 **0.960 Vpp**（0.328 Vrms，**+3.34 dBm**）；若直接接高阻 1MΩ 示波器（未端接 50Ω），开路输出幅度约为 **1.9 Vpp**。

![非线性时域起振、稳态波形与 FFT 谐波频谱](images/oscillator_transient_fft.png)

> **SPICE 复现说明**：仓库中同时提供了与本设计参数完全一致的通用 SPICE 网表 [osc_20mhz_bjt.cir](file:///home/ubuntu/cppro/zhendang/sim/osc_20mhz_bjt.cir)（兼容 ngspice / Xyce / LTspice）和 LTspice 图形工程 [osc_20mhz_bjt.asc](file:///home/ubuntu/cppro/zhendang/sim/osc_20mhz_bjt.asc)，可直接打开运行 `.op`、`.tran` 与 `.fft` 仿真。
