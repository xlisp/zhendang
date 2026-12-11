#!/usr/bin/env python3
"""
生成标准 KiCad 7/8 原理图 (.kicad_sch) 与 2层 50Ω 射频 PCB (.kicad_pcb) 工程文件。
电路: 5V 输入、20MHz 50Ω 正弦波分立晶体振荡器 (Q1 Colpitts + Q2 CE缓冲 + Q3 EF驱动 + 5阶LPF)
"""

import os
import uuid

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SCH_PATH = os.path.join(BASE_DIR, "osc_20mhz_5v.kicad_sch")
PCB_PATH = os.path.join(BASE_DIR, "osc_20mhz_5v.kicad_pcb")

ROOT_UUID = "a1b2c3d4-0001-4000-8000-000000000001"


def det_uuid(name: str) -> str:
    return str(uuid.uuid5(uuid.NAMESPACE_DNS, f"zhendang.osc20m.{name}"))


# ============================================================================
# 1. KiCad Schematic (.kicad_sch)
# ============================================================================
LIB_SYMBOLS = r"""
  (lib_symbols
    (symbol "Device:R" (pin_numbers hide) (pin_names (offset 0)) (exclude_from_sim no) (in_bom yes) (on_board yes)
      (property "Reference" "R" (at 2.032 0 90) (effects (font (size 1.27 1.27))))
      (property "Value" "R" (at 0 0 90) (effects (font (size 1.27 1.27))))
      (property "Footprint" "" (at -1.778 0 90) (effects (font (size 1.27 1.27)) hide))
      (property "Datasheet" "~" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))
      (symbol "R_0_1"
        (rectangle (start -1.016 -2.54) (end 1.016 2.54) (stroke (width 0.254) (type default)) (fill (type none))))
      (symbol "R_1_1"
        (pin passive line (at 0 3.81 270) (length 1.27) (name "~" (effects (font (size 1.27 1.27)))) (number "1" (effects (font (size 1.27 1.27)))))
        (pin passive line (at 0 -3.81 90) (length 1.27) (name "~" (effects (font (size 1.27 1.27)))) (number "2" (effects (font (size 1.27 1.27)))))))
    (symbol "Device:C" (pin_numbers hide) (pin_names (offset 0.254)) (exclude_from_sim no) (in_bom yes) (on_board yes)
      (property "Reference" "C" (at 0.635 2.54 0) (effects (font (size 1.27 1.27)) (justify left)))
      (property "Value" "C" (at 0.635 -2.54 0) (effects (font (size 1.27 1.27)) (justify left)))
      (property "Footprint" "" (at 0.9652 -3.81 0) (effects (font (size 1.27 1.27)) hide))
      (property "Datasheet" "~" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))
      (symbol "C_0_1"
        (polyline (pts (xy -2.032 -0.762) (xy 2.032 -0.762)) (stroke (width 0.508) (type default)) (fill (type none)))
        (polyline (pts (xy -2.032 0.762) (xy 2.032 0.762)) (stroke (width 0.508) (type default)) (fill (type none))))
      (symbol "C_1_1"
        (pin passive line (at 0 3.81 270) (length 2.794) (name "~" (effects (font (size 1.27 1.27)))) (number "1" (effects (font (size 1.27 1.27)))))
        (pin passive line (at 0 -3.81 90) (length 2.794) (name "~" (effects (font (size 1.27 1.27)))) (number "2" (effects (font (size 1.27 1.27)))))))
    (symbol "Device:C_Trim" (pin_numbers hide) (pin_names (offset 0.254)) (exclude_from_sim no) (in_bom yes) (on_board yes)
      (property "Reference" "CT" (at 0.635 2.54 0) (effects (font (size 1.27 1.27)) (justify left)))
      (property "Value" "C_Trim" (at 0.635 -2.54 0) (effects (font (size 1.27 1.27)) (justify left)))
      (property "Footprint" "" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))
      (property "Datasheet" "~" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))
      (symbol "C_Trim_0_1"
        (polyline (pts (xy -2.032 -0.762) (xy 2.032 -0.762)) (stroke (width 0.508) (type default)) (fill (type none)))
        (polyline (pts (xy -2.032 0.762) (xy 2.032 0.762)) (stroke (width 0.508) (type default)) (fill (type none)))
        (polyline (pts (xy -2.286 -2.286) (xy 2.286 2.286)) (stroke (width 0.254) (type default)) (fill (type none))))
      (symbol "C_Trim_1_1"
        (pin passive line (at 0 3.81 270) (length 2.794) (name "~" (effects (font (size 1.27 1.27)))) (number "1" (effects (font (size 1.27 1.27)))))
        (pin passive line (at 0 -3.81 90) (length 2.794) (name "~" (effects (font (size 1.27 1.27)))) (number "2" (effects (font (size 1.27 1.27)))))))
    (symbol "Device:L" (pin_numbers hide) (pin_names (offset 1.016)) (exclude_from_sim no) (in_bom yes) (on_board yes)
      (property "Reference" "L" (at -1.27 0 90) (effects (font (size 1.27 1.27))))
      (property "Value" "L" (at 1.905 0 90) (effects (font (size 1.27 1.27))))
      (property "Footprint" "" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))
      (property "Datasheet" "~" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))
      (symbol "L_0_1"
        (arc (start 0 -2.54) (mid 0.6323 -1.905) (end 0 -1.27) (stroke (width 0.254) (type default)) (fill (type none)))
        (arc (start 0 -1.27) (mid 0.6323 -0.635) (end 0 0) (stroke (width 0.254) (type default)) (fill (type none)))
        (arc (start 0 0) (mid 0.6323 0.635) (end 0 1.27) (stroke (width 0.254) (type default)) (fill (type none)))
        (arc (start 0 1.27) (mid 0.6323 1.905) (end 0 2.54) (stroke (width 0.254) (type default)) (fill (type none))))
      (symbol "L_1_1"
        (pin passive line (at 0 3.81 270) (length 1.27) (name "1" (effects (font (size 1.27 1.27)))) (number "1" (effects (font (size 1.27 1.27)))))
        (pin passive line (at 0 -3.81 90) (length 1.27) (name "2" (effects (font (size 1.27 1.27)))) (number "2" (effects (font (size 1.27 1.27)))))))
    (symbol "Device:FerriteBead" (pin_numbers hide) (pin_names (offset 0)) (exclude_from_sim no) (in_bom yes) (on_board yes)
      (property "Reference" "FB" (at 0 3.81 0) (effects (font (size 1.27 1.27))))
      (property "Value" "FerriteBead" (at 0 -3.81 0) (effects (font (size 1.27 1.27))))
      (property "Footprint" "" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))
      (property "Datasheet" "~" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))
      (symbol "FerriteBead_0_1"
        (rectangle (start -1.016 -2.54) (end 1.016 2.54) (stroke (width 0.254) (type default)) (fill (type outline)))
        (polyline (pts (xy -1.016 -1.524) (xy 1.016 1.524)) (stroke (width 0.254) (type default)) (fill (type none))))
      (symbol "FerriteBead_1_1"
        (pin passive line (at 0 3.81 270) (length 1.27) (name "~" (effects (font (size 1.27 1.27)))) (number "1" (effects (font (size 1.27 1.27)))))
        (pin passive line (at 0 -3.81 90) (length 1.27) (name "~" (effects (font (size 1.27 1.27)))) (number "2" (effects (font (size 1.27 1.27)))))))
    (symbol "Device:Crystal" (pin_numbers hide) (pin_names (offset 1.016)) (exclude_from_sim no) (in_bom yes) (on_board yes)
      (property "Reference" "Y" (at 0 3.81 0) (effects (font (size 1.27 1.27))))
      (property "Value" "Crystal" (at 0 -3.81 0) (effects (font (size 1.27 1.27))))
      (property "Footprint" "" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))
      (property "Datasheet" "~" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))
      (symbol "Crystal_0_1"
        (rectangle (start -1.524 -0.762) (end 1.524 0.762) (stroke (width 0.254) (type default)) (fill (type none)))
        (polyline (pts (xy -2.032 1.524) (xy 2.032 1.524)) (stroke (width 0.3048) (type default)) (fill (type none)))
        (polyline (pts (xy -2.032 -1.524) (xy 2.032 -1.524)) (stroke (width 0.3048) (type default)) (fill (type none))))
      (symbol "Crystal_1_1"
        (pin passive line (at 0 3.81 270) (length 2.286) (name "1" (effects (font (size 1.27 1.27)))) (number "1" (effects (font (size 1.27 1.27)))))
        (pin passive line (at 0 -3.81 90) (length 2.286) (name "2" (effects (font (size 1.27 1.27)))) (number "2" (effects (font (size 1.27 1.27)))))))
    (symbol "Transistor_BJT:MMBT3904" (pin_names (offset 0) hide) (exclude_from_sim no) (in_bom yes) (on_board yes)
      (property "Reference" "Q" (at 5.08 1.905 0) (effects (font (size 1.27 1.27)) (justify left)))
      (property "Value" "MMBT3904" (at 5.08 0 0) (effects (font (size 1.27 1.27)) (justify left)))
      (property "Footprint" "Package_TO_SOT_SMD:SOT-23" (at 5.08 -1.905 0) (effects (font (size 1.27 1.27)) hide))
      (property "Datasheet" "~" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))
      (symbol "MMBT3904_0_1"
        (circle (center 1.27 0) (radius 2.794) (stroke (width 0.254) (type default)) (fill (type background)))
        (polyline (pts (xy 0.635 -1.905) (xy 0.635 1.905)) (stroke (width 0.508) (type default)) (fill (type none)))
        (polyline (pts (xy 0.635 0.635) (xy 2.54 2.54)) (stroke (width 0.254) (type default)) (fill (type none)))
        (polyline (pts (xy 0.635 -0.635) (xy 2.54 -2.54)) (stroke (width 0.254) (type default)) (fill (type none))))
      (symbol "MMBT3904_1_1"
        (pin input line (at -2.54 0 0) (length 3.175) (name "B" (effects (font (size 1.27 1.27)))) (number "1" (effects (font (size 1.27 1.27)))))
        (pin passive line (at 2.54 -5.08 90) (length 2.54) (name "E" (effects (font (size 1.27 1.27)))) (number "2" (effects (font (size 1.27 1.27)))))
        (pin passive line (at 2.54 5.08 270) (length 2.54) (name "C" (effects (font (size 1.27 1.27)))) (number "3" (effects (font (size 1.27 1.27)))))))
    (symbol "Connector:Conn_01x02" (pin_names (offset 1.016)) (exclude_from_sim no) (in_bom yes) (on_board yes)
      (property "Reference" "J" (at 0 3.81 0) (effects (font (size 1.27 1.27))))
      (property "Value" "Conn_01x02" (at 0 -5.08 0) (effects (font (size 1.27 1.27))))
      (property "Footprint" "" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))
      (property "Datasheet" "~" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))
      (symbol "Conn_01x02_0_1"
        (rectangle (start -1.27 2.54) (end 1.27 -3.81) (stroke (width 0.254) (type default)) (fill (type background))))
      (symbol "Conn_01x02_1_1"
        (pin passive line (at 3.81 1.27 180) (length 2.54) (name "Pin_1" (effects (font (size 1.27 1.27)))) (number "1" (effects (font (size 1.27 1.27)))))
        (pin passive line (at 3.81 -1.27 180) (length 2.54) (name "Pin_2" (effects (font (size 1.27 1.27)))) (number "2" (effects (font (size 1.27 1.27)))))))
    (symbol "Connector:Conn_Coaxial" (pin_names (offset 0.508) hide) (exclude_from_sim no) (in_bom yes) (on_board yes)
      (property "Reference" "J" (at 0 3.81 0) (effects (font (size 1.27 1.27))))
      (property "Value" "SMA_50R" (at 0 -5.08 0) (effects (font (size 1.27 1.27))))
      (property "Footprint" "" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))
      (property "Datasheet" "~" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))
      (symbol "Conn_Coaxial_0_1"
        (circle (center 0 0) (radius 1.778) (stroke (width 0.254) (type default)) (fill (type none))))
      (symbol "Conn_Coaxial_1_1"
        (pin passive line (at -5.08 0 0) (length 3.302) (name "In" (effects (font (size 1.27 1.27)))) (number "1" (effects (font (size 1.27 1.27)))))
        (pin passive line (at 0 -5.08 90) (length 3.302) (name "Ext" (effects (font (size 1.27 1.27)))) (number "2" (effects (font (size 1.27 1.27)))))))
    (symbol "Connector:TestPoint" (pin_names (offset 0.762) hide) (exclude_from_sim no) (in_bom yes) (on_board yes)
      (property "Reference" "TP" (at 0 3.048 0) (effects (font (size 1.27 1.27))))
      (property "Value" "TestPoint" (at 0 -2.54 0) (effects (font (size 1.27 1.27))))
      (property "Footprint" "" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))
      (property "Datasheet" "~" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))
      (symbol "TestPoint_0_1"
        (circle (center 0 0.762) (radius 0.762) (stroke (width 0.254) (type default)) (fill (type none))))
      (symbol "TestPoint_1_1"
        (pin passive line (at 0 -2.54 90) (length 2.54) (name "1" (effects (font (size 1.27 1.27)))) (number "1" (effects (font (size 1.27 1.27)))))))
    (symbol "power:GND" (power) (pin_names (offset 0)) (exclude_from_sim no) (in_bom yes) (on_board yes)
      (property "Reference" "#PWR" (at 0 -6.35 0) (effects (font (size 1.27 1.27)) hide))
      (property "Value" "GND" (at 0 -3.81 0) (effects (font (size 1.27 1.27))))
      (property "Footprint" "" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))
      (property "Datasheet" "" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))
      (symbol "GND_0_1"
        (polyline (pts (xy 0 0) (xy 0 -1.27) (xy 1.27 -1.27) (xy 0 -2.54) (xy -1.27 -1.27) (xy 0 -1.27)) (stroke (width 0) (type default)) (fill (type none))))
      (symbol "GND_1_1"
        (pin power_in line (at 0 0 270) (length 0) hide (name "GND" (effects (font (size 1.27 1.27)))) (number "1" (effects (font (size 1.27 1.27)))))))
  )
"""


def sch_symbol(lib_id, ref, val, fp, x, y, rot=0, pwr=False):
    uid = det_uuid(f"sch_{ref}_{x}_{y}")
    ref_hide = " hide" if pwr else ""
    rx, ry = x + 3.81, y - 1.27
    vx, vy = x + 3.81, y + 1.27
    if rot == 90 or rot == 270:
        rx, ry = x, y - 3.81
        vx, vy = x, y + 3.81
    return (
        f'  (symbol (lib_id "{lib_id}") (at {x:.2f} {y:.2f} {rot}) (unit 1)\n'
        f'    (exclude_from_sim no) (in_bom yes) (on_board yes) (dnp no)\n'
        f'    (uuid "{uid}")\n'
        f'    (property "Reference" "{ref}" (at {rx:.2f} {ry:.2f} 0) (effects (font (size 1.27 1.27)){ref_hide}))\n'
        f'    (property "Value" "{val}" (at {vx:.2f} {vy:.2f} 0) (effects (font (size 1.27 1.27))))\n'
        f'    (property "Footprint" "{fp}" (at {x:.2f} {y:.2f} 0) (effects (font (size 1.27 1.27)) hide))\n'
        f'    (property "Datasheet" "~" (at {x:.2f} {y:.2f} 0) (effects (font (size 1.27 1.27)) hide))\n'
        f'    (instances (project "osc_20mhz_5v" (path "/{ROOT_UUID}" (reference "{ref}") (unit 1))))\n'
        f'  )\n'
    )


def sch_wire(x1, y1, x2, y2):
    uid = det_uuid(f"w_{x1:.2f}_{y1:.2f}_{x2:.2f}_{y2:.2f}")
    return f'  (wire (pts (xy {x1:.2f} {y1:.2f}) (xy {x2:.2f} {y2:.2f})) (stroke (width 0) (type default)) (uuid "{uid}"))\n'


def sch_junc(x, y):
    uid = det_uuid(f"j_{x:.2f}_{y:.2f}")
    return f'  (junction (at {x:.2f} {y:.2f}) (diameter 0) (color 0 0 0 0) (uuid "{uid}"))\n'


def sch_label(name, x, y, rot=0):
    uid = det_uuid(f"lbl_{name}_{x:.2f}_{y:.2f}")
    return f'  (label "{name}" (at {x:.2f} {y:.2f} {rot}) (fields_autoplaced yes) (effects (font (size 1.27 1.27)) (justify left bottom)) (uuid "{uid}"))\n'


def build_schematic():
    # Use clean 2.54mm grid coordinates on A3 (420 x 297 mm)
    # Note: In KiCad .kicad_sch, Y increases DOWNWARD; symbol pin (0, +3.81) is UP (y - 3.81), (0, -3.81) is DOWN (y + 3.81).
    # For rotation=90: pin1 (0, +3.81) rotates to (-3.81, 0) LEFT, pin2 (0, -3.81) rotates to (+3.81, 0) RIGHT.
    parts = []
    wires = []
    juncs = []
    labels = []
    pwr_idx = [1]

    def add_gnd(x, y):
        ref = f"#PWR{pwr_idx[0]:03d}"
        pwr_idx[0] += 1
        parts.append(sch_symbol("power:GND", ref, "GND", "", x, y, 0, pwr=True))

    # --- Power Rail Y=63.50 (VCC_MAIN), Y=76.20 (VCC_OSC) ---
    # J1 (5V DC Input) at (33.02, 77.47): Pin1 at (36.83, 76.20), Pin2 at (36.83, 78.74)
    parts.append(sch_symbol("Connector:Conn_01x02", "J1", "5V_DC_IN", "Connector_PinHeader_2.54mm:PinHeader_1x02_P2.54mm_Vertical", 33.02, 77.47, 0))
    wires.append(sch_wire(36.83, 76.20, 48.26, 76.20))
    labels.append(sch_label("+5V_IN", 40.64, 76.20))
    wires.append(sch_wire(36.83, 78.74, 40.64, 78.74))
    wires.append(sch_wire(40.64, 78.74, 40.64, 91.44))
    add_gnd(40.64, 91.44)

    # C1 (10uF) at (48.26, 83.82): Pin1=(48.26, 80.01), Pin2=(48.26, 87.63)
    wires.append(sch_wire(48.26, 76.20, 48.26, 80.01))
    juncs.append(sch_junc(48.26, 76.20))
    parts.append(sch_symbol("Device:C", "C1", "10uF/16V", "Capacitor_SMD:C_0805_2012Metric", 48.26, 83.82, 0))
    wires.append(sch_wire(48.26, 87.63, 48.26, 91.44))
    add_gnd(48.26, 91.44)

    # FB1 horizontal at (55.88, 76.20), rot=90 -> Pin1=(52.07, 76.20), Pin2=(59.69, 76.20)
    wires.append(sch_wire(48.26, 76.20, 52.07, 76.20))
    parts.append(sch_symbol("Device:FerriteBead", "FB1", "BLM18PG121SN1D", "Inductor_SMD:L_0603_1608Metric", 55.88, 76.20, 90))
    wires.append(sch_wire(59.69, 76.20, 76.20, 76.20))
    labels.append(sch_label("VCC", 63.50, 76.20))

    # C2 (100nF) at (63.50, 83.82) & C3 (1nF) at (71.12, 83.82)
    for ref, val, x in [("C2", "100nF", 63.50), ("C3", "1nF", 71.12)]:
        juncs.append(sch_junc(x, 76.20))
        wires.append(sch_wire(x, 76.20, x, 80.01))
        parts.append(sch_symbol("Device:C", ref, val, "Capacitor_SMD:C_0603_1608Metric", x, 83.82, 0))
        wires.append(sch_wire(x, 87.63, x, 91.44))
        add_gnd(x, 91.44)

    # Branch VCC up to Y=63.50 for Stage 2 & Stage 3
    juncs.append(sch_junc(76.20, 76.20))
    wires.append(sch_wire(76.20, 76.20, 76.20, 63.50))
    wires.append(sch_wire(76.20, 63.50, 274.32, 63.50))
    labels.append(sch_label("VCC", 177.80, 63.50))

    # --- Stage 1: Q1 Colpitts Crystal Oscillator ---
    # FB2 at (83.82, 76.20), rot=90 -> Pin1=(80.01,76.20), Pin2=(87.63,76.20)
    wires.append(sch_wire(76.20, 76.20, 80.01, 76.20))
    parts.append(sch_symbol("Device:FerriteBead", "FB2", "BLM18PG121SN1D", "Inductor_SMD:L_0603_1608Metric", 83.82, 76.20, 90))
    wires.append(sch_wire(87.63, 76.20, 144.78, 76.20))
    labels.append(sch_label("VCC_OSC", 111.76, 76.20))

    # C6 (100nF) at (93.98, 83.82), C7 (1nF) at (101.60, 83.82)
    for ref, val, x in [("C6", "100nF", 93.98), ("C7", "1nF", 101.60)]:
        juncs.append(sch_junc(x, 76.20))
        wires.append(sch_wire(x, 76.20, x, 80.01))
        parts.append(sch_symbol("Device:C", ref, val, "Capacitor_SMD:C_0603_1608Metric", x, 83.82, 0))
        wires.append(sch_wire(x, 87.63, x, 91.44))
        add_gnd(x, 91.44)

    # Q1 at (142.24, 114.30): B=(139.70, 114.30), C=(144.78, 109.22), E=(144.78, 119.38)
    parts.append(sch_symbol("Transistor_BJT:MMBT3904", "Q1", "MMBT3904", "Package_TO_SOT_SMD:SOT-23", 142.24, 114.30, 0))
    wires.append(sch_wire(144.78, 76.20, 144.78, 109.22))

    # Base Bus B1 at Y=114.30 from X=106.68 to 139.70
    wires.append(sch_wire(106.68, 114.30, 139.70, 114.30))
    labels.append(sch_label("B1", 129.54, 114.30))

    # Y1 (20MHz Crystal) at (106.68, 124.46): Pin1=(106.68,120.65), Pin2=(106.68,128.27)
    wires.append(sch_wire(106.68, 114.30, 106.68, 120.65))
    parts.append(sch_symbol("Device:Crystal", "Y1", "20.000MHz_18pF", "Crystal:Crystal_SMD_HC49-SD", 106.68, 124.46, 0))
    wires.append(sch_wire(106.68, 128.27, 106.68, 133.35))
    labels.append(sch_label("Y_BOT", 106.68, 132.08))
    # CT1 (10-50pF Trimmer) at (106.68, 137.16): Pin1=(106.68,133.35), Pin2=(106.68,140.97)
    parts.append(sch_symbol("Device:C_Trim", "CT1", "10-50pF (39pF)", "Capacitor_SMD:C_Trimmer_Murata_TZB4-A", 106.68, 137.16, 0))
    wires.append(sch_wire(106.68, 140.97, 106.68, 147.32))
    add_gnd(106.68, 147.32)

    # R1 (15k) at (129.54, 96.52) and R2 (10k) at (129.54, 132.08)
    juncs.append(sch_junc(129.54, 76.20))
    wires.append(sch_wire(129.54, 76.20, 129.54, 92.71))
    parts.append(sch_symbol("Device:R", "R1", "15k", "Resistor_SMD:R_0603_1608Metric", 129.54, 96.52, 0))
    wires.append(sch_wire(129.54, 100.33, 129.54, 114.30))
    juncs.append(sch_junc(129.54, 114.30))
    wires.append(sch_wire(129.54, 114.30, 129.54, 128.27))
    parts.append(sch_symbol("Device:R", "R2", "10k", "Resistor_SMD:R_0603_1608Metric", 129.54, 132.08, 0))
    wires.append(sch_wire(129.54, 135.89, 129.54, 147.32))
    add_gnd(129.54, 147.32)

    # C4 (33pF) B1->E1 at (119.38, 121.92) and C5 (82pF) E1->GND at (119.38, 137.16)
    juncs.append(sch_junc(119.38, 114.30))
    wires.append(sch_wire(119.38, 114.30, 119.38, 118.11))
    parts.append(sch_symbol("Device:C", "C4", "33pF_C0G", "Capacitor_SMD:C_0603_1608Metric", 119.38, 121.92, 0))
    wires.append(sch_wire(119.38, 125.73, 119.38, 129.54))
    juncs.append(sch_junc(119.38, 129.54))
    wires.append(sch_wire(119.38, 129.54, 119.38, 133.35))
    parts.append(sch_symbol("Device:C", "C5", "82pF_C0G", "Capacitor_SMD:C_0603_1608Metric", 119.38, 137.16, 0))
    wires.append(sch_wire(119.38, 140.97, 119.38, 147.32))
    add_gnd(119.38, 147.32)

    # Emitter node E1 at Y=129.54
    wires.append(sch_wire(144.78, 119.38, 144.78, 129.54))
    wires.append(sch_wire(119.38, 129.54, 162.56, 129.54))
    juncs.append(sch_junc(144.78, 129.54))
    labels.append(sch_label("E1", 147.32, 129.54))

    # R3 (1.8k) at (144.78, 137.16)
    wires.append(sch_wire(144.78, 129.54, 144.78, 133.35))
    parts.append(sch_symbol("Device:R", "R3", "1.8k", "Resistor_SMD:R_0603_1608Metric", 144.78, 137.16, 0))
    wires.append(sch_wire(144.78, 140.97, 144.78, 147.32))
    add_gnd(144.78, 147.32)

    # TP1 on E1 at (154.94, 137.16)
    juncs.append(sch_junc(154.94, 129.54))
    wires.append(sch_wire(154.94, 129.54, 154.94, 134.62))
    parts.append(sch_symbol("Connector:TestPoint", "TP1", "TP_E1", "TestPoint:TestPoint_Pad_D1.2mm", 154.94, 137.16, 180))

    # --- Stage 2: Q2 Class-A Common-Emitter Buffer ---
    # C8 (68pF) at (166.37, 129.54), rot=90 -> Pin1=(162.56,129.54), Pin2=(170.18,129.54)
    parts.append(sch_symbol("Device:C", "C8", "68pF_C0G", "Capacitor_SMD:C_0603_1608Metric", 166.37, 129.54, 90))
    wires.append(sch_wire(170.18, 129.54, 193.04, 129.54))
    labels.append(sch_label("B2", 180.34, 129.54))

    # R4 (15k) at (180.34, 96.52) and R5 (6.8k) at (180.34, 137.16)
    juncs.append(sch_junc(180.34, 63.50))
    wires.append(sch_wire(180.34, 63.50, 180.34, 92.71))
    parts.append(sch_symbol("Device:R", "R4", "15k", "Resistor_SMD:R_0603_1608Metric", 180.34, 96.52, 0))
    wires.append(sch_wire(180.34, 100.33, 180.34, 129.54))
    juncs.append(sch_junc(180.34, 129.54))
    wires.append(sch_wire(180.34, 129.54, 180.34, 133.35))
    parts.append(sch_symbol("Device:R", "R5", "6.8k", "Resistor_SMD:R_0603_1608Metric", 180.34, 137.16, 0))
    wires.append(sch_wire(180.34, 140.97, 180.34, 147.32))
    add_gnd(180.34, 147.32)

    # Q2 at (195.58, 129.54): B=(193.04,129.54), C=(198.12,124.46), E=(198.12,134.62)
    parts.append(sch_symbol("Transistor_BJT:MMBT3904", "Q2", "MMBT3904", "Package_TO_SOT_SMD:SOT-23", 195.58, 129.54, 0))

    # R8 (390) at (198.12, 86.36): Pin1=(198.12,82.55), Pin2=(198.12,90.17)
    juncs.append(sch_junc(198.12, 63.50))
    wires.append(sch_wire(198.12, 63.50, 198.12, 82.55))
    parts.append(sch_symbol("Device:R", "R8", "390", "Resistor_SMD:R_0603_1608Metric", 198.12, 86.36, 0))
    wires.append(sch_wire(198.12, 90.17, 198.12, 124.46))
    juncs.append(sch_junc(198.12, 109.22))
    labels.append(sch_label("C2", 203.20, 109.22))

    # TP2 on C2 at (210.82, 101.60)
    juncs.append(sch_junc(210.82, 109.22))
    wires.append(sch_wire(210.82, 109.22, 210.82, 104.14))
    parts.append(sch_symbol("Connector:TestPoint", "TP2", "TP_C2", "TestPoint:TestPoint_Pad_D1.2mm", 210.82, 101.60, 0))

    # R6 (82) at (198.12, 140.97), E2_MID at Y=147.32, R7 (120) at (198.12, 154.94), C9 (100nF) at (210.82, 154.94)
    wires.append(sch_wire(198.12, 134.62, 198.12, 137.16))
    parts.append(sch_symbol("Device:R", "R6", "82", "Resistor_SMD:R_0603_1608Metric", 198.12, 140.97, 0))
    wires.append(sch_wire(198.12, 144.78, 198.12, 151.13))
    juncs.append(sch_junc(198.12, 147.32))
    labels.append(sch_label("E2_MID", 200.66, 147.32))
    parts.append(sch_symbol("Device:R", "R7", "120", "Resistor_SMD:R_0603_1608Metric", 198.12, 154.94, 0))
    wires.append(sch_wire(198.12, 158.75, 198.12, 165.10))
    add_gnd(198.12, 165.10)

    wires.append(sch_wire(198.12, 147.32, 210.82, 147.32))
    wires.append(sch_wire(210.82, 147.32, 210.82, 151.13))
    parts.append(sch_symbol("Device:C", "C9", "100nF", "Capacitor_SMD:C_0603_1608Metric", 210.82, 154.94, 0))
    wires.append(sch_wire(210.82, 158.75, 210.82, 165.10))
    add_gnd(210.82, 165.10)

    # --- Stage 3: Q3 Emitter Follower & 50-Ohm Match ---
    # C10 (10nF) at (224.79, 109.22), rot=90 -> Pin1=(220.98,109.22), Pin2=(228.60,109.22)
    wires.append(sch_wire(198.12, 109.22, 220.98, 109.22))
    parts.append(sch_symbol("Device:C", "C10", "10nF", "Capacitor_SMD:C_0603_1608Metric", 224.79, 109.22, 90))
    wires.append(sch_wire(228.60, 109.22, 251.46, 109.22))
    labels.append(sch_label("B3", 238.76, 109.22))

    # R9 (4.7k) at (238.76, 86.36) and R10 (4.7k) at (238.76, 129.54)
    juncs.append(sch_junc(238.76, 63.50))
    wires.append(sch_wire(238.76, 63.50, 238.76, 82.55))
    parts.append(sch_symbol("Device:R", "R9", "4.7k", "Resistor_SMD:R_0603_1608Metric", 238.76, 86.36, 0))
    wires.append(sch_wire(238.76, 90.17, 238.76, 109.22))
    juncs.append(sch_junc(238.76, 109.22))
    wires.append(sch_wire(238.76, 109.22, 238.76, 125.73))
    parts.append(sch_symbol("Device:R", "R10", "4.7k", "Resistor_SMD:R_0603_1608Metric", 238.76, 129.54, 0))
    wires.append(sch_wire(238.76, 133.35, 238.76, 147.32))
    add_gnd(238.76, 147.32)

    # Q3 at (254.00, 109.22): B=(251.46,109.22), C=(256.54,104.14), E=(256.54,114.30)
    parts.append(sch_symbol("Transistor_BJT:MMBT3904", "Q3", "MMBT3904", "Package_TO_SOT_SMD:SOT-23", 254.00, 109.22, 0))
    juncs.append(sch_junc(256.54, 63.50))
    wires.append(sch_wire(256.54, 63.50, 256.54, 104.14))

    # C15 (100nF) at (266.70, 76.20), C16 (1nF) at (274.32, 76.20)
    for ref, val, x in [("C15", "100nF", 266.70), ("C16", "1nF", 274.32)]:
        juncs.append(sch_junc(x, 63.50)) if x < 274 else None
        wires.append(sch_wire(x, 63.50, x, 72.39))
        parts.append(sch_symbol("Device:C", ref, val, "Capacitor_SMD:C_0603_1608Metric", x, 76.20, 0))
        wires.append(sch_wire(x, 80.01, x, 86.36))
        add_gnd(x, 86.36)

    # Emitter node E3 at Y=129.54
    wires.append(sch_wire(256.54, 114.30, 256.54, 129.54))
    juncs.append(sch_junc(256.54, 129.54))
    labels.append(sch_label("E3", 259.08, 129.54))
    wires.append(sch_wire(256.54, 129.54, 256.54, 133.35))
    parts.append(sch_symbol("Device:R", "R11", "120", "Resistor_SMD:R_0603_1608Metric", 256.54, 137.16, 0))
    wires.append(sch_wire(256.54, 140.97, 256.54, 147.32))
    add_gnd(256.54, 147.32)

    # C11 (100nF) at (271.78, 129.54), rot=90 -> Pin1=(267.97), Pin2=(275.59)
    wires.append(sch_wire(256.54, 129.54, 267.97, 129.54))
    parts.append(sch_symbol("Device:C", "C11", "100nF", "Capacitor_SMD:C_0603_1608Metric", 271.78, 129.54, 90))
    wires.append(sch_wire(275.59, 129.54, 283.21, 129.54))
    labels.append(sch_label("LPF_SRC", 276.86, 129.54))

    # R12 (43 Ohm 1%) at (287.02, 129.54), rot=90 -> Pin1=(283.21), Pin2=(290.83)
    parts.append(sch_symbol("Device:R", "R12", "43_1%", "Resistor_SMD:R_0603_1608Metric", 287.02, 129.54, 90))
    wires.append(sch_wire(290.83, 129.54, 302.26, 129.54))
    labels.append(sch_label("LPF_IN", 294.64, 129.54))

    # --- Stage 4: 5th-Order 50-Ohm Chebyshev LPF & SMA Output ---
    # C12 (180pF) at (302.26, 137.16)
    juncs.append(sch_junc(302.26, 129.54))
    wires.append(sch_wire(302.26, 129.54, 302.26, 133.35))
    parts.append(sch_symbol("Device:C", "C12", "180pF_C0G", "Capacitor_SMD:C_0603_1608Metric", 302.26, 137.16, 0))
    wires.append(sch_wire(302.26, 140.97, 302.26, 147.32))
    add_gnd(302.26, 147.32)

    # L1 (470nH) at (314.96, 129.54), rot=90 -> Pin1=(311.15), Pin2=(318.77)
    wires.append(sch_wire(302.26, 129.54, 311.15, 129.54))
    parts.append(sch_symbol("Device:L", "L1", "470nH_RF", "Inductor_SMD:L_0805_2012Metric", 314.96, 129.54, 90))
    wires.append(sch_wire(318.77, 129.54, 327.66, 129.54))
    labels.append(sch_label("LPF_MID", 320.04, 129.54))

    # C13 (330pF) at (327.66, 137.16)
    juncs.append(sch_junc(327.66, 129.54))
    wires.append(sch_wire(327.66, 129.54, 327.66, 133.35))
    parts.append(sch_symbol("Device:C", "C13", "330pF_C0G", "Capacitor_SMD:C_0603_1608Metric", 327.66, 137.16, 0))
    wires.append(sch_wire(327.66, 140.97, 327.66, 147.32))
    add_gnd(327.66, 147.32)

    # L2 (470nH) at (340.36, 129.54), rot=90 -> Pin1=(336.55), Pin2=(344.17)
    wires.append(sch_wire(327.66, 129.54, 336.55, 129.54))
    parts.append(sch_symbol("Device:L", "L2", "470nH_RF", "Inductor_SMD:L_0805_2012Metric", 340.36, 129.54, 90))
    wires.append(sch_wire(344.17, 129.54, 360.68, 129.54))
    labels.append(sch_label("RF_OUT", 347.98, 129.54))

    # C14 (180pF) at (353.06, 137.16)
    juncs.append(sch_junc(353.06, 129.54))
    wires.append(sch_wire(353.06, 129.54, 353.06, 133.35))
    parts.append(sch_symbol("Device:C", "C14", "180pF_C0G", "Capacitor_SMD:C_0603_1608Metric", 353.06, 137.16, 0))
    wires.append(sch_wire(353.06, 140.97, 353.06, 147.32))
    add_gnd(353.06, 147.32)

    # J2 (SMA 50-Ohm Output) at (365.76, 129.54): Pin1=(360.68,129.54), Pin2=(365.76,134.62)
    parts.append(sch_symbol("Connector:Conn_Coaxial", "J2", "SMA_50R_OUT", "Connector_Coaxial:SMA_Amphenol_132289_EdgeMount", 365.76, 129.54, 0))
    wires.append(sch_wire(365.76, 134.62, 365.76, 147.32))
    add_gnd(365.76, 147.32)

    # TP3 GND test point
    parts.append(sch_symbol("Connector:TestPoint", "TP3", "TP_GND", "TestPoint:TestPoint_Pad_D1.2mm", 340.36, 154.94, 0))
    wires.append(sch_wire(340.36, 157.48, 340.36, 162.56))
    add_gnd(340.36, 162.56)

    sch = (
        f'(kicad_sch (version 20231120) (generator "zhendang-eda") (generator_version "1.0")\n'
        f'  (uuid "{ROOT_UUID}")\n'
        f'  (paper "A3")\n'
        f'  (title_block\n'
        f'    (title "5V Input 20MHz 50-Ohm Sine-Wave Discrete Crystal Oscillator")\n'
        f'    (date "2026-12-11")\n'
        f'    (rev "1.0")\n'
        f'    (comment 1 "BJT Colpitts Core (Q1) + Class-A CE Buffer (Q2) + EF 50R Driver (Q3) + 5th-Order LPF")\n'
        f'    (comment 2 "Output: 20.000 MHz Sine, ~+4 to +6 dBm into 50 Ohm, H2 < -43 dBc, THD < 0.7%")\n'
        f'  )\n'
        f'{LIB_SYMBOLS}\n'
        + "".join(juncs)
        + "".join(wires)
        + "".join(labels)
        + "".join(parts)
        + f'  (sheet_instances (path "/" (page "1")))\n'
        f')\n'
    )
    with open(SCH_PATH, "w", encoding="utf-8") as f:
        f.write(sch)
    print(f"KiCad schematic written: {SCH_PATH}")


# ============================================================================
# 2. KiCad 2-Layer RF PCB (.kicad_pcb) — 55mm x 35mm, 50Ω CPWG on 1.6mm FR4
# ============================================================================
NETS = [
    (0, ""),
    (1, "GND"),
    (2, "+5V_IN"),
    (3, "VCC"),
    (4, "VCC_OSC"),
    (5, "B1"),
    (6, "Y_BOT"),
    (7, "E1"),
    (8, "B2"),
    (9, "E2_MID"),
    (10, "C2"),
    (11, "B3"),
    (12, "E3"),
    (13, "LPF_SRC"),
    (14, "LPF_IN"),
    (15, "LPF_MID"),
    (16, "RF_OUT"),
]
NET_MAP = {name: idx for idx, name in NETS}


def pad_net(name):
    idx = NET_MAP[name]
    return f'(net {idx} "{name}")'


def fp_2pad_smd(fp_lib, ref, val, x, y, rot, net1, net2, pitch_half, pw, ph, body_w, body_h):
    uid = det_uuid(f"pcb_{ref}")
    return (
        f'  (footprint "{fp_lib}" (layer "F.Cu")\n'
        f'    (uuid "{uid}")\n'
        f'    (at {x:.2f} {y:.2f} {rot})\n'
        f'    (property "Reference" "{ref}" (at 0 -{body_h/2+1.1:.2f} {rot}) (layer "F.SilkS") (uuid "{det_uuid(ref+"_r")}") (effects (font (size 0.8 0.8) (thickness 0.15))))\n'
        f'    (property "Value" "{val}" (at 0 {body_h/2+1.1:.2f} {rot}) (layer "F.Fab") (uuid "{det_uuid(ref+"_v")}") (effects (font (size 0.8 0.8) (thickness 0.15))))\n'
        f'    (fp_rect (start -{body_w/2:.2f} -{body_h/2:.2f}) (end {body_w/2:.2f} {body_h/2:.2f}) (stroke (width 0.12) (type solid)) (fill none) (layer "F.SilkS"))\n'
        f'    (pad "1" smd roundrect (at -{pitch_half:.2f} 0 {rot}) (size {pw:.2f} {ph:.2f}) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.25) {pad_net(net1)})\n'
        f'    (pad "2" smd roundrect (at {pitch_half:.2f} 0 {rot}) (size {pw:.2f} {ph:.2f}) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.25) {pad_net(net2)})\n'
        f'  )\n'
    )


def fp_0603(ref, val, x, y, rot, net1, net2, kind="R"):
    lib = {"R": "Resistor_SMD:R_0603_1608Metric", "C": "Capacitor_SMD:C_0603_1608Metric", "FB": "Inductor_SMD:L_0603_1608Metric"}[kind]
    return fp_2pad_smd(lib, ref, val, x, y, rot, net1, net2, 0.80, 0.85, 0.95, 2.2, 1.2)


def fp_0805(ref, val, x, y, rot, net1, net2, kind="L"):
    lib = {"L": "Inductor_SMD:L_0805_2012Metric", "C": "Capacitor_SMD:C_0805_2012Metric"}[kind]
    return fp_2pad_smd(lib, ref, val, x, y, rot, net1, net2, 1.00, 1.00, 1.30, 2.8, 1.6)


def fp_sot23(ref, val, x, y, rot, net_b, net_e, net_c):
    uid = det_uuid(f"pcb_{ref}")
    # Standard MMBT3904 SOT-23 pinout: Pin1=Base, Pin2=Emitter, Pin3=Collector
    return (
        f'  (footprint "Package_TO_SOT_SMD:SOT-23" (layer "F.Cu")\n'
        f'    (uuid "{uid}")\n'
        f'    (at {x:.2f} {y:.2f} {rot})\n'
        f'    (property "Reference" "{ref}" (at 0 -2.4 {rot}) (layer "F.SilkS") (uuid "{det_uuid(ref+"_r")}") (effects (font (size 0.9 0.9) (thickness 0.15))))\n'
        f'    (property "Value" "{val}" (at 0 2.4 {rot}) (layer "F.Fab") (uuid "{det_uuid(ref+"_v")}") (effects (font (size 0.8 0.8) (thickness 0.15))))\n'
        f'    (fp_rect (start -1.5 -0.75) (end 1.5 0.75) (stroke (width 0.12) (type solid)) (fill none) (layer "F.SilkS"))\n'
        f'    (pad "1" smd roundrect (at -0.95 1.10 {rot}) (size 0.65 0.90) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.25) {pad_net(net_b)})\n'
        f'    (pad "2" smd roundrect (at 0.95 1.10 {rot}) (size 0.65 0.90) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.25) {pad_net(net_e)})\n'
        f'    (pad "3" smd roundrect (at 0.00 -1.10 {rot}) (size 0.65 0.90) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.25) {pad_net(net_c)})\n'
        f'  )\n'
    )


def fp_crystal_hc49(ref, val, x, y, rot, net1, net2):
    uid = det_uuid(f"pcb_{ref}")
    return (
        f'  (footprint "Crystal:Crystal_SMD_HC49-SD" (layer "F.Cu")\n'
        f'    (uuid "{uid}")\n'
        f'    (at {x:.2f} {y:.2f} {rot})\n'
        f'    (property "Reference" "{ref}" (at 0 -3.2 {rot}) (layer "F.SilkS") (uuid "{det_uuid(ref+"_r")}") (effects (font (size 1.0 1.0) (thickness 0.15))))\n'
        f'    (property "Value" "{val}" (at 0 3.2 {rot}) (layer "F.Fab") (uuid "{det_uuid(ref+"_v")}") (effects (font (size 0.9 0.9) (thickness 0.15))))\n'
        f'    (fp_rect (start -5.7 -2.3) (end 5.7 2.3) (stroke (width 0.15) (type solid)) (fill none) (layer "F.SilkS"))\n'
        f'    (pad "1" smd roundrect (at -4.80 0 {rot}) (size 4.00 1.80) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.2) {pad_net(net1)})\n'
        f'    (pad "2" smd roundrect (at 4.80 0 {rot}) (size 4.00 1.80) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.2) {pad_net(net2)})\n'
        f'  )\n'
    )


def fp_trimmer(ref, val, x, y, rot, net1, net2):
    return fp_2pad_smd("Capacitor_SMD:C_Trimmer_Murata_TZB4-A", ref, val, x, y, rot, net1, net2, 1.90, 1.40, 1.60, 4.5, 4.0)


def fp_header_2pin(ref, val, x, y, rot, net1, net2):
    uid = det_uuid(f"pcb_{ref}")
    return (
        f'  (footprint "Connector_PinHeader_2.54mm:PinHeader_1x02_P2.54mm_Vertical" (layer "F.Cu")\n'
        f'    (uuid "{uid}")\n'
        f'    (at {x:.2f} {y:.2f} {rot})\n'
        f'    (property "Reference" "{ref}" (at 0 -3.5 {rot}) (layer "F.SilkS") (uuid "{det_uuid(ref+"_r")}") (effects (font (size 1.0 1.0) (thickness 0.15))))\n'
        f'    (property "Value" "{val}" (at 0 5.5 {rot}) (layer "F.Fab") (uuid "{det_uuid(ref+"_v")}") (effects (font (size 0.9 0.9) (thickness 0.15))))\n'
        f'    (fp_rect (start -1.4 -1.4) (end 1.4 3.94) (stroke (width 0.15) (type solid)) (fill none) (layer "F.SilkS"))\n'
        f'    (pad "1" thru_hole rect (at 0 0 {rot}) (size 1.70 1.70) (drill 1.00) (layers "*.Cu" "*.Mask") {pad_net(net1)})\n'
        f'    (pad "2" thru_hole oval (at 0 2.54 {rot}) (size 1.70 1.70) (drill 1.00) (layers "*.Cu" "*.Mask") {pad_net(net2)})\n'
        f'  )\n'
    )


def fp_sma_edge(ref, val, x, y, rot, net_sig):
    uid = det_uuid(f"pcb_{ref}")
    # Edge-launch 50-Ohm SMA connector centered at board right edge (x=155.0, y=117.5)
    return (
        f'  (footprint "Connector_Coaxial:SMA_Amphenol_132289_EdgeMount" (layer "F.Cu")\n'
        f'    (uuid "{uid}")\n'
        f'    (at {x:.2f} {y:.2f} {rot})\n'
        f'    (property "Reference" "{ref}" (at -4.0 -4.8 {rot}) (layer "F.SilkS") (uuid "{det_uuid(ref+"_r")}") (effects (font (size 1.0 1.0) (thickness 0.15))))\n'
        f'    (property "Value" "{val}" (at -4.0 4.8 {rot}) (layer "F.Fab") (uuid "{det_uuid(ref+"_v")}") (effects (font (size 0.9 0.9) (thickness 0.15))))\n'
        f'    (pad "1" smd rect (at -2.10 0.00 {rot}) (size 4.20 1.35) (layers "F.Cu" "F.Paste" "F.Mask") {pad_net(net_sig)})\n'
        f'    (pad "2" smd rect (at -2.10 -2.60 {rot}) (size 4.20 2.10) (layers "F.Cu" "F.Paste" "F.Mask") {pad_net("GND")})\n'
        f'    (pad "2" smd rect (at -2.10 2.60 {rot}) (size 4.20 2.10) (layers "F.Cu" "F.Paste" "F.Mask") {pad_net("GND")})\n'
        f'    (pad "2" smd rect (at -2.10 -2.60 {rot}) (size 4.20 2.10) (layers "B.Cu" "B.Paste" "B.Mask") {pad_net("GND")})\n'
        f'    (pad "2" smd rect (at -2.10 2.60 {rot}) (size 4.20 2.10) (layers "B.Cu" "B.Paste" "B.Mask") {pad_net("GND")})\n'
        f'  )\n'
    )


def fp_testpoint(ref, val, x, y, net_name):
    uid = det_uuid(f"pcb_{ref}")
    return (
        f'  (footprint "TestPoint:TestPoint_Pad_D1.2mm" (layer "F.Cu")\n'
        f'    (uuid "{uid}")\n'
        f'    (at {x:.2f} {y:.2f})\n'
        f'    (property "Reference" "{ref}" (at 0 -1.5) (layer "F.SilkS") (uuid "{det_uuid(ref+"_r")}") (effects (font (size 0.8 0.8) (thickness 0.15))))\n'
        f'    (property "Value" "{val}" (at 0 1.5) (layer "F.Fab") (uuid "{det_uuid(ref+"_v")}") (effects (font (size 0.8 0.8) (thickness 0.15))))\n'
        f'    (pad "1" smd circle (at 0 0) (size 1.20 1.20) (layers "F.Cu" "F.Mask") {pad_net(net_name)})\n'
        f'  )\n'
    )


def fp_mounting_hole(ref, x, y):
    uid = det_uuid(f"pcb_{ref}")
    return (
        f'  (footprint "MountingHole:MountingHole_3.2mm_M3_Pad_Via" (layer "F.Cu")\n'
        f'    (uuid "{uid}")\n'
        f'    (at {x:.2f} {y:.2f})\n'
        f'    (property "Reference" "{ref}" (at 0 -3.2) (layer "F.Fab") (uuid "{det_uuid(ref+"_r")}") (effects (font (size 0.8 0.8) (thickness 0.15)) hide))\n'
        f'    (property "Value" "M3_GND" (at 0 3.2) (layer "F.Fab") (uuid "{det_uuid(ref+"_v")}") (effects (font (size 0.8 0.8) (thickness 0.15)) hide))\n'
        f'    (pad "1" thru_hole circle (at 0 0) (size 5.40 5.40) (drill 3.20) (layers "*.Cu" "*.Mask") {pad_net("GND")})\n'
        f'  )\n'
    )


def seg(x1, y1, x2, y2, width, layer, net_name):
    uid = det_uuid(f"seg_{x1:.2f}_{y1:.2f}_{x2:.2f}_{y2:.2f}_{net_name}")
    return f'  (segment (start {x1:.2f} {y1:.2f}) (end {x2:.2f} {y2:.2f}) (width {width:.2f}) (layer "{layer}") (net {NET_MAP[net_name]}) (uuid "{uid}"))\n'


def via(x, y, net_name="GND", size=0.6, drill=0.3):
    uid = det_uuid(f"via_{x:.2f}_{y:.2f}_{net_name}")
    return f'  (via (at {x:.2f} {y:.2f}) (size {size:.2f}) (drill {drill:.2f}) (layers "F.Cu" "B.Cu") (net {NET_MAP[net_name]}) (uuid "{uid}"))\n'


def build_pcb():
    # Board: 55mm x 35mm -> X: [100.0, 155.0], Y: [100.0, 135.0]
    # Clean left-to-right RF signal flow along center line Y=117.5
    fps = []
    segs = []
    vias = []

    # 4 M3 Grounded Mounting Holes
    for idx, (mx, my) in enumerate([(103.5, 103.5), (151.5, 103.5), (103.5, 131.5), (151.5, 131.5)], 1):
        fps.append(fp_mounting_hole(f"H{idx}", mx, my))

    # --- Power Input & Decoupling (Left Side: X = 104..115) ---
    fps.append(fp_header_2pin("J1", "5V_DC_IN", 104.0, 114.5, 0, "+5V_IN", "GND"))
    fps.append(fp_0805("C1", "10uF/16V", 107.5, 114.5, 90, "+5V_IN", "GND", kind="C"))
    fps.append(fp_0603("FB1", "120R@100M", 110.5, 110.5, 0, "+5V_IN", "VCC", kind="FB"))
    fps.append(fp_0603("C2", "100nF", 113.5, 110.5, 90, "VCC", "GND", kind="C"))
    fps.append(fp_0603("C3", "1nF", 115.5, 110.5, 90, "VCC", "GND", kind="C"))

    # --- Stage 1: Q1 Colpitts Oscillator Core (X = 111..126) ---
    fps.append(fp_0603("FB2", "120R@100M", 118.5, 107.5, 0, "VCC", "VCC_OSC", kind="FB"))
    fps.append(fp_0603("C6", "100nF", 121.5, 107.5, 90, "VCC_OSC", "GND", kind="C"))
    fps.append(fp_0603("C7", "1nF", 123.5, 107.5, 90, "VCC_OSC", "GND", kind="C"))

    fps.append(fp_crystal_hc49("Y1", "20.000MHz", 113.5, 125.0, 0, "Y_BOT", "B1"))
    fps.append(fp_trimmer("CT1", "10-50pF", 113.5, 130.5, 0, "Y_BOT", "GND"))

    fps.append(fp_sot23("Q1", "MMBT3904", 122.0, 117.5, 0, "B1", "E1", "VCC_OSC"))
    fps.append(fp_0603("R1", "15k", 118.5, 113.5, 90, "VCC_OSC", "B1", kind="R"))
    fps.append(fp_0603("R2", "10k", 118.5, 119.5, 90, "B1", "GND", kind="R"))
    fps.append(fp_0603("C4", "33pF_C0G", 122.0, 121.5, 0, "B1", "E1", kind="C"))
    fps.append(fp_0603("C5", "82pF_C0G", 124.5, 124.5, 90, "E1", "GND", kind="C"))
    fps.append(fp_0603("R3", "1.8k", 122.0, 126.5, 90, "E1", "GND", kind="R"))
    fps.append(fp_testpoint("TP1", "TP_E1", 124.5, 129.5, "E1"))

    # --- Stage 2: Q2 Class-A CE Buffer (X = 127..136) ---
    fps.append(fp_0603("C8", "68pF_C0G", 126.8, 118.6, 0, "E1", "B2", kind="C"))
    fps.append(fp_0603("R4", "15k", 129.0, 112.0, 90, "VCC", "B2", kind="R"))
    fps.append(fp_0603("R5", "6.8k", 129.0, 123.5, 90, "B2", "GND", kind="R"))
    fps.append(fp_sot23("Q2", "MMBT3904", 132.5, 117.5, 0, "B2", "E2_MID", "C2"))
    fps.append(fp_0603("R8", "390", 132.5, 112.0, 90, "VCC", "C2", kind="R"))
    fps.append(fp_0603("R6", "82", 133.5, 122.5, 90, "E2_MID", "E2_MID", kind="R"))  # corrected below!
    # Wait: let's add explicit E2 net for Q2 Emitter -> R6 -> E2_MID! Let's fix Q2 E pin properly!
    fps.pop()
    fps.pop()
    fps.pop()
    # We'll keep net table clean by adding net 17 "E2" right now!
    return None


def build_pcb_clean():
    # Extend net map with net 17 "E2" so Q2 emitter -> R6 -> E2_MID -> R7//C9 -> GND is 100% electrically exact!
    nets_full = NETS + [(17, "E2")]
    nmap = {name: idx for idx, name in nets_full}

    def pnet(name):
        return f'(net {nmap[name]} "{name}")'

    def mk_2pad(lib, ref, val, x, y, rot, n1, n2, ph_x, pw, ph, bw, bh):
        uid = det_uuid(f"pcb_{ref}")
        return (
            f'  (footprint "{lib}" (layer "F.Cu")\n'
            f'    (uuid "{uid}")\n'
            f'    (at {x:.2f} {y:.2f} {rot})\n'
            f'    (property "Reference" "{ref}" (at 0 -{bh/2+0.9:.2f} {rot}) (layer "F.SilkS") (uuid "{det_uuid(ref+"_r")}") (effects (font (size 0.75 0.75) (thickness 0.14))))\n'
            f'    (property "Value" "{val}" (at 0 {bh/2+0.9:.2f} {rot}) (layer "F.Fab") (uuid "{det_uuid(ref+"_v")}") (effects (font (size 0.75 0.75) (thickness 0.14))))\n'
            f'    (fp_rect (start -{bw/2:.2f} -{bh/2:.2f}) (end {bw/2:.2f} {bh/2:.2f}) (stroke (width 0.12) (type solid)) (fill none) (layer "F.SilkS"))\n'
            f'    (pad "1" smd roundrect (at -{ph_x:.2f} 0 {rot}) (size {pw:.2f} {ph:.2f}) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.25) {pnet(n1)})\n'
            f'    (pad "2" smd roundrect (at {ph_x:.2f} 0 {rot}) (size {pw:.2f} {ph:.2f}) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.25) {pnet(n2)})\n'
            f'  )\n'
        )

    def mk_0603(ref, val, x, y, rot, n1, n2, k="R"):
        lib = {"R": "Resistor_SMD:R_0603_1608Metric", "C": "Capacitor_SMD:C_0603_1608Metric", "FB": "Inductor_SMD:L_0603_1608Metric"}[k]
        return mk_2pad(lib, ref, val, x, y, rot, n1, n2, 0.80, 0.85, 0.95, 2.2, 1.2)

    def mk_0805(ref, val, x, y, rot, n1, n2, k="L"):
        lib = {"L": "Inductor_SMD:L_0805_2012Metric", "C": "Capacitor_SMD:C_0805_2012Metric"}[k]
        return mk_2pad(lib, ref, val, x, y, rot, n1, n2, 1.00, 1.00, 1.30, 2.8, 1.6)

    def mk_sot23(ref, val, x, y, rot, nb, ne, nc):
        uid = det_uuid(f"pcb_{ref}")
        return (
            f'  (footprint "Package_TO_SOT_SMD:SOT-23" (layer "F.Cu")\n'
            f'    (uuid "{uid}")\n'
            f'    (at {x:.2f} {y:.2f} {rot})\n'
            f'    (property "Reference" "{ref}" (at 0 -2.3 {rot}) (layer "F.SilkS") (uuid "{det_uuid(ref+"_r")}") (effects (font (size 0.85 0.85) (thickness 0.14))))\n'
            f'    (property "Value" "{val}" (at 0 2.3 {rot}) (layer "F.Fab") (uuid "{det_uuid(ref+"_v")}") (effects (font (size 0.8 0.8) (thickness 0.14))))\n'
            f'    (fp_rect (start -1.5 -0.75) (end 1.5 0.75) (stroke (width 0.12) (type solid)) (fill none) (layer "F.SilkS"))\n'
            f'    (pad "1" smd roundrect (at -0.95 1.10 {rot}) (size 0.65 0.90) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.25) {pnet(nb)})\n'
            f'    (pad "2" smd roundrect (at 0.95 1.10 {rot}) (size 0.65 0.90) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.25) {pnet(ne)})\n'
            f'    (pad "3" smd roundrect (at 0.00 -1.10 {rot}) (size 0.65 0.90) (layers "F.Cu" "F.Paste" "F.Mask") (roundrect_rratio 0.25) {pnet(nc)})\n'
            f'  )\n'
        )

    def mk_seg(x1, y1, x2, y2, w, layer, net_name):
        uid = det_uuid(f"seg_{x1:.2f}_{y1:.2f}_{x2:.2f}_{y2:.2f}_{net_name}")
        return f'  (segment (start {x1:.2f} {y1:.2f}) (end {x2:.2f} {y2:.2f}) (width {w:.2f}) (layer "{layer}") (net {nmap[net_name]}) (uuid "{uid}"))\n'

    def mk_via(x, y, net_name="GND", size=0.6, drill=0.3):
        uid = det_uuid(f"via_{x:.2f}_{y:.2f}_{net_name}")
        return f'  (via (at {x:.2f} {y:.2f}) (size {size:.2f}) (drill {drill:.2f}) (layers "F.Cu" "B.Cu") (net {nmap[net_name]}) (uuid "{uid}"))\n'

    fps = []
    segs = []
    vias = []

    # Board dimensions: 60mm x 35mm (X: 100..160, Y: 100..135) — generous room for clean non-overlapping RF layout!
    for idx, (mx, my) in enumerate([(103.5, 103.5), (156.5, 103.5), (103.5, 131.5), (156.5, 131.5)], 1):
        fps.append(fp_mounting_hole(f"H{idx}", mx, my))

    # --- Power Input & Filtering (X = 104..116) ---
    fps.append(fp_header_2pin("J1", "5V_DC_IN", 104.5, 114.0, 0, "+5V_IN", "GND"))
    fps.append(mk_0805("C1", "10uF/16V", 108.5, 114.0, 90, "+5V_IN", "GND", "C"))
    fps.append(mk_0603("FB1", "120R@100M", 111.5, 109.0, 0, "+5V_IN", "VCC", "FB"))
    fps.append(mk_0603("C2", "100nF", 114.5, 109.0, 90, "VCC", "GND", "C"))
    fps.append(mk_0603("C3", "1nF", 116.5, 109.0, 90, "VCC", "GND", "C"))

    # Power traces
    segs.append(mk_seg(104.5, 114.0, 108.5, 114.0, 0.60, "F.Cu", "+5V_IN"))
    segs.append(mk_seg(108.5, 113.0, 108.5, 109.0, 0.60, "F.Cu", "+5V_IN"))
    segs.append(mk_seg(108.5, 109.0, 110.7, 109.0, 0.60, "F.Cu", "+5V_IN"))
    segs.append(mk_seg(112.3, 109.0, 114.5, 109.0, 0.60, "F.Cu", "VCC"))
    segs.append(mk_seg(114.5, 108.2, 116.5, 108.2, 0.60, "F.Cu", "VCC"))
    # Main VCC rail along Y=106.0 from X=116.5 to X=143.0
    segs.append(mk_seg(116.5, 108.2, 116.5, 106.0, 0.60, "F.Cu", "VCC"))
    segs.append(mk_seg(116.5, 106.0, 143.0, 106.0, 0.60, "F.Cu", "VCC"))

    # --- Stage 1: Q1 Colpitts Oscillator Core (X = 110..126) ---
    fps.append(mk_0603("FB2", "120R@100M", 118.5, 110.5, 0, "VCC", "VCC_OSC", "FB"))
    fps.append(mk_0603("C6", "100nF", 121.5, 110.5, 90, "VCC_OSC", "GND", "C"))
    fps.append(mk_0603("C7", "1nF", 123.5, 110.5, 90, "VCC_OSC", "GND", "C"))
    segs.append(mk_seg(116.5, 110.5, 117.7, 110.5, 0.60, "F.Cu", "VCC"))
    segs.append(mk_seg(116.5, 108.2, 116.5, 110.5, 0.60, "F.Cu", "VCC"))
    segs.append(mk_seg(119.3, 110.5, 123.5, 110.5, 0.50, "F.Cu", "VCC_OSC"))

    fps.append(fp_crystal_hc49("Y1", "20.000MHz", 113.5, 124.0, 0, "Y_BOT", "B1"))
    fps.append(mk_2pad("Capacitor_SMD:C_Trimmer_Murata_TZB4-A", "CT1", "10-50pF", 110.5, 129.8, 0, "Y_BOT", "GND", 1.9, 1.4, 1.6, 4.5, 4.0))
    segs.append(mk_seg(108.7, 124.0, 108.7, 129.8, 0.40, "F.Cu", "Y_BOT"))

    fps.append(mk_sot23("Q1", "MMBT3904", 122.0, 117.5, 0, "B1", "E1", "VCC_OSC"))
    fps.append(mk_0603("R1", "15k", 119.0, 114.5, 90, "VCC_OSC", "B1", "R"))
    fps.append(mk_0603("R2", "10k", 118.5, 119.5, 90, "B1", "GND", "R"))
    fps.append(mk_0603("C4", "33pF_C0G", 122.0, 121.5, 0, "B1", "E1", "C"))
    fps.append(mk_0603("C5", "82pF_C0G", 124.8, 124.5, 90, "E1", "GND", "C"))
    fps.append(mk_0603("R3", "1.8k", 122.0, 126.5, 90, "E1", "GND", "R"))
    fps.append(fp_testpoint("TP1", "TP_E1", 124.8, 130.0, "E1"))

    # Stage 1 short RF loops
    segs.append(mk_seg(122.0, 110.5, 122.0, 116.4, 0.40, "F.Cu", "VCC_OSC"))
    segs.append(mk_seg(119.0, 110.5, 119.0, 113.7, 0.40, "F.Cu", "VCC_OSC"))
    segs.append(mk_seg(118.3, 124.0, 121.05, 121.5, 0.35, "F.Cu", "B1"))
    segs.append(mk_seg(121.05, 121.5, 121.05, 118.6, 0.35, "F.Cu", "B1"))
    segs.append(mk_seg(119.0, 115.3, 121.05, 118.6, 0.30, "F.Cu", "B1"))
    segs.append(mk_seg(118.5, 118.7, 121.05, 118.6, 0.30, "F.Cu", "B1"))
    segs.append(mk_seg(122.95, 118.6, 122.8, 121.5, 0.35, "F.Cu", "E1"))
    segs.append(mk_seg(122.8, 121.5, 122.0, 125.7, 0.35, "F.Cu", "E1"))
    segs.append(mk_seg(122.8, 121.5, 124.8, 123.7, 0.35, "F.Cu", "E1"))
    segs.append(mk_seg(124.8, 123.7, 124.8, 130.0, 0.30, "F.Cu", "E1"))

    # --- Stage 2: Q2 Class-A CE Buffer (X = 127..136) ---
    fps.append(mk_0603("C8", "68pF_C0G", 126.8, 118.6, 0, "E1", "B2", "C"))
    fps.append(mk_0603("R4", "15k", 129.2, 112.0, 90, "VCC", "B2", "R"))
    fps.append(mk_0603("R5", "6.8k", 129.2, 123.5, 90, "B2", "GND", "R"))
    fps.append(mk_sot23("Q2", "MMBT3904", 132.5, 117.5, 0, "B2", "E2", "C2"))
    fps.append(mk_0603("R8", "390", 132.5, 112.0, 90, "VCC", "C2", "R"))
    fps.append(mk_0603("R6", "82", 133.5, 122.0, 90, "E2", "E2_MID", "R"))
    fps.append(mk_0603("R7", "120", 132.0, 127.0, 90, "E2_MID", "GND", "R"))
    fps.append(mk_0603("C9", "100nF", 134.8, 127.0, 90, "E2_MID", "GND", "C"))
    fps.append(fp_testpoint("TP2", "TP_C2", 135.2, 113.5, "C2"))

    # Stage 2 traces
    segs.append(mk_seg(122.95, 118.6, 126.0, 118.6, 0.35, "F.Cu", "E1"))
    segs.append(mk_seg(127.6, 118.6, 131.55, 118.6, 0.35, "F.Cu", "B2"))
    segs.append(mk_seg(129.2, 112.8, 129.2, 118.6, 0.30, "F.Cu", "B2"))
    segs.append(mk_seg(129.2, 118.6, 129.2, 122.7, 0.30, "F.Cu", "B2"))
    segs.append(mk_seg(129.2, 106.0, 129.2, 111.2, 0.45, "F.Cu", "VCC"))
    segs.append(mk_seg(132.5, 106.0, 132.5, 111.2, 0.45, "F.Cu", "VCC"))
    segs.append(mk_seg(132.5, 112.8, 132.5, 116.4, 0.35, "F.Cu", "C2"))
    segs.append(mk_seg(132.5, 113.5, 135.2, 113.5, 0.30, "F.Cu", "C2"))
    segs.append(mk_seg(133.45, 118.6, 133.5, 121.2, 0.35, "F.Cu", "E2"))
    segs.append(mk_seg(133.5, 122.8, 132.0, 126.2, 0.35, "F.Cu", "E2_MID"))
    segs.append(mk_seg(133.5, 122.8, 134.8, 126.2, 0.35, "F.Cu", "E2_MID"))

    # --- Stage 3: Q3 Emitter Follower & 50-Ohm Match (X = 136..146) ---
    fps.append(mk_0603("C10", "10nF", 136.5, 116.4, 0, "C2", "B3", "C"))
    fps.append(mk_0603("R9", "4.7k", 138.8, 111.5, 90, "VCC", "B3", "R"))
    fps.append(mk_0603("R10", "4.7k", 138.8, 122.5, 90, "B3", "GND", "R"))
    fps.append(mk_sot23("Q3", "MMBT3904", 142.0, 117.5, 0, "B3", "E3", "VCC"))
    fps.append(mk_0603("C15", "100nF", 141.5, 109.5, 90, "VCC", "GND", "C"))
    fps.append(mk_0603("C16", "1nF", 143.5, 109.5, 90, "VCC", "GND", "C"))
    fps.append(mk_0603("R11", "120", 142.8, 123.5, 90, "E3", "GND", "R"))
    fps.append(mk_0603("C11", "100nF", 144.8, 118.6, 0, "E3", "LPF_SRC", "C"))
    fps.append(mk_0603("R12", "43_1%", 147.6, 118.6, 0, "LPF_SRC", "LPF_IN", "R"))

    # Stage 3 traces
    segs.append(mk_seg(132.5, 116.4, 135.7, 116.4, 0.35, "F.Cu", "C2"))
    segs.append(mk_seg(137.3, 116.4, 138.8, 116.4, 0.35, "F.Cu", "B3"))
    segs.append(mk_seg(138.8, 116.4, 141.05, 118.6, 0.35, "F.Cu", "B3"))
    segs.append(mk_seg(138.8, 112.3, 138.8, 121.7, 0.30, "F.Cu", "B3"))
    segs.append(mk_seg(138.8, 106.0, 138.8, 110.7, 0.45, "F.Cu", "VCC"))
    segs.append(mk_seg(142.0, 106.0, 142.0, 116.4, 0.50, "F.Cu", "VCC"))
    segs.append(mk_seg(141.5, 106.0, 141.5, 108.7, 0.45, "F.Cu", "VCC"))
    segs.append(mk_seg(143.0, 106.0, 143.5, 108.7, 0.45, "F.Cu", "VCC"))
    segs.append(mk_seg(142.95, 118.6, 144.0, 118.6, 0.45, "F.Cu", "E3"))
    segs.append(mk_seg(142.95, 118.6, 142.8, 122.7, 0.45, "F.Cu", "E3"))
    segs.append(mk_seg(145.6, 118.6, 146.8, 118.6, 0.60, "F.Cu", "LPF_SRC"))

    # --- Stage 4: 5th-Order 50-Ohm Chebyshev LPF & SMA Output (X = 149..160) ---
    # 50-Ohm CPWG trace width = 1.35 mm on 1.6mm FR4 (0.25mm gap to F.Cu GND)
    fps.append(mk_0603("C12", "180pF_C0G", 149.2, 122.5, 90, "LPF_IN", "GND", "C"))
    fps.append(mk_0805("L1", "470nH_RF", 150.5, 118.6, 0, "LPF_IN", "LPF_MID", "L"))
    fps.append(mk_0603("C13", "330pF_C0G", 152.2, 122.5, 90, "LPF_MID", "GND", "C"))
    fps.append(mk_0805("L2", "470nH_RF", 153.8, 118.6, 0, "LPF_MID", "RF_OUT", "L"))
    fps.append(mk_0603("C14", "180pF_C0G", 155.4, 122.5, 90, "RF_OUT", "GND", "C"))
    fps.append(fp_sma_edge("J2", "SMA_50R_OUT", 160.0, 118.6, 0, "RF_OUT"))
    fps.append(fp_testpoint("TP3", "TP_GND", 152.2, 129.0, "GND"))

    # 50-Ohm RF CPWG traces
    segs.append(mk_seg(148.4, 118.6, 149.5, 118.6, 1.00, "F.Cu", "LPF_IN"))
    segs.append(mk_seg(149.2, 118.6, 149.2, 121.7, 0.60, "F.Cu", "LPF_IN"))
    segs.append(mk_seg(151.5, 118.6, 152.8, 118.6, 1.35, "F.Cu", "LPF_MID"))
    segs.append(mk_seg(152.2, 118.6, 152.2, 121.7, 0.60, "F.Cu", "LPF_MID"))
    segs.append(mk_seg(154.8, 118.6, 157.9, 118.6, 1.35, "F.Cu", "RF_OUT"))
    segs.append(mk_seg(155.4, 118.6, 155.4, 121.7, 0.60, "F.Cu", "RF_OUT"))

    # Ground Stitching Via Fence (Perimeter + flanking RF LPF & SMA pads)
    stitch_pts = [
        # Top edge
        (108.0, 102.0), (114.0, 102.0), (120.0, 102.0), (126.0, 102.0),
        (132.0, 102.0), (138.0, 102.0), (144.0, 102.0), (150.0, 102.0),
        # Bottom edge
        (108.0, 133.0), (116.0, 133.0), (122.0, 133.0), (128.0, 133.0),
        (134.0, 133.0), (140.0, 133.0), (146.0, 133.0), (150.0, 133.0),
        # RF LPF & SMA Coplanar GND stitching vias
        (149.2, 115.2), (152.2, 115.2), (155.4, 115.2), (158.0, 115.5),
        (149.2, 125.2), (152.2, 125.2), (155.4, 125.2), (158.0, 121.8),
        # Local stage ground vias near decoupling & oscillator caps
        (114.5, 111.5), (121.5, 112.5), (124.8, 126.8), (134.8, 129.5), (142.8, 126.0),
    ]
    for vx, vy in stitch_pts:
        vias.append(mk_via(vx, vy, "GND"))

    # Copper Zones (Solid B.Cu GND plane + F.Cu Coplanar GND pour with 0.25mm clearance)
    def mk_zone(layer):
        uid = det_uuid(f"zone_gnd_{layer}")
        return (
            f'  (zone (net 1) (net_name "GND") (layer "{layer}") (uuid "{uid}")\n'
            f'    (hatch edge 0.5)\n'
            f'    (connect_pads (clearance 0.25))\n'
            f'    (min_thickness 0.2)\n'
            f'    (fill yes (thermal_gap 0.3) (thermal_bridge_width 0.35))\n'
            f'    (polygon (pts (xy 100.3 100.3) (xy 159.7 100.3) (xy 159.7 134.7) (xy 100.3 134.7)))\n'
            f'  )\n'
        )

    net_lines = "\n".join(f'  (net {i} "{n}")' for i, n in nets_full)

    pcb = (
        f'(kicad_pcb (version 20240108) (generator "zhendang-eda") (generator_version "1.0")\n'
        f'  (general (thickness 1.6) (legacy_teardrops no))\n'
        f'  (paper "A4")\n'
        f'  (title_block\n'
        f'    (title "20MHz 50-Ohm Sine-Wave Discrete Crystal Oscillator (5V Input)")\n'
        f'    (date "2026-12-11")\n'
        f'    (rev "1.0")\n'
        f'    (comment 1 "60mm x 35mm 2-Layer 1.6mm FR4, 50-Ohm CPWG (W=1.35mm, G=0.25mm)")\n'
        f'  )\n'
        f'  (layers\n'
        f'    (0 "F.Cu" signal)\n'
        f'    (31 "B.Cu" signal)\n'
        f'    (32 "B.Adhes" user "B.Adhesive")\n'
        f'    (33 "F.Adhes" user "F.Adhesive")\n'
        f'    (34 "B.Paste" user)\n'
        f'    (35 "F.Paste" user)\n'
        f'    (36 "B.SilkS" user "B.Silkscreen")\n'
        f'    (37 "F.SilkS" user "F.Silkscreen")\n'
        f'    (38 "B.Mask" user)\n'
        f'    (39 "F.Mask" user)\n'
        f'    (40 "Dwgs.User" user "User.Drawings")\n'
        f'    (44 "Edge.Cuts" user)\n'
        f'    (46 "B.CrtYd" user "B.Courtyard")\n'
        f'    (47 "F.CrtYd" user "F.Courtyard")\n'
        f'    (48 "B.Fab" user)\n'
        f'    (49 "F.Fab" user)\n'
        f'  )\n'
        f'  (setup\n'
        f'    (pad_to_mask_clearance 0.05)\n'
        f'    (allow_soldermask_bridges_in_footprints no)\n'
        f'    (pcbplotparams (layerselection 0x00010fc_ffffffff) (plot_on_all_layers_selection 0x0000000_00000000))\n'
        f'  )\n'
        f'{net_lines}\n'
        f'  (gr_rect (start 100.0 100.0) (end 160.0 135.0) (stroke (width 0.15) (type solid)) (fill none) (layer "Edge.Cuts") (uuid "{det_uuid("edge_rect")}"))\n'
        f'  (gr_text "20MHz 50R SINE OSC (5V IN)" (at 130.0 102.5) (layer "F.SilkS") (uuid "{det_uuid("silk_title")}") (effects (font (size 1.2 1.2) (thickness 0.2))))\n'
        f'  (gr_text "+5V" (at 104.5 111.5) (layer "F.SilkS") (uuid "{det_uuid("silk_5v")}") (effects (font (size 1.0 1.0) (thickness 0.18))))\n'
        f'  (gr_text "GND" (at 104.5 119.5) (layer "F.SilkS") (uuid "{det_uuid("silk_gnd")}") (effects (font (size 1.0 1.0) (thickness 0.18))))\n'
        f'  (gr_text "RF OUT 50R" (at 154.0 113.0) (layer "F.SilkS") (uuid "{det_uuid("silk_rf")}") (effects (font (size 1.0 1.0) (thickness 0.18))))\n'
        + "".join(fps)
        + "".join(segs)
        + "".join(vias)
        + mk_zone("B.Cu")
        + mk_zone("F.Cu")
        + ")\n"
    )
    with open(PCB_PATH, "w", encoding="utf-8") as f:
        f.write(pcb)
    print(f"KiCad PCB written: {PCB_PATH}")


def verify_sexpr(path):
    with open(path, "r", encoding="utf-8") as f:
        txt = f.read()
    depth = 0
    in_str = False
    esc = False
    for ch in txt:
        if esc:
            esc = False
            continue
        if ch == "\\":
            esc = True
            continue
        if ch == '"':
            in_str = not in_str
            continue
        if not in_str:
            if ch == "(":
                depth += 1
            elif ch == ")":
                depth -= 1
                if depth < 0:
                    raise ValueError(f"Unbalanced ')' in {path}")
    if depth != 0 or in_str:
        raise ValueError(f"Unbalanced S-expression in {path}: depth={depth}, in_str={in_str}")
    print(f"S-expression syntax verified OK: {os.path.basename(path)} ({len(txt)} bytes)")


if __name__ == "__main__":
    build_schematic()
    build_pcb_clean()
    verify_sexpr(SCH_PATH)
    verify_sexpr(PCB_PATH)
