# 5V 输入、20MHz 50Ω 射频正弦波分立晶体振荡器

本项目是一套完整的 **+5V 单电源供电、20.000 MHz 正弦波、50Ω SMA 同轴输出** 分立晶体振荡器硬件工程，包含完整中文设计文档、参数推导、高清 SVG 原理图、BOM 物料清单、SPICE 仿真网表（ngspice / LTspice）、Python 非线性时域仿真与验证脚本，以及可直接打样的 KiCad 7/8 原理图与 2 层射频 PCB 工程。

![5V 20MHz 50Ω 正弦波分立晶体振荡器原理图](docs/images/schematic.svg)

---

## 核心技术指标

| 指标项 | 实测仿真值 | 说明 |
| :--- | :--- | :--- |
| **电路拓扑** | BJT Colpitts + CE 缓冲 + EF 驱动 + 5 阶 50Ω LPF | 全分立 3 颗通用 `MMBT3904`（直插可用 `2N3904`） |
| **供电电压 / 功耗** | **+5.0 V DC / 18.94 mA（94.7 mW）** | 双级磁珠（`FB1`/`FB2`）电源退耦隔离 |
| **输出频率** | **20.0000 MHz** | 串联微调电容 `CT1`（10–50 pF）支持 **+199 ~ -27 ppm** 精准校准 |
| **输出波形与电平** | **纯净正弦波，0.94 Vpp / +3.36 dBm @ 50Ω** | 开路（1MΩ 示波器）约 1.9 Vpp |
| **谐波抑制与失真** | **H2 = -43.8 dBc，H3 = -71.4 dBc，THD = 0.644%** | 5 阶切比雪夫低通滤波器（40 MHz 抑制 -31.7 dB） |
| **50Ω 端口匹配** | **$S_{22} = -18.5\text{ dB}$（VSWR = 1.27）** | SMA 边沿焊母座 + 1.35 mm 50Ω CPWG 共面波导 |
| **起振安全裕量** | **6.9×**（$R_{neg} = -207.7\ \Omega$ vs $R_m = 30\ \Omega$） | 远超工业级 ≥5× 安全线，高低温可靠起振 |
| **晶体激励功率** | **166.4 µW** | 低于 HC-49S 晶体 500 µW 限值 3 倍，长期老化率低 |
| **负载牵引** | **±0.195 ppm（仅 ±3.9 Hz）** | SMA 端口在 50Ω / 开路 / 短路间切换几乎无频偏 |

---

## 仓库目录结构

```text
zhendang/
├── README.md                                  # 项目总览与快速上手指南（本文件）
├── docs/
│   ├── 00-circuit-evolution-guide.md          # 零基础连环画指南：10 步从最简 LC 进化到完整 20MHz 振荡器
│   ├── 00b-circuit-as-clojure-lisp.md         # Clojure / Lisp 程序员专享：用 -> 流水线与 EDN 看懂整张电路图
│   ├── 01-design-report.md                    # 详细电路设计文档、数学推导与仿真结果分析
│   ├── 02-bom.md                              # 完整 BOM 物料清单、选型红线与替代方案
│   ├── 03-pcb-layout-and-debug-guide.md       # 2层射频 PCB 布局规范、上电点检与实测调试指南
│   ├── 04-shopping-list.md                    # 动手采购清单（买什么怎么做）
│   └── images/
│       ├── evolution/                         # 9 张连环画式分步进化原理图 (step01 ~ step09 SVG)
│       ├── schematic.svg                      # 高清工程级中文原理图 (SVG 矢量图)
│       ├── oscillator_transient_fft.png       # 非线性起振、稳态波形对比与 FFT 频谱图
│       ├── lpf_frequency_response.png         # 5阶 50Ω LPF 幅频响应 S21 与回波损耗 S22
│       └── trimmer_calibration_curve.png      # 微调电容 CT1 频率牵引校准与负阻裕量曲线
├── bom/
│   └── bom.csv                                # 可直接导入嘉立创/立创商城的标准 CSV BOM
├── sim/
│   ├── osc_20mhz_bjt.cir                      # 标准 SPICE 网表（兼容 ngspice / Xyce / LTspice）
│   ├── osc_20mhz_bjt.asc                      # LTspice 图形原理图仿真工程
│   ├── verify_oscillator.py                   # Python 完整直流/小信号/非线性时域+FFT 验证与绘图脚本
│   ├── generate_schematic_svg.py              # 完整原理图 SVG 生成脚本
│   ├── generate_evolution_svgs.py             # 连环画式 9 步分步原理图 SVG 生成脚本
│   └── oscillator_model.clj                   # 纯 Clojure 可运行电路流水线与 EDN 网表教学模型
└── hardware/
    └── kicad/
        ├── osc_20mhz_5v.kicad_pro             # KiCad 7/8 工程配置（含 RF_50R / Power 网络类）
        ├── osc_20mhz_5v.kicad_sch             # KiCad 完整原理图文件
        ├── osc_20mhz_5v.kicad_pcb             # KiCad 60×35mm 2层 50Ω 射频 PCB 文件
        └── generate_kicad.py                  # KiCad 工程生成与 S-表达式语法校验脚本
```

---

## 文档导航

- **【零基础必看】连环画 10 步看懂整张原理图（从最简 LC 起步）**：[docs/00-circuit-evolution-guide.md](docs/00-circuit-evolution-guide.md)
- **【Clojure / Lisp 程序员专享】用 `->` 流水线与可运行 Clojure 代码看懂电路**：[docs/00b-circuit-as-clojure-lisp.md](docs/00b-circuit-as-clojure-lisp.md)（可运行模型：[sim/oscillator_model.clj](sim/oscillator_model.clj)）
- **详细电路设计与参数推导**：[docs/01-design-report.md](docs/01-design-report.md)
- **完整 BOM 与关键器件选型**：[docs/02-bom.md](docs/02-bom.md)（CSV 导入表：[bom/bom.csv](bom/bom.csv)）
- **动手采购清单（买什么怎么做）**：[docs/04-shopping-list.md](docs/04-shopping-list.md)
- **PCB 布局规范与实测调试**：[docs/03-pcb-layout-and-debug-guide.md](docs/03-pcb-layout-and-debug-guide.md)

---

## 快速复现仿真与生成文件

### 1. 运行 Python 完整电路分析与非线性瞬态仿真

需要 `python3` 及 `numpy`、`scipy`、`matplotlib`：

```bash
python3 sim/verify_oscillator.py
```

脚本将自动输出直流工作点、负阻起振裕量、负载牵引、50Ω S 参数、非线性时域波形与 FFT 谐波指标，执行全项自动化断言检查，并刷新 `docs/images/` 下的三张验证曲线图。

### 2. 使用 LTspice / ngspice 进行 SPICE 仿真

- **LTspice**：直接双击打开 [sim/osc_20mhz_bjt.asc](file:///home/ubuntu/cppro/zhendang/sim/osc_20mhz_bjt.asc)，点击 **Run** 即可查看 `V(rf_out)` 波形与 FFT 频谱。
- **ngspice**：
  ```bash
  ngspice sim/osc_20mhz_bjt.cir
  ```

### 3. 在 KiCad 中打开原理图与 PCB

使用 **KiCad 7.0 / 8.0+** 打开 [hardware/kicad/osc_20mhz_5v.kicad_pro](file:///home/ubuntu/cppro/zhendang/hardware/kicad/osc_20mhz_5v.kicad_pro)，打开 PCB 后按快捷键 **`B`** 填充顶/底层 GND 铺铜区，随后即可导出 Gerber 与钻孔文件发往嘉立创等板厂打样（1.6mm 双层 FR4 工艺）。
