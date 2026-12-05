"""CCH-01 rev B - authoritative component / net model.

This module is the single source of truth for the generated KiCad schematic,
netlist, BOM and EasyEDA change spec.  Every pin -> net assignment is derived
from a datasheet pin table or a manufacturer reference circuit.  The citation
for each block is in the ``source`` field and in docs/design-evidence.md.

Nothing here is placed by hand: generate_schematic.py lays the parts out on a
grid and connects every pin with a short stub and a local label.  KiCad merges
the labels into nets, so the physical position is cosmetic only.
"""

# ---------------------------------------------------------------------------
# Symbol library
# ---------------------------------------------------------------------------
# style:
#   "2pin"  - vertical two-terminal part (R, C, L, D, ...)
#   "1pin"  - single terminal (test point, power flag)
#   "ic"    - rectangular body, pins split left/right
#
# pin tuple: (number, name, electrical_type)
# electrical_type is used for ERC: passive, power_in, power_out.
# Direction checking is intentionally relaxed; direction is verified in
# hardware/cch01-connections.md instead.

SYMBOLS = {}


def _two_pin(name, n1="~", n2="~"):
    SYMBOLS[name] = {
        "style": "2pin",
        "pins": [(1, n1, "passive"), (2, n2, "passive")],
    }


def _one_pin(name):
    SYMBOLS[name] = {"style": "1pin", "pins": [(1, "1", "passive")]}


def _ic(name, pins, width=40.0, source=""):
    SYMBOLS[name] = {"style": "ic", "pins": pins, "width": width, "source": source}


_two_pin("R")
_two_pin("C")
_two_pin("C_POL", "+", "-")
_two_pin("L")
_two_pin("F")
_two_pin("D", "K", "A")
_two_pin("D_TVS", "K", "A")
_two_pin("LED", "K", "A")
_two_pin("XTAL")
_two_pin("SW")
_ic("XTAL4", [(1, "XIN", "passive"), (2, "GND", "power_in"),
              (3, "XOUT", "passive"), (4, "GND", "power_in")],
    width=15.24, source="4-pin 3225 crystal (pads 2/4 to GND)")
_two_pin("BAT", "+", "-")
_one_pin("TP")
SYMBOLS["PWR_FLAG"] = {"style": "1pin",
                       "pins": [(1, "pwr", "power_out")]}

# --- connectors -----------------------------------------------------------
_ic("Conn_01x02", [(1, "Pin_1", "passive"), (2, "Pin_2", "passive")], width=15.0)
_ic("Conn_01x03", [(1, "Pin_1", "passive"), (2, "Pin_2", "passive"),
                   (3, "Pin_3", "passive")], width=15.0)
_ic("Conn_01x07", [(i, f"C{i}", "passive") for i in range(1, 8)], width=18.0)

# JAE SF72S006 2FF SIM socket: pads C1,C2,C3,C5,C6,C7 plus card-detect
# switch CSW/DSW.  Pin numbers match the KiCad footprint pads exactly.
_ic("SIM_SOCKET", [
    ("C1", "VDD", "passive"), ("C2", "RST", "passive"),
    ("C3", "CLK", "passive"), ("C5", "GND", "power_in"),
    ("C6", "VPP", "passive"), ("C7", "I/O", "passive"),
    ("CSW", "DET_SW", "passive"), ("DSW", "DET_COM", "passive"),
], width=25.4, source="JAE SF72S006 SIM socket (C707-compatible pinout)")

# USB-C 16-pin receptacle (USB 2.0 + power only)
USB_C_PINS = [
    ("A1", "GND", "power_in"), ("A4", "VBUS", "power_in"),
    ("A5", "CC1", "passive"), ("A6", "D+", "passive"),
    ("A7", "D-", "passive"), ("A8", "SBU1", "passive"),
    ("A9", "VBUS", "power_in"), ("A12", "GND", "power_in"),
    ("B1", "GND", "power_in"), ("B4", "VBUS", "power_in"),
    ("B5", "CC2", "passive"), ("B6", "D+", "passive"),
    ("B7", "D-", "passive"), ("B8", "SBU2", "passive"),
    ("B9", "VBUS", "power_in"), ("B12", "GND", "power_in"),
]
_ic("USB_C_16", USB_C_PINS, width=40.0,
    source="USB Type-C 2.0 receptacle, 16-pin")

# --- power ICs ------------------------------------------------------------
_ic("LMR38020", [
    (1, "GND", "power_in"), (2, "EN", "passive"), (3, "VIN", "power_in"),
    (4, "RT/SYNC", "passive"), (5, "FB", "passive"), (6, "PG", "passive"),
    (7, "BOOT", "passive"), (8, "SW", "passive"), (9, "EP", "power_in"),
], width=40.0, source="LMR38020 datasheet Table 6-1")

_ic("TLV767", [
    (1, "OUT", "power_out"), (2, "NC", "passive"), (3, "SNS", "passive"),
    (4, "GND", "power_in"), (5, "EN", "passive"), (6, "GND", "power_in"),
    (7, "NC", "passive"), (8, "IN", "power_in"), (9, "EP", "power_in"),
], width=40.0, source="TLV767-Q1 datasheet Table 5-1 (DRB fixed)")

_ic("TPS2121", [
    (1, "OUT", "power_out"), (2, "IN2", "power_in"), (3, "CP2", "passive"),
    (4, "OV2", "passive"), (5, "OV1", "passive"), (6, "PR1", "passive"),
    (7, "IN1", "power_in"), (8, "OUT", "passive"), (9, "ST", "passive"),
    (10, "ILIM", "passive"), (11, "SS", "passive"), (12, "GND", "power_in"),
], width=40.0, source="TPS2121 datasheet Pin Functions / Table 9-3")

_ic("TPS62130A", [
    (1, "SW", "passive"), (2, "SW", "passive"), (3, "SW", "passive"),
    (4, "PG", "passive"), (5, "FB", "passive"), (6, "AGND", "power_in"),
    (7, "FSW", "passive"), (8, "DEF", "passive"), (9, "SS/TR", "passive"),
    (10, "AVIN", "power_in"), (11, "PVIN", "power_in"), (12, "PVIN", "power_in"),
    (13, "EN", "passive"), (14, "VOS", "passive"), (15, "PGND", "power_in"),
    (16, "PGND", "power_in"),
], width=40.0, source="TPS62130A datasheet Pin Functions")

# --- MCU / memory / sensors ----------------------------------------------
_ic("ESP32-C3", [
    (1, "LNA_IN", "passive"), (2, "VDD3P3", "power_in"),
    (3, "VDD3P3", "power_in"), (4, "GPIO0", "passive"),
    (5, "GPIO1", "passive"), (6, "GPIO2", "passive"),
    (7, "CHIP_EN", "passive"), (8, "GPIO3", "passive"),
    (9, "GPIO4", "passive"), (10, "GPIO5", "passive"),
    (11, "VDD3P3_RTC", "power_in"), (12, "GPIO6", "passive"),
    (13, "GPIO7", "passive"), (14, "GPIO8", "passive"),
    (15, "GPIO9", "passive"), (16, "GPIO10", "passive"),
    (17, "VDD3P3_CPU", "power_in"), (18, "VDD_SPI", "power_out"),
    (19, "GPIO12", "passive"), (20, "GPIO13", "passive"),
    (21, "GPIO14", "passive"), (22, "GPIO15", "passive"),
    (23, "GPIO16", "passive"), (24, "GPIO17", "passive"),
    (25, "GPIO18", "passive"), (26, "GPIO19", "passive"),
    (27, "GPIO20", "passive"), (28, "GPIO21", "passive"),
    (29, "XTAL_N", "passive"), (30, "XTAL_P", "passive"),
    (31, "VDDA", "power_in"), (32, "VDDA", "power_in"),
    (33, "GND", "power_in"),
], width=44.0, source="ESP32-C3 datasheet Table 2-1")

_ic("MAX31865", [
    (1, "BIAS", "passive"), (2, "REFIN+", "passive"),
    (3, "REFIN-", "passive"), (4, "ISENSOR", "passive"),
    (5, "FORCE+", "passive"), (6, "FORCE2", "passive"),
    (7, "RTDIN+", "passive"), (8, "RTDIN-", "passive"),
    (9, "FORCE-", "passive"), (10, "GND2", "power_in"),
    (11, "SDI", "passive"), (12, "SCLK", "passive"),
    (13, "CS", "passive"), (14, "SDO", "passive"),
    (15, "DGND", "power_in"), (16, "GND1", "power_in"),
    (17, "N.C.", "passive"), (18, "DRDY", "passive"),
    (19, "DVDD", "power_in"), (20, "VDD", "power_in"),
    (21, "EP", "power_in"),
], width=40.0, source="MAX31865 datasheet Pin Description")

_ic("W25Q128", [
    (1, "/CS", "passive"), (2, "DO/IO1", "passive"),
    (3, "/WP/IO2", "passive"), (4, "GND", "power_in"),
    (5, "DI/IO0", "passive"), (6, "CLK", "passive"),
    (7, "/HOLD/IO3", "passive"), (8, "VCC", "power_in"),
], width=35.0, source="W25Q128 datasheet pin description")

_ic("BME280", [
    (1, "GND", "power_in"), (2, "CSB", "passive"),
    (3, "SDI", "passive"), (4, "SCK", "passive"),
    (5, "SDO", "passive"), (6, "VDDIO", "power_in"),
    (7, "GND", "power_in"), (8, "VDD", "power_in"),
], width=35.0, source="BME280 datasheet pin description")

_ic("RV-3032", [
    (1, "VBACKUP", "passive"), (2, "SDA", "passive"),
    (3, "INT", "passive"), (4, "EVI", "passive"),
    (5, "VSS", "power_in"), (6, "VDD", "power_in"),
    (7, "CLKOUT", "passive"), (8, "SCL", "passive"),
], width=35.0, source="RV-3032-C7 datasheet pin description")

_ic("MCP23017", [
    (1, "GPB0", "passive"), (2, "GPB1", "passive"),
    (3, "GPB2", "passive"), (4, "GPB3", "passive"),
    (5, "GPB4", "passive"), (6, "GPB5", "passive"),
    (7, "GPB6", "passive"), (8, "GPB7", "passive"),
    (9, "VDD", "power_in"), (10, "VSS", "power_in"),
    (11, "NC", "passive"), (12, "SCL", "passive"),
    (13, "SDA", "passive"), (14, "NC", "passive"),
    (15, "A0", "passive"), (16, "A1", "passive"),
    (17, "A2", "passive"), (18, "/RESET", "passive"),
    (19, "INTB", "passive"), (20, "INTA", "passive"),
    (21, "GPA0", "passive"), (22, "GPA1", "passive"),
    (23, "GPA2", "passive"), (24, "GPA3", "passive"),
    (25, "GPA4", "passive"), (26, "GPA5", "passive"),
    (27, "GPA6", "passive"), (28, "GPA7", "passive"),
    (29, "EP", "power_in"),
], width=38.0, source="MCP23017 datasheet Package Types / Table 2-1")

_ic("TXS0108E", [
    (1, "VCCA", "power_in"), (2, "A1", "passive"), (3, "A2", "passive"),
    (4, "A3", "passive"), (5, "A4", "passive"), (6, "A5", "passive"),
    (7, "A6", "passive"), (8, "A7", "passive"), (9, "A8", "passive"),
    (10, "GND", "power_in"), (11, "OE", "passive"), (12, "B8", "passive"),
    (13, "B7", "passive"), (14, "B6", "passive"), (15, "B5", "passive"),
    (16, "B4", "passive"), (17, "B3", "passive"), (18, "B2", "passive"),
    (19, "B1", "passive"), (20, "VCCB", "power_in"),
], width=38.0, source="TXS0108E datasheet pin configuration")

_ic("ADM2587E", [
    (1, "GND1", "power_in"), (2, "VDD", "power_in"),
    (3, "GND1", "power_in"), (4, "RXD", "passive"),
    (5, "/RE", "passive"), (6, "DE", "passive"),
    (7, "TXD", "passive"), (8, "VDD", "power_in"),
    (9, "GND1", "power_in"), (10, "GND1", "power_in"),
    (11, "GND2", "power_in"), (12, "VISOOUT", "power_out"),
    (13, "Y", "passive"), (14, "GND2", "power_in"),
    (15, "Z", "passive"), (16, "GND2", "power_in"),
    (17, "B", "passive"), (18, "A", "passive"),
    (19, "VISOIN", "power_in"), (20, "GND2", "power_in"),
], width=40.0, source="ADM2587E datasheet Table 9")

# A7672E: 124-pin LCC module.  Only the used pins plus all ground pins are
# wired; the remaining pins are marked no-connect in the schematic.
_A7672E_NAMES = {
    1: "PWRKEY", 2: "GND", 3: "DTR", 4: "RI", 5: "DCD", 6: "USB_BOOT",
    7: "CTS", 8: "RTS", 9: "TXD", 10: "RXD", 11: "SPI_CLK", 12: "SPI_CS",
    13: "SPI_MOSI", 14: "SPI_MISO", 15: "VDD_1V8", 16: "RESET",
    17: "GND", 18: "GND", 19: "GPIO1", 20: "MK_IN_3", 21: "MK_OUT_3",
    22: "UART_LOG_RX", 23: "UART_LOG_TX", 24: "VBUS", 25: "ADC",
    26: "GPIO2", 27: "USB_DP", 28: "USB_DM", 29: "GND", 30: "USIM1_VDD",
    31: "USIM1_DATA", 32: "USIM1_CLK", 33: "USIM1_RST", 34: "USIM1_DET",
    35: "MK_OUT_6/I2C3_SDA", 36: "MK_IN_6/I2C3_SCL", 37: "I2C_SDA",
    38: "I2C_SCL", 39: "GND", 40: "EAR_P", 41: "EAR_N", 42: "MIC_P",
    43: "MIC_N", 44: "MK_OUT_2", 45: "GND", 46: "GND", 47: "MK_IN_2",
    48: "GPIO3", 49: "UART3_RXD", 50: "UART3_TXD", 51: "VBAT_ADC",
    52: "NETLIGHT", 53: "GPIO4", 54: "GND", 55: "VBAT", 56: "VBAT",
    57: "VBAT", 58: "GND", 59: "GND", 60: "RF_ANT", 61: "GND",
    62: "GND", 63: "GND", 64: "GND", 65: "GND", 66: "STATUS",
    67: "MK_OUT_5", 68: "MK_IN_5", 69: "GND", 70: "GND", 71: "GND",
    72: "GND", 73: "GND", 74: "GND", 75: "GND", 76: "GND", 77: "GND",
    78: "GND", 79: "GND", 80: "GND", 81: "GND", 82: "GND", 83: "GND",
    84: "GND", 85: "GND", 86: "GND", 87: "GND", 88: "GND", 89: "GND",
    90: "GNSS_ANT", 91: "GND", 92: "GND", 93: "BT_ANT", 94: "GND",
    95: "GNSS_TXD", 96: "GNSS_RXD", 97: "1V8_GNSS", 98: "GNSS_PWRCTL",
    99: "VDD_2V8", 100: "1PPS", 101: "LCD_BL_PWM", 102: "LCD_SPI_CLK",
    103: "LCD_SPI_TXD", 104: "LCD_SPI_RXD", 105: "LCD_SPI_CS",
    106: "LCD_RST", 107: "LCD_DCX", 108: "USIM2_DATA", 109: "USIM2_CLK",
    110: "USIM2_VDD", 111: "USIM2_RST", 112: "USIM2_DET", 113: "NC",
    114: "NC", 115: "NC", 116: "GNSS_VBKP", 117: "CAM_I2C_SDA",
    118: "CAM_I2C_SCL", 119: "CAM_PWDN", 120: "CAM_RST", 121: "CAM_MCLK",
    122: "CAM_SPI_D0", 123: "CAM_SPI_D1", 124: "CAM_SPI_CLK",
}
_A7672E_GND = {2, 17, 18, 29, 39, 45, 46, 54, 58, 59, 61, 62, 63, 64, 65,
               69, 70, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83,
               84, 85, 86, 87, 88, 89, 91, 92, 94}
_A7672E_PINS = []
for _n in range(1, 125):
    _name = _A7672E_NAMES[_n]
    if _n in _A7672E_GND:
        _t = "power_in"
    elif _n in (55, 56, 57):
        _t = "power_in"
    elif _n in (15, 30):
        _t = "power_out"
    else:
        _t = "passive"
    _A7672E_PINS.append((_n, _name, _t))
_ic("A7672E", _A7672E_PINS, width=64.0,
    source="A7672X/A7670X Hardware Design Table 3")

_ic("USBLC6-2", [
    (1, "I/O1", "passive"), (2, "GND", "power_in"),
    (3, "I/O2", "passive"), (4, "I/O2", "passive"),
    (5, "VBUS", "power_in"), (6, "I/O1", "passive"),
], width=32.0, source="USBLC6-2 datasheet pin configuration")

_ic("SM712", [
    (1, "I/O1", "passive"), (2, "I/O2", "passive"), (3, "GND", "power_in"),
], width=26.0, source="SM712 datasheet pin configuration")

_ic("Q_PMOS_4", [
    (1, "G", "passive"), (2, "D", "passive"),
    (3, "S", "passive"), (4, "D", "passive"),
], width=30.0, source="DMP6023LE datasheet SOT-223 pinout")

_ic("Q_NMOS", [
    (1, "G", "passive"), (2, "S", "passive"), (3, "D", "passive"),
], width=26.0, source="2N7002 datasheet SOT-23 pinout")

_ic("IPEX", [(1, "RF", "passive")], width=18.0,
    source="U.FL / IPEX receptacle")

# ---------------------------------------------------------------------------
# Components
# ---------------------------------------------------------------------------

PARTS = []
_C = [37]
_R = [23]
_TP = [1]
_PF = [1]
_reserved_c = {56}          # reserved for the DNP supercapacitor


def _next(prefix, counter, reserved=frozenset()):
    while counter[0] in reserved:
        counter[0] += 1
    ref = f"{prefix}{counter[0]}"
    counter[0] += 1
    return ref


def add(ref, lib, value, footprint, pins, x=0.0, y=0.0, dnp=False,
        block="", source="", desc=""):
    PARTS.append({
        "ref": ref, "lib": lib, "value": value, "footprint": footprint,
        "pins": {str(k): v for k, v in pins.items()},
        "x": x, "y": y, "dnp": dnp, "block": block,
        "source": source, "desc": desc,
    })
    return ref


def R(value, n1, n2, footprint="Resistor_SMD:R_0402_1005Metric",
      dnp=False, block="", desc="", ref=None):
    ref = ref or _next("R", _R)
    return add(ref, "R", value, footprint, {1: n1, 2: n2}, dnp=dnp,
               block=block, desc=desc or f"{value} resistor")


def C(value, n1, n2, footprint="Capacitor_SMD:C_0402_1005Metric",
      dnp=False, block="", desc="", ref=None, lib="C"):
    ref = ref or _next("C", _C, _reserved_c)
    return add(ref, lib, value, footprint, {1: n1, 2: n2}, dnp=dnp,
               block=block, desc=desc or f"{value} capacitor")


# ===========================================================================
# Block: 24 V input protection
# ===========================================================================
B = "PWR_IN"
add("J1", "Conn_01x02", "24V IN", "TerminalBlock:TerminalBlock_bornier-2_P5.08mm",
    {1: "VIN_24V", 2: "GND"}, block=B,
    source="CCH-01 requirement: 24 V primary input")
add("F1", "F", "1.5A slow", "Fuse:Fuse_1206_3216Metric",
    {1: "VIN_24V", 2: "VIN_FUSED"}, block=B,
    source="Input protection: series fuse")
add("D3", "D_TVS", "SMBJ33A", "Diode_SMD:D_SMB",
    {1: "VIN_FUSED", 2: "GND"}, block=B,
    source="TVS clamp < 80 V LMR38020 abs max; 33 V standoff")
add("Q1", "Q_PMOS_4", "DMP6023LE", "Package_TO_SOT_SMD:SOT-223-3_TabPin2",
    {1: "VIN_GATE", 2: "VIN_PROT", 3: "VIN_FUSED", 4: "VIN_PROT"},
    block=B, source="DMP6023LE SOT-223: 1 G, 2/4 D, 3 S; reverse-polarity FET")
R("10k", "VIN_GATE", "GND", block=B, desc="Q1 gate pull-down")
add("D4", "D", "BZT52C15", "Diode_SMD:D_SOD-123",
    {1: "VIN_FUSED", 2: "VIN_GATE"}, block=B,
    source="15 V gate-source clamp, DMP6023LE Vgs max +/-20 V")
C("10uF/50V", "VIN_PROT", "GND", "Capacitor_SMD:C_1206_3216Metric", block=B)
C("10uF/50V", "VIN_PROT", "GND", "Capacitor_SMD:C_1206_3216Metric", block=B)
C("100nF", "VIN_PROT", "GND", block=B)

# ===========================================================================
# Block: 5 V buck (U1 LMR38020)
# ===========================================================================
B = "BUCK5"
add("U1", "LMR38020", "LMR38020FSQDDARQ1",
    "Package_SO:HSOP-8-1EP_3.9x4.9mm_P1.27mm_EP2.41x3.1mm",
    {1: "GND", 2: "BUCK_EN", 3: "VIN_PROT", 4: "BUCK_RT", 5: "BUCK_FB",
     6: "PGOOD_5V", 7: "BUCK_BOOT", 8: "SW_5V", 9: "GND"}, block=B,
    source="LMR38020 Table 6-1")
R("100k", "VIN_PROT", "BUCK_EN", block=B, desc="UVLO top")
R("6.8k", "BUCK_EN", "GND", block=B, desc="UVLO bottom, ~19 V turn-on")
R("64.9k", "BUCK_RT", "GND", block=B,
  desc="RT for 400 kHz (LMR38020 Table 8-1)")
R("100k", "VOUT_5V", "BUCK_FB", block=B, desc="FB top")
R("24.9k", "BUCK_FB", "GND", block=B, desc="FB bottom, 5.0 V")
C("100nF", "BUCK_BOOT", "SW_5V", block=B, desc="Boot capacitor")
add("L1", "L", "22uH", "Inductor_SMD:L_1210_3225Metric",
    {1: "SW_5V", 2: "VOUT_5V"}, block=B,
    source="LMR38020 Table 9-1: 22 uH for 5 V / 400 kHz")
C("10uF/50V", "VIN_PROT", "GND", "Capacitor_SMD:C_1206_3216Metric", block=B)
C("100nF", "VIN_PROT", "GND", block=B)
C("22uF", "VOUT_5V", "GND", "Capacitor_SMD:C_1206_3216Metric", block=B)
C("22uF", "VOUT_5V", "GND", "Capacitor_SMD:C_1206_3216Metric", block=B)
C("100nF", "VOUT_5V", "GND", block=B)
R("100k", "VOUT_5V", "PGOOD_5V", block=B,
  desc="PG divider top; 0 V when the 5 V rail is absent (USB mode)")
R("150k", "PGOOD_5V", "GND", block=B,
  desc="PG divider bottom; 3.0 V at 5 V, valid MCP23017 high")

# ===========================================================================
# Block: TPS2121 priority power mux (U13)
# ===========================================================================
B = "MUX"
add("U13", "TPS2121", "TPS2121RUXR",
    "Package_DFN_QFN:Texas_VQFN-HR-12_2x2.5mm_P0.5mm",
    {1: "VSYS", 2: "USB_VBUS", 3: "GND", 4: "GND", 5: "GND",
     6: "VOUT_5V", 7: "VOUT_5V", 8: "VSYS", 9: "PWRMUX_ST_RAW",
     10: "MUX_ILIM", 11: "MUX_SS", 12: "GND"}, block=B,
    source="TPS2121 Pin Functions; PR1=IN1 priority, CP2=GND")
R("100k", "PWRMUX_ST_RAW", "PWRMUX_ST", block=B, desc="ST divider top")
R("100k", "PWRMUX_ST", "GND", block=B, desc="ST divider bottom (5 V -> 2.5 V)")
R("36k", "MUX_ILIM", "GND", block=B,
  desc="ILIM = 65.2/R^0.861 = 2.98 A (TPS2121 eq. 2)")
C("100nF", "MUX_SS", "GND", block=B, desc="Soft-start / settling")
C("10uF", "VOUT_5V", "GND", "Capacitor_SMD:C_0805_2012Metric", block=B)
C("100nF", "VOUT_5V", "GND", block=B)
C("10uF", "USB_VBUS", "GND", "Capacitor_SMD:C_0805_2012Metric", block=B)
C("100nF", "USB_VBUS", "GND", block=B)
C("22uF", "VSYS", "GND", "Capacitor_SMD:C_1206_3216Metric", block=B)
C("22uF", "VSYS", "GND", "Capacitor_SMD:C_1206_3216Metric", block=B)
C("100nF", "VSYS", "GND", block=B)

# ===========================================================================
# Block: 3.3 V LDO (U4 TLV767)
# ===========================================================================
B = "LDO"
add("U4", "TLV767", "TLV76733QWDRBRQ1",
    "Package_SON:VSON-8-1EP_3x3mm_P0.65mm_EP1.65x2.4mm",
    {1: "+3V3", 2: None, 3: "+3V3", 4: "GND", 5: "VSYS", 6: "GND",
     7: None, 8: "VSYS", 9: "GND"}, block=B,
    source="TLV767-Q1 Table 5-1 DRB fixed: SNS tied to OUT")
C("10uF", "VSYS", "GND", "Capacitor_SMD:C_0805_2012Metric", block=B)
C("100nF", "VSYS", "GND", block=B)
C("10uF", "+3V3", "GND", "Capacitor_SMD:C_0805_2012Metric", block=B)
C("1uF", "+3V3", "GND", block=B)
C("100nF", "+3V3", "GND", block=B)

# ===========================================================================
# Block: 4.0 V LTE buck (U14 TPS62130A)
# ===========================================================================
B = "BUCK4"
add("U14", "TPS62130A", "TPS62130ARGTR",
    "Package_DFN_QFN:VQFN-16-1EP_3x3mm_P0.5mm_EP1.68x1.68mm",
    {1: "SW_4V", 2: "SW_4V", 3: "SW_4V", 4: "LTE_PG", 5: "LTE_FB",
     6: "GND", 7: "GND", 8: "GND", 9: "LTE_SS", 10: "VSYS", 11: "VSYS",
     12: "VSYS", 13: "LTE_PWR_EN", 14: "VOUT_4V", 15: "GND", 16: "GND"},
    block=B, source="TPS62130A Pin Functions; FSW=DEF=GND")
R("330k", "VOUT_4V", "LTE_FB", block=B, desc="FB top, 4.0 V")
R("82.5k", "LTE_FB", "GND", block=B, desc="FB bottom, 4.0 V")
R("100k", "+3V3", "LTE_PG", block=B, desc="PG pull-up")
R("100k", "LTE_PWR_EN", "GND", block=B, desc="LTE rail default off")
C("10uF", "VSYS", "GND", "Capacitor_SMD:C_0805_2012Metric", block=B)
C("100nF", "VSYS", "GND", block=B)
C("3.3nF", "LTE_SS", "GND", block=B, desc="Soft start")
add("L6", "L", "2.2uH", "Inductor_SMD:L_1210_3225Metric",
    {1: "SW_4V", 2: "VOUT_4V"}, block=B,
    source="TPS62130A recommended 2.2 uH")
C("22uF", "VOUT_4V", "GND", "Capacitor_SMD:C_1206_3216Metric", block=B)
C("22uF", "VOUT_4V", "GND", "Capacitor_SMD:C_1206_3216Metric", block=B)
C("100nF", "VOUT_4V", "GND", block=B)

# ===========================================================================
# Block: ESP32-C3, crystal, boot/reset, I2C/SPI pull-ups
# ===========================================================================
B = "ESP"
add("U3", "ESP32-C3", "ESP32-C3FN4",
    "Package_DFN_QFN:QFN-32-1EP_5x5mm_P0.5mm_EP3.7x3.7mm",
    {1: "ANT_2G4_MATCH", 2: "+3V3", 3: "+3V3", 4: "I2C_SDA",
     5: "I2C_SCL", 6: "MCP_INT", 7: "RESET_N", 8: "RS485_DE",
     9: "SPI_SCK", 10: "SPI_MISO", 11: "+3V3", 12: "SPI_MOSI",
     13: "LTE_UART_TX_3V3", 14: "GPIO8_STRAP", 15: "BOOT_N",
     16: "LTE_UART_RX_3V3", 17: "+3V3", 18: "VDD_SPI_DEC",
     19: None, 20: None, 21: None, 22: None, 23: None, 24: None,
     25: "USB_DM", 26: "USB_DP", 27: "RS485_RXD", 28: "RS485_TXD",
     29: "XTAL_N", 30: "XTAL_P", 31: "VDDA_3V3", 32: "VDDA_3V3",
     33: "GND"}, block=B, source="ESP32-C3 Table 2-1; frozen pin map")
add("L7", "L", "Ferrite 600R@100MHz", "Inductor_SMD:L_0603_1608Metric",
    {1: "+3V3", 2: "VDDA_3V3"}, block=B,
    source="ESP32-C3 VDDA supply filter")
C("10uF", "+3V3", "GND", "Capacitor_SMD:C_0805_2012Metric", block=B)
C("1uF", "+3V3", "GND", block=B)
C("100nF", "+3V3", "GND", block=B)
C("1uF", "VDDA_3V3", "GND", block=B)
C("100nF", "VDDA_3V3", "GND", block=B)
C("1uF", "VDD_SPI_DEC", "GND", block=B,
  desc="VDD_SPI decouple only, not tied to 3.3 V")
add("X1", "XTAL4", "40MHz", "Crystal:Crystal_SMD_3225-4Pin_3.2x2.5mm",
    {1: "XTAL_P", 2: "GND", 3: "XTAL_N", 4: "GND"}, block=B,
    source="ESP32-C3 40 MHz crystal, 4-pad 3225, no series inductor")
C("15pF", "XTAL_P", "GND", block=B, desc="Crystal load cap")
C("15pF", "XTAL_N", "GND", block=B, desc="Crystal load cap")
R("10k", "+3V3", "RESET_N", block=B, desc="CHIP_EN pull-up")
C("1uF", "RESET_N", "GND", block=B, desc="CHIP_EN RC delay")
add("SW2", "SW", "RESET", "Button_Switch_SMD:SW_SPST_TL3342",
    {1: "RESET_N", 2: "GND"}, block=B, source="Reset button")
R("10k", "+3V3", "BOOT_N", block=B, desc="GPIO9 boot pull-up")
add("SW3", "SW", "BOOT", "Button_Switch_SMD:SW_SPST_TL3342",
    {1: "BOOT_N", 2: "GND"}, block=B, source="BOOT button")
R("10k", "+3V3", "GPIO8_STRAP", block=B, desc="GPIO8 strap high")
R("4.7k", "+3V3", "I2C_SDA", block=B, desc="I2C pull-up")
R("4.7k", "+3V3", "I2C_SCL", block=B, desc="I2C pull-up")
R("10k", "+3V3", "MCP_INT", block=B, desc="MCP23017 INT pull-up")
R("10k", "+3V3", "RTC_INT", block=B, desc="RTC INT pull-up")
R("100k", "RS485_DE", "GND", block=B, desc="RS-485 default receive")
add("L3", "L", "2.4nH", "Inductor_SMD:L_0402_1005Metric",
    {1: "ANT_2G4_MATCH", 2: "ANT_2G4"}, block=B,
    source="Existing 2.4 GHz matching; tune in RF lab")
C("1.5pF", "ANT_2G4_MATCH", "GND", block=B, desc="2.4 GHz shunt")
C("1.5pF", "ANT_2G4", "GND", block=B, desc="2.4 GHz shunt")
add("RF1", "IPEX", "2.4GHz", "Connector_Coaxial:U.FL_Hirose_U.FL-R-SMT-1_Vertical",
    {1: "ANT_2G4"}, block=B, source="Existing 2.4 GHz antenna connector")

# ===========================================================================
# Block: W25Q128 log flash
# ===========================================================================
B = "FLASH"
add("U5", "W25Q128", "W25Q128JVSIQ",
    "Package_SO:SOIC-8_5.23x5.23mm_P1.27mm",
    {1: "FLASH_CS", 2: "SPI_MISO", 3: "+3V3", 4: "GND",
     5: "SPI_MOSI", 6: "SPI_SCK", 7: "+3V3", 8: "+3V3"}, block=B,
    source="W25Q128 pin description; /WP and /HOLD pulled high")
C("100nF", "+3V3", "GND", block=B)
R("10k", "+3V3", "FLASH_CS", block=B,
  desc="CS pull-up, flash deselected while MCP23017 resets")

# ===========================================================================
# Block: four MAX31865 RTD channels
# ===========================================================================
_RTD_UNITS = [("U2", "1", "CN5"), ("U6", "2", "CN6"),
              ("U7", "3", "CN7"), ("U8", "4", "CN8")]
for _u, _n, _cn in _RTD_UNITS:
    B = f"RTD{_n}"
    add(_u, "MAX31865", "MAX31865ATP+T",
        "Package_DFN_QFN:TQFN-20-1EP_5x5mm_P0.65mm_EP3.25x3.25mm",
        {1: f"RTD{_n}_BIAS", 2: f"RTD{_n}_BIAS", 3: f"RTD{_n}_RREF_LO",
         4: f"RTD{_n}_RREF_LO", 5: f"RTD{_n}_A1", 6: f"RTD{_n}_A1",
         7: f"RTD{_n}_A2", 8: f"RTD{_n}_B", 9: f"RTD{_n}_B",
         10: "GND", 11: "SPI_MOSI", 12: "SPI_SCK", 13: f"RTD{_n}_CS",
         14: "SPI_MISO", 15: "GND", 16: "GND", 17: None, 18: None,
         19: "+3V3", 20: "+3V3", 21: "GND"}, block=B,
        source="MAX31865 Pin Description; 3-wire reference circuit")
    R("4.02k 0.1%", f"RTD{_n}_BIAS", f"RTD{_n}_RREF_LO",
      "Resistor_SMD:R_0603_1608Metric", block=B,
      desc="RREF 4.02k 0.1% for PT1000")
    C("100nF", "+3V3", "GND", block=B)
    C("100nF", "+3V3", "GND", block=B)
    C("10nF", f"RTD{_n}_A2", f"RTD{_n}_B", block=B,
      desc="Differential input filter for 1k RTD")
    R("10k", "+3V3", f"RTD{_n}_CS", block=B, desc="CS pull-up, deselected")
    add(_cn, "Conn_01x03", "RTD", "TerminalBlock:TerminalBlock_bornier-3_P5.08mm",
        {1: f"RTD{_n}_A1", 2: f"RTD{_n}_A2", 3: f"RTD{_n}_B"}, block=B,
        source="3-wire PT1000 probe: A1 force, A2 sense, B return")

# ===========================================================================
# Block: BME280 environment sensor
# ===========================================================================
B = "BME"
add("U10", "BME280", "BME280",
    "Package_LGA:Bosch_LGA-8_2.5x2.5mm_P0.65mm_ClockwisePinNumbering",
    {1: "GND", 2: "+3V3", 3: "I2C_SDA", 4: "I2C_SCL",
     5: "GND", 6: "+3V3", 7: "GND", 8: "+3V3"}, block=B,
    source="BME280 I2C mode: CSB high, SDO low -> 0x76")
C("100nF", "+3V3", "GND", block=B)
C("10nF", "+3V3", "GND", block=B)

# ===========================================================================
# Block: RV-3032-C7 RTC + ML621 backup
# ===========================================================================
B = "RTC"
add("U11", "RV-3032", "RV-3032-C7",
    "Package_SON:MicroCrystal_RV-3032-C7",
    {1: "VBAT_RTC", 2: "I2C_SDA", 3: "RTC_INT", 4: "GND",
     5: "GND", 6: "+3V3", 7: None, 8: "I2C_SCL"}, block=B,
    source="RV-3032-C7 pin description; EVI tied low")
add("BT1", "BAT", "ML621 3.0V 5.8mAh", "Battery:BatteryHolder_Keystone_3034_1x20mm",
    {1: "VBAT_RTC", 2: "GND"}, block=B,
    source="ML621 rechargeable cell; TCM=3.0 V, TCR=2 kOhm in FW")
C("100nF", "+3V3", "GND", block=B)
C("100nF", "VBAT_RTC", "GND", block=B)
C("0.1F 5.5V", "VBAT_RTC", "GND", "Capacitor_SMD:C_1210_3225Metric",
  dnp=True, block=B, ref="C56",
  desc="DNP supercapacitor alternative to ML621")

# ===========================================================================
# Block: MCP23017 GPIO expander
# ===========================================================================
B = "MCP"
add("U16", "MCP23017", "MCP23017-E/SS",
    "Package_SO:SSOP-28_5.3x10.2mm_P0.65mm",
    {1: "LTE_STATUS_3V3", 2: "LTE_NETLIGHT_3V3", 3: "PWRMUX_ST",
     4: "PGOOD_5V", 5: "LTE_RI_3V3", 6: "LTE_PWR_EN", 7: "LTE_PG",
     8: None, 9: "+3V3", 10: "GND", 11: None, 12: "I2C_SCL",
     13: "I2C_SDA", 14: None, 15: "GND", 16: "GND", 17: "GND",
     18: "MCP_RST", 19: None, 20: "MCP_INT", 21: "RTD1_CS",
     22: "RTD2_CS", 23: "RTD3_CS", 24: "RTD4_CS", 25: "FLASH_CS",
     26: "LTE_PWRKEY_G", 27: "LTE_RESET_G", 28: "RTC_INT", 29: "GND"},
    block=B, source="MCP23017 pinout; A0-A2=GND -> 0x20")
C("100nF", "+3V3", "GND", block=B)
R("10k", "+3V3", "MCP_RST", block=B, desc="MCP23017 reset pull-up")

# ===========================================================================
# Block: USB-C service port
# ===========================================================================
B = "USB"
add("USB1", "USB_C_16", "USB-C 16P", "Connector_USB:USB_C_Receptacle_HRO_TYPE-C-31-M-12",
    {"A1": "GND", "A4": "USB_VBUS", "A5": "USB_CC1", "A6": "USB_DP",
     "A7": "USB_DM", "A8": None, "A9": "USB_VBUS", "A12": "GND",
     "B1": "GND", "B4": "USB_VBUS", "B5": "USB_CC2", "B6": "USB_DP",
     "B7": "USB_DM", "B8": None, "B9": "USB_VBUS", "B12": "GND"},
    block=B, source="USB-C 16-pin receptacle, USB 2.0 device")
add("D1", "USBLC6-2", "USBLC6-2SC6", "Package_TO_SOT_SMD:SOT-23-6",
    {1: "USB_DP", 2: "GND", 3: "USB_DM", 4: "USB_DM",
     5: "USB_VBUS", 6: "USB_DP"}, block=B,
    source="USBLC6-2 flow-through ESD on USB data")
add("D2", "D_TVS", "SMF5.0A", "Diode_SMD:D_SMF",
    {1: "USB_VBUS", 2: "GND"}, block=B,
    source="USB VBUS 5 V TVS")
R("5.1k", "USB_CC1", "GND", block=B, desc="USB-C sink CC1")
R("5.1k", "USB_CC2", "GND", block=B, desc="USB-C sink CC2")
C("10uF", "USB_VBUS", "GND", "Capacitor_SMD:C_0805_2012Metric", block=B)
C("100nF", "USB_VBUS", "GND", block=B)

# ===========================================================================
# Block: A7672E LTE module and its power
# ===========================================================================
B = "LTE_PWR"
add("L8", "L", "Ferrite BLM21PG300SN1D", "Inductor_SMD:L_0805_2012Metric",
    {1: "VOUT_4V", 2: "LTE_VBAT"}, block=B,
    source="A7672X HW design 3.1.1: ferrite on VBAT if noise present")
C("330uF", "LTE_VBAT", "GND", "Capacitor_SMD:CP_Elec_6.3x7.7", block=B,
  desc="VBAT bulk >= 300 uF")
C("100uF", "LTE_VBAT", "GND", "Capacitor_SMD:C_1210_3225Metric", block=B)
C("1uF", "LTE_VBAT", "GND", block=B)
C("100nF", "LTE_VBAT", "GND", block=B)
C("33pF", "LTE_VBAT", "GND", block=B)
C("10pF", "LTE_VBAT", "GND", block=B)
add("D8", "D_TVS", "SMBJ5.0A", "Diode_SMD:D_SMB",
    {1: "LTE_VBAT", 2: "GND"}, block=B,
    source="A7672X HW design: VBAT TVS, clamp < 10 V")

B = "LTE"
add("U12", "A7672E", "A7672E",
    "Package_LCC:A7672E_LCC-124",
    {1: "LTE_PWRKEY", 2: "GND", 4: "LTE_RI_1V8", 9: "LTE_UART_RX_1V8",
     10: "LTE_UART_TX_1V8", 15: "LTE_VDD_1V8", 16: "LTE_RESET",
     30: "SIM_VDD", 31: "SIM_DATA", 32: "SIM_CLK", 33: "SIM_RST",
     34: "SIM_DET", 51: "LTE_VBAT_ADC", 52: "LTE_NETLIGHT_1V8",
     55: "LTE_VBAT", 56: "LTE_VBAT",
     57: "LTE_VBAT", 60: "ANT_LTE_MOD", 66: "LTE_STATUS_1V8",
     **{n: "GND" for n in _A7672E_GND if n not in (2,)}},
    block=B, source="A7672X Hardware Design Table 3")
R("680k 1%", "LTE_VBAT", "LTE_VBAT_ADC", block=B,
  desc="VBAT_ADC divider top (A7672X 3.15.1 requires 680k/470k)")
R("470k 1%", "LTE_VBAT_ADC", "GND", block=B,
  desc="VBAT_ADC divider bottom, 1.63 V at 4.0 V")
add("Q2", "Q_NMOS", "2N7002", "Package_TO_SOT_SMD:SOT-23",
    {1: "LTE_PWRKEY_G", 2: "GND", 3: "LTE_PWRKEY"}, block=B,
    source="A7672X PWRKEY: open-drain low 50 ms; internal pull-up to VBAT")
add("Q3", "Q_NMOS", "2N7002", "Package_TO_SOT_SMD:SOT-23",
    {1: "LTE_RESET_G", 2: "GND", 3: "LTE_RESET"}, block=B,
    source="A7672X RESET: open-drain low 2.5 s; internal pull-up to VBAT")
R("100k", "LTE_PWRKEY_G", "GND", block=B, desc="PWRKEY NMOS default off")
R("100k", "LTE_RESET_G", "GND", block=B, desc="RESET NMOS default off")
C("1uF", "LTE_VDD_1V8", "GND", block=B,
  desc="VDD_1V8 output decoupling (50 mA max)")
C("100nF", "SIM_VDD", "GND", block=B, desc="USIM_VDD decoupling")

# ===========================================================================
# Block: 1.8 V <-> 3.3 V level shifter
# ===========================================================================
B = "LEVEL"
add("U15", "TXS0108E", "TXS0108EPWR",
    "Package_SO:TSSOP-20_4.4x6.5mm_P0.65mm",
    {1: "LTE_VDD_1V8", 2: "LTE_UART_TX_1V8", 3: "LTE_UART_RX_1V8",
     4: "LTE_STATUS_1V8", 5: "LTE_NETLIGHT_1V8", 6: "LTE_RI_1V8",
     7: None, 8: None, 9: None, 10: "GND", 11: "TXS_OE",
     12: None, 13: None, 14: None, 15: "LTE_RI_3V3",
     16: "LTE_NETLIGHT_3V3", 17: "LTE_STATUS_3V3", 18: "LTE_UART_RX_3V3",
     19: "LTE_UART_TX_3V3", 20: "+3V3"}, block=B,
    source="TXS0108E pin configuration; VCCA=1.8 V, VCCB=3.3 V")
R("10k", "LTE_VDD_1V8", "TXS_OE", block=B, desc="OE enable (VCCA domain)")
C("100nF", "LTE_VDD_1V8", "GND", block=B)
C("100nF", "+3V3", "GND", block=B)

# ===========================================================================
# Block: SIM socket and ESD
# ===========================================================================
B = "SIM"
add("J3", "SIM_SOCKET", "SIM 2FF + DET",
    "Connector_JAE:JAE_SIM_Card_SF72S006",
    {"C1": "SIM_VDD", "C2": "SIM_RST", "C3": "SIM_CLK",
     "C5": "GND", "C6": None, "C7": "SIM_DATA",
     "CSW": "SIM_DET", "DSW": "GND"}, block=B,
    source="JAE SF72S006: C1 VDD, C2 RST, C3 CLK, C5 GND, C7 I/O, CSW/DSW card detect")
add("D5", "USBLC6-2", "USBLC6-2SC6", "Package_TO_SOT_SMD:SOT-23-6",
    {1: "SIM_DATA", 2: "GND", 3: "SIM_CLK", 4: "SIM_CLK",
     5: "SIM_VDD", 6: "SIM_DATA"}, block=B,
    source="SIM ESD: USBLC6-2 substitute for ESDA6V1W5 (data + clock)")
add("D6", "USBLC6-2", "USBLC6-2SC6", "Package_TO_SOT_SMD:SOT-23-6",
    {1: "SIM_RST", 2: "GND", 3: "SIM_VDD", 4: "SIM_VDD",
     5: "SIM_VDD", 6: "SIM_RST"}, block=B,
    source="SIM ESD: USBLC6-2 substitute for ESDA6V1W5 (reset + VDD)")

# ===========================================================================
# Block: LTE antenna matching
# ===========================================================================
B = "ANT"
R("0R", "ANT_LTE_MOD", "ANT_LTE", block=B, desc="LTE antenna series 0R")
C("DNP", "ANT_LTE_MOD", "GND", dnp=True, block=B, desc="LTE matching shunt")
C("DNP", "ANT_LTE", "GND", dnp=True, block=B, desc="LTE matching shunt")
add("RF2", "IPEX", "LTE", "Connector_Coaxial:U.FL_Hirose_U.FL-R-SMT-1_Vertical",
    {1: "ANT_LTE"}, block=B, source="LTE antenna connector")

# ===========================================================================
# Block: isolated RS-485
# ===========================================================================
B = "RS485"
add("U17", "ADM2587E", "ADM2587E",
    "Package_SO:SOIC-20W_7.5x12.8mm_P1.27mm",
    {1: "GND", 2: "+3V3", 3: "GND", 4: "RS485_RXD", 5: "RS485_DE",
     6: "RS485_DE", 7: "RS485_TXD", 8: "+3V3", 9: "GND", 10: "GND",
     11: "ISO_GND", 12: "VISO_3V3", 13: "RS485_A", 14: "ISO_GND",
     15: "RS485_B", 16: "ISO_GND", 17: "RS485_B", 18: "RS485_A",
     19: "VISO_3V3", 20: "ISO_GND"}, block=B,
    source="ADM2587E Table 9; VISOOUT tied to VISOIN; 3.3 V VDD")
C("100nF", "+3V3", "GND", block=B)
C("10uF", "+3V3", "GND", "Capacitor_SMD:C_0805_2012Metric", block=B)
C("100nF", "VISO_3V3", "ISO_GND", block=B)
C("10uF", "VISO_3V3", "ISO_GND", "Capacitor_SMD:C_0805_2012Metric", block=B)
R("120R", "RS485_A", "TERM_NODE", block=B, dnp=True,
  desc="Selectable 120 ohm termination")
add("J2", "Conn_01x02", "TERM", "Connector_PinHeader_2.54mm:PinHeader_1x02_P2.54mm_Vertical",
    {1: "TERM_NODE", 2: "RS485_B"}, block=B,
    source="Termination jumper: fit to enable 120 ohm")
R("680R", "VISO_3V3", "RS485_A", block=B, desc="Fail-safe bias A")
R("680R", "RS485_B", "ISO_GND", block=B, desc="Fail-safe bias B")
add("D7", "SM712", "SM712", "Package_TO_SOT_SMD:SOT-23",
    {1: "RS485_A", 2: "RS485_B", 3: "ISO_GND"}, block=B,
    source="SM712 RS-485 bus TVS")
add("J4", "Conn_01x03", "RS485", "TerminalBlock:TerminalBlock_bornier-3_P5.08mm",
    {1: "RS485_A", 2: "RS485_B", 3: "ISO_GND"}, block=B,
    source="RS-485 A / B / isolated ground")

# ===========================================================================
# Block: test points and power flags
# ===========================================================================
B = "TP"
for _net, _name in [("GND", "GND"), ("+3V3", "3V3"), ("VOUT_5V", "5V"),
                    ("VOUT_4V", "4V"), ("I2C_SDA", "SDA"),
                    ("I2C_SCL", "SCL"), ("RS485_A", "485A"),
                    ("RS485_B", "485B")]:
    _r = _next("TP", _TP)
    add(_r, "TP", _name, "TestPoint:TestPoint_Pad_D1.0mm",
        {1: _net}, block=B, source="Test point")

B = "PWR"
for _net in ("GND", "ISO_GND", "VIN_PROT", "VOUT_5V", "USB_VBUS",
             "VOUT_4V", "LTE_VBAT", "VDDA_3V3"):
    _r = _next("PF", _PF)
    add(_r, "PWR_FLAG", _net, "", {1: _net}, block=B,
        source="ERC power source flag")

# ===========================================================================
# Column layout (block name lists).  Blocks are stacked top-to-bottom.
# ===========================================================================
COLUMNS = [
    ["PWR_IN", "BUCK5", "MUX", "LDO"],
    ["ESP", "FLASH", "USB"],
    ["RTD1", "RTD2", "RTD3", "RTD4"],
    ["BME", "RTC", "MCP"],
    ["BUCK4", "LTE_PWR", "LTE"],
    ["LEVEL", "SIM", "ANT"],
    ["RS485", "TP", "PWR"],
]

BLOCK_TITLES = {
    "PWR_IN": "24 V INPUT + REVERSE POLARITY PROTECTION",
    "BUCK5": "5 V BUCK  U1 LMR38020  400 kHz",
    "MUX": "POWER MUX  U13 TPS2121  IN1=5V BUCK / IN2=USB",
    "LDO": "3.3 V LDO  U4 TLV767",
    "BUCK4": "4.0 V LTE BUCK  U14 TPS62130A",
    "ESP": "ESP32-C3FN4  U3  40 MHz / BOOT / RESET / I2C / SPI",
    "FLASH": "LOG FLASH  U5 W25Q128",
    "RTD1": "RTD CHANNEL 1  U2 MAX31865  PT1000 3-WIRE",
    "RTD2": "RTD CHANNEL 2  U6 MAX31865  PT1000 3-WIRE",
    "RTD3": "RTD CHANNEL 3  U7 MAX31865  PT1000 3-WIRE",
    "RTD4": "RTD CHANNEL 4  U8 MAX31865  PT1000 3-WIRE",
    "BME": "ENVIRONMENT  U10 BME280",
    "RTC": "RTC  U11 RV-3032-C7 + ML621 BACKUP",
    "MCP": "GPIO EXPANDER  U16 MCP23017",
    "USB": "USB-C SERVICE  USB1 + D1",
    "LTE_PWR": "LTE VBAT  U14 OUTPUT / BULK / TVS",
    "LTE": "LTE MODULE  U12 A7672E  CAT-1",
    "LEVEL": "1.8 V / 3.3 V LEVEL SHIFT  U15 TXS0108E",
    "SIM": "SIM SOCKET + ESD  J3 / D5 / D6",
    "ANT": "LTE ANTENNA  RF2",
    "RS485": "ISOLATED RS-485  U17 ADM2587E",
    "TP": "TEST POINTS",
    "PWR": "ERC POWER FLAGS",
}
