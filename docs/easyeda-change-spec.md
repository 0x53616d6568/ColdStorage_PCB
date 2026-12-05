# EasyEDA change spec — CCH-01 rev B

**Purpose:** bring the EasyEDA Pro schematic in line with the generated KiCad rev-B design.
**Source of truth:** `hardware/cch01_design.py` → `hardware/cch01.net` / `hardware/cch01-connections.md`.
**Status:** target change list; the KiCad schematic and netlist are the reference implementation.

> The EasyEDA project is a binary database and cannot be edited from a script. Apply these changes in the EasyEDA Pro editor, then export a new netlist and diff it against `hardware/cch01.net`. Do not invent pins or connections: every row below is traceable to a datasheet pin table in `docs/design-evidence.md`.

---

## 0. How to apply

1. Work block by block in the order of section 3. Each block is a self-contained power/signal island.
2. For every row, confirm the value and footprint. Footprints named here are stock KiCad 8 footprints; map them to the closest EasyEDA footprint and verify pad numbering against the part datasheet.
3. Wire pins exactly as the net table in section 4. Same-named labels are one net in both EasyEDA and KiCad, so a label is sufficient.
4. Remove the obsolete items in section 2 before adding replacements; do not leave two parts on the same net.
5. Export the EasyEDA netlist and compare node-for-node with `hardware/cch01.net`. The two files should agree on 184 components and 105 named nets (plus 97 intentional no-connects).

### Annotation policy

- **Reused refs:** the major parts keep their baseline designators (`U1`–`U11`, `D1`, `D2`, `L1`, `RF1`, `X1`, `SW2`, `SW3`, `USB1`, `CN5`–`CN8`). Rewire them to the rev-B nets.
- **New refs:** the rev-B passives are annotated `C37`–`C112` and `R23`–`R66`; new ICs are `U12`–`U17`, new diodes `D3`–`D8`, new inductors/ferrites `L6`–`L8`, new connectors `J1`–`J4`, new transistors `Q1`–`Q3`, `BT1`, `F1`, `TP1`–`TP8`, `PF1`–`PF8`.
- **Superseded passives:** the baseline `C1`–`C36` and `R1`–`R22` are **not** carried into rev B. They are replaced by the re-annotated set above (for example the crystal load caps are now `C72`/`C73`, not `C8`/`C9`). Delete the old passive block so no stale part floats on a rev-B net.
- **No-connect:** leave a pin unconnected only where the net table shows no entry; mark it with a no-connect flag so ERC stays clean.

---

## 1. Block map

| Column | Blocks |
|---:|---|
| 1 | PWR_IN, BUCK5, MUX, LDO |
| 2 | ESP, FLASH, USB |
| 3 | RTD1, RTD2, RTD3, RTD4 |
| 4 | BME, RTC, MCP |
| 5 | BUCK4, LTE_PWR, LTE |
| 6 | LEVEL, SIM, ANT |
| 7 | RS485, TP, PWR |

---

## 2. Removed or superseded items

| Item | Action | Reason |
|---|---|---|
| `C1`–`C36`, `R1`–`R22` | Delete | Superseded by the rev-B re-annotated passive set |
| `L2` 24 nH crystal series inductor | Delete | Not used; the 40 MHz crystal needs only the two 15 pF load caps |
| `ESDA6V1W5` SIM ESD array | Delete / do not fit | Obsolete; replaced by two `USBLC6-2SC6` (`D5`, `D6`) |
| `U9` | Not used | Designator reserved; no part |
| `CSx from U5` net label | Delete | Replaced by `RTD1_CS`–`RTD4_CS` and `FLASH_CS` |
| `MCP23017GPA4` net label | Delete | Replaced by the fitted `U16` MCP23017 with named nets |

---

## 3. Component changes by block

Each table lists the target components for the block. `DNP` parts are placed but not fitted. The `Source` column names the datasheet or reference circuit that fixes the wiring.

### 3.1 PWR_IN — 24 V INPUT + REVERSE POLARITY PROTECTION

| Ref | Value | Footprint | DNP | Source |
|---|---|---|---|---|
| `J1` | 24V IN | `TerminalBlock:TerminalBlock_bornier-2_P5.08mm` |  | CCH-01 requirement: 24 V primary input |
| `F1` | 1.5A slow | `Fuse:Fuse_1206_3216Metric` |  | Input protection: series fuse |
| `D3` | SMBJ33A | `Diode_SMD:D_SMB` |  | TVS clamp < 80 V LMR38020 abs max; 33 V standoff |
| `Q1` | DMP6023LE | `Package_TO_SOT_SMD:SOT-223-3_TabPin2` |  | DMP6023LE SOT-223: 1 G, 2/4 D, 3 S; reverse-polarity FET |
| `R23` | 10k | `Resistor_SMD:R_0402_1005Metric` |  |  |
| `D4` | BZT52C15 | `Diode_SMD:D_SOD-123` |  | 15 V gate-source clamp, DMP6023LE Vgs max +/-20 V |
| `C37` | 10uF/50V | `Capacitor_SMD:C_1206_3216Metric` |  |  |
| `C38` | 10uF/50V | `Capacitor_SMD:C_1206_3216Metric` |  |  |
| `C39` | 100nF | `Capacitor_SMD:C_0402_1005Metric` |  |  |

Block nets: `GND`, `VIN_24V`, `VIN_FUSED`, `VIN_GATE`, `VIN_PROT`.

### 3.2 BUCK5 — 5 V BUCK  U1 LMR38020  400 kHz

| Ref | Value | Footprint | DNP | Source |
|---|---|---|---|---|
| `U1` | LMR38020FSQDDARQ1 | `Package_SO:HSOP-8-1EP_3.9x4.9mm_P1.27mm_EP2.41x3.1mm` |  | LMR38020 Table 6-1 |
| `R24` | 100k | `Resistor_SMD:R_0402_1005Metric` |  |  |
| `R25` | 6.8k | `Resistor_SMD:R_0402_1005Metric` |  |  |
| `R26` | 64.9k | `Resistor_SMD:R_0402_1005Metric` |  |  |
| `R27` | 100k | `Resistor_SMD:R_0402_1005Metric` |  |  |
| `R28` | 24.9k | `Resistor_SMD:R_0402_1005Metric` |  |  |
| `C40` | 100nF | `Capacitor_SMD:C_0402_1005Metric` |  |  |
| `L1` | 22uH | `Inductor_SMD:L_1210_3225Metric` |  | LMR38020 Table 9-1: 22 uH for 5 V / 400 kHz |
| `C41` | 10uF/50V | `Capacitor_SMD:C_1206_3216Metric` |  |  |
| `C42` | 100nF | `Capacitor_SMD:C_0402_1005Metric` |  |  |
| `C43` | 22uF | `Capacitor_SMD:C_1206_3216Metric` |  |  |
| `C44` | 22uF | `Capacitor_SMD:C_1206_3216Metric` |  |  |
| `C45` | 100nF | `Capacitor_SMD:C_0402_1005Metric` |  |  |
| `R29` | 100k | `Resistor_SMD:R_0402_1005Metric` |  |  |
| `R30` | 150k | `Resistor_SMD:R_0402_1005Metric` |  |  |

Block nets: `BUCK_BOOT`, `BUCK_EN`, `BUCK_FB`, `BUCK_RT`, `GND`, `PGOOD_5V`, `SW_5V`, `VIN_PROT`, `VOUT_5V`.

### 3.3 MUX — POWER MUX  U13 TPS2121  IN1=5V BUCK / IN2=USB

| Ref | Value | Footprint | DNP | Source |
|---|---|---|---|---|
| `U13` | TPS2121RUXR | `Package_DFN_QFN:Texas_VQFN-HR-12_2x2.5mm_P0.5mm` |  | TPS2121 Pin Functions; PR1=IN1 priority, CP2=GND |
| `R31` | 100k | `Resistor_SMD:R_0402_1005Metric` |  |  |
| `R32` | 100k | `Resistor_SMD:R_0402_1005Metric` |  |  |
| `R33` | 36k | `Resistor_SMD:R_0402_1005Metric` |  |  |
| `C46` | 100nF | `Capacitor_SMD:C_0402_1005Metric` |  |  |
| `C47` | 10uF | `Capacitor_SMD:C_0805_2012Metric` |  |  |
| `C48` | 100nF | `Capacitor_SMD:C_0402_1005Metric` |  |  |
| `C49` | 10uF | `Capacitor_SMD:C_0805_2012Metric` |  |  |
| `C50` | 100nF | `Capacitor_SMD:C_0402_1005Metric` |  |  |
| `C51` | 22uF | `Capacitor_SMD:C_1206_3216Metric` |  |  |
| `C52` | 22uF | `Capacitor_SMD:C_1206_3216Metric` |  |  |
| `C53` | 100nF | `Capacitor_SMD:C_0402_1005Metric` |  |  |

Block nets: `GND`, `MUX_ILIM`, `MUX_SS`, `PWRMUX_ST`, `PWRMUX_ST_RAW`, `USB_VBUS`, `VOUT_5V`, `VSYS`.

### 3.4 LDO — 3.3 V LDO  U4 TLV767

| Ref | Value | Footprint | DNP | Source |
|---|---|---|---|---|
| `U4` | TLV76733QWDRBRQ1 | `Package_SON:VSON-8-1EP_3x3mm_P0.65mm_EP1.65x2.4mm` |  | TLV767-Q1 Table 5-1 DRB fixed: SNS tied to OUT |
| `C54` | 10uF | `Capacitor_SMD:C_0805_2012Metric` |  |  |
| `C55` | 100nF | `Capacitor_SMD:C_0402_1005Metric` |  |  |
| `C57` | 10uF | `Capacitor_SMD:C_0805_2012Metric` |  |  |
| `C58` | 1uF | `Capacitor_SMD:C_0402_1005Metric` |  |  |
| `C59` | 100nF | `Capacitor_SMD:C_0402_1005Metric` |  |  |

Block nets: `+3V3`, `GND`, `VSYS`.

### 3.5 ESP — ESP32-C3FN4  U3  40 MHz / BOOT / RESET / I2C / SPI

| Ref | Value | Footprint | DNP | Source |
|---|---|---|---|---|
| `U3` | ESP32-C3FN4 | `Package_DFN_QFN:QFN-32-1EP_5x5mm_P0.5mm_EP3.7x3.7mm` |  | ESP32-C3 Table 2-1; frozen pin map |
| `L7` | Ferrite 600R@100MHz | `Inductor_SMD:L_0603_1608Metric` |  | ESP32-C3 VDDA supply filter |
| `C66` | 10uF | `Capacitor_SMD:C_0805_2012Metric` |  |  |
| `C67` | 1uF | `Capacitor_SMD:C_0402_1005Metric` |  |  |
| `C68` | 100nF | `Capacitor_SMD:C_0402_1005Metric` |  |  |
| `C69` | 1uF | `Capacitor_SMD:C_0402_1005Metric` |  |  |
| `C70` | 100nF | `Capacitor_SMD:C_0402_1005Metric` |  |  |
| `C71` | 1uF | `Capacitor_SMD:C_0402_1005Metric` |  |  |
| `X1` | 40MHz | `Crystal:Crystal_SMD_3225-4Pin_3.2x2.5mm` |  | ESP32-C3 40 MHz crystal, 4-pad 3225, no series inductor |
| `C72` | 15pF | `Capacitor_SMD:C_0402_1005Metric` |  |  |
| `C73` | 15pF | `Capacitor_SMD:C_0402_1005Metric` |  |  |
| `R38` | 10k | `Resistor_SMD:R_0402_1005Metric` |  |  |
| `C74` | 1uF | `Capacitor_SMD:C_0402_1005Metric` |  |  |
| `SW2` | RESET | `Button_Switch_SMD:SW_SPST_TL3342` |  | Reset button |
| `R39` | 10k | `Resistor_SMD:R_0402_1005Metric` |  |  |
| `SW3` | BOOT | `Button_Switch_SMD:SW_SPST_TL3342` |  | BOOT button |
| `R40` | 10k | `Resistor_SMD:R_0402_1005Metric` |  |  |
| `R41` | 4.7k | `Resistor_SMD:R_0402_1005Metric` |  |  |
| `R42` | 4.7k | `Resistor_SMD:R_0402_1005Metric` |  |  |
| `R43` | 10k | `Resistor_SMD:R_0402_1005Metric` |  |  |
| `R44` | 10k | `Resistor_SMD:R_0402_1005Metric` |  |  |
| `R45` | 100k | `Resistor_SMD:R_0402_1005Metric` |  |  |
| `L3` | 2.4nH | `Inductor_SMD:L_0402_1005Metric` |  | Existing 2.4 GHz matching; tune in RF lab |
| `C75` | 1.5pF | `Capacitor_SMD:C_0402_1005Metric` |  |  |
| `C76` | 1.5pF | `Capacitor_SMD:C_0402_1005Metric` |  |  |
| `RF1` | 2.4GHz | `Connector_Coaxial:U.FL_Hirose_U.FL-R-SMT-1_Vertical` |  | Existing 2.4 GHz antenna connector |

Block nets: `+3V3`, `ANT_2G4`, `ANT_2G4_MATCH`, `BOOT_N`, `GND`, `GPIO8_STRAP`, `I2C_SCL`, `I2C_SDA`, `LTE_UART_RX_3V3`, `LTE_UART_TX_3V3`, `MCP_INT`, `RESET_N`, `RS485_DE`, `RS485_RXD`, `RS485_TXD`, `RTC_INT`, `SPI_MISO`, `SPI_MOSI`, `SPI_SCK`, `USB_DM`, `USB_DP`, `VDDA_3V3`, `VDD_SPI_DEC`, `XTAL_N`, `XTAL_P`.

### 3.6 FLASH — LOG FLASH  U5 W25Q128

| Ref | Value | Footprint | DNP | Source |
|---|---|---|---|---|
| `U5` | W25Q128JVSIQ | `Package_SO:SOIC-8_5.23x5.23mm_P1.27mm` |  | W25Q128 pin description; /WP and /HOLD pulled high |
| `C77` | 100nF | `Capacitor_SMD:C_0402_1005Metric` |  |  |
| `R46` | 10k | `Resistor_SMD:R_0402_1005Metric` |  |  |

Block nets: `+3V3`, `FLASH_CS`, `GND`, `SPI_MISO`, `SPI_MOSI`, `SPI_SCK`.

### 3.7 USB — USB-C SERVICE  USB1 + D1

| Ref | Value | Footprint | DNP | Source |
|---|---|---|---|---|
| `USB1` | USB-C 16P | `Connector_USB:USB_C_Receptacle_HRO_TYPE-C-31-M-12` |  | USB-C 16-pin receptacle, USB 2.0 device |
| `D1` | USBLC6-2SC6 | `Package_TO_SOT_SMD:SOT-23-6` |  | USBLC6-2 flow-through ESD on USB data |
| `D2` | SMF5.0A | `Diode_SMD:D_SMF` |  | USB VBUS 5 V TVS |
| `R56` | 5.1k | `Resistor_SMD:R_0402_1005Metric` |  |  |
| `R57` | 5.1k | `Resistor_SMD:R_0402_1005Metric` |  |  |
| `C95` | 10uF | `Capacitor_SMD:C_0805_2012Metric` |  |  |
| `C96` | 100nF | `Capacitor_SMD:C_0402_1005Metric` |  |  |

Block nets: `GND`, `USB_CC1`, `USB_CC2`, `USB_DM`, `USB_DP`, `USB_VBUS`.

### 3.8 RTD1 — RTD CHANNEL 1  U2 MAX31865  PT1000 3-WIRE

| Ref | Value | Footprint | DNP | Source |
|---|---|---|---|---|
| `U2` | MAX31865ATP+T | `Package_DFN_QFN:TQFN-20-1EP_5x5mm_P0.65mm_EP3.25x3.25mm` |  | MAX31865 Pin Description; 3-wire reference circuit |
| `R47` | 4.02k 0.1% | `Resistor_SMD:R_0603_1608Metric` |  |  |
| `C78` | 100nF | `Capacitor_SMD:C_0402_1005Metric` |  |  |
| `C79` | 100nF | `Capacitor_SMD:C_0402_1005Metric` |  |  |
| `C80` | 10nF | `Capacitor_SMD:C_0402_1005Metric` |  |  |
| `R48` | 10k | `Resistor_SMD:R_0402_1005Metric` |  |  |
| `CN5` | RTD | `TerminalBlock:TerminalBlock_bornier-3_P5.08mm` |  | 3-wire PT1000 probe: A1 force, A2 sense, B return |

Block nets: `+3V3`, `GND`, `RTD1_A1`, `RTD1_A2`, `RTD1_B`, `RTD1_BIAS`, `RTD1_CS`, `RTD1_RREF_LO`, `SPI_MISO`, `SPI_MOSI`, `SPI_SCK`.

### 3.9 RTD2 — RTD CHANNEL 2  U6 MAX31865  PT1000 3-WIRE

| Ref | Value | Footprint | DNP | Source |
|---|---|---|---|---|
| `U6` | MAX31865ATP+T | `Package_DFN_QFN:TQFN-20-1EP_5x5mm_P0.65mm_EP3.25x3.25mm` |  | MAX31865 Pin Description; 3-wire reference circuit |
| `R49` | 4.02k 0.1% | `Resistor_SMD:R_0603_1608Metric` |  |  |
| `C81` | 100nF | `Capacitor_SMD:C_0402_1005Metric` |  |  |
| `C82` | 100nF | `Capacitor_SMD:C_0402_1005Metric` |  |  |
| `C83` | 10nF | `Capacitor_SMD:C_0402_1005Metric` |  |  |
| `R50` | 10k | `Resistor_SMD:R_0402_1005Metric` |  |  |
| `CN6` | RTD | `TerminalBlock:TerminalBlock_bornier-3_P5.08mm` |  | 3-wire PT1000 probe: A1 force, A2 sense, B return |

Block nets: `+3V3`, `GND`, `RTD2_A1`, `RTD2_A2`, `RTD2_B`, `RTD2_BIAS`, `RTD2_CS`, `RTD2_RREF_LO`, `SPI_MISO`, `SPI_MOSI`, `SPI_SCK`.

### 3.10 RTD3 — RTD CHANNEL 3  U7 MAX31865  PT1000 3-WIRE

| Ref | Value | Footprint | DNP | Source |
|---|---|---|---|---|
| `U7` | MAX31865ATP+T | `Package_DFN_QFN:TQFN-20-1EP_5x5mm_P0.65mm_EP3.25x3.25mm` |  | MAX31865 Pin Description; 3-wire reference circuit |
| `R51` | 4.02k 0.1% | `Resistor_SMD:R_0603_1608Metric` |  |  |
| `C84` | 100nF | `Capacitor_SMD:C_0402_1005Metric` |  |  |
| `C85` | 100nF | `Capacitor_SMD:C_0402_1005Metric` |  |  |
| `C86` | 10nF | `Capacitor_SMD:C_0402_1005Metric` |  |  |
| `R52` | 10k | `Resistor_SMD:R_0402_1005Metric` |  |  |
| `CN7` | RTD | `TerminalBlock:TerminalBlock_bornier-3_P5.08mm` |  | 3-wire PT1000 probe: A1 force, A2 sense, B return |

Block nets: `+3V3`, `GND`, `RTD3_A1`, `RTD3_A2`, `RTD3_B`, `RTD3_BIAS`, `RTD3_CS`, `RTD3_RREF_LO`, `SPI_MISO`, `SPI_MOSI`, `SPI_SCK`.

### 3.11 RTD4 — RTD CHANNEL 4  U8 MAX31865  PT1000 3-WIRE

| Ref | Value | Footprint | DNP | Source |
|---|---|---|---|---|
| `U8` | MAX31865ATP+T | `Package_DFN_QFN:TQFN-20-1EP_5x5mm_P0.65mm_EP3.25x3.25mm` |  | MAX31865 Pin Description; 3-wire reference circuit |
| `R53` | 4.02k 0.1% | `Resistor_SMD:R_0603_1608Metric` |  |  |
| `C87` | 100nF | `Capacitor_SMD:C_0402_1005Metric` |  |  |
| `C88` | 100nF | `Capacitor_SMD:C_0402_1005Metric` |  |  |
| `C89` | 10nF | `Capacitor_SMD:C_0402_1005Metric` |  |  |
| `R54` | 10k | `Resistor_SMD:R_0402_1005Metric` |  |  |
| `CN8` | RTD | `TerminalBlock:TerminalBlock_bornier-3_P5.08mm` |  | 3-wire PT1000 probe: A1 force, A2 sense, B return |

Block nets: `+3V3`, `GND`, `RTD4_A1`, `RTD4_A2`, `RTD4_B`, `RTD4_BIAS`, `RTD4_CS`, `RTD4_RREF_LO`, `SPI_MISO`, `SPI_MOSI`, `SPI_SCK`.

### 3.12 BME — ENVIRONMENT  U10 BME280

| Ref | Value | Footprint | DNP | Source |
|---|---|---|---|---|
| `U10` | BME280 | `Package_LGA:Bosch_LGA-8_2.5x2.5mm_P0.65mm_ClockwisePinNumbering` |  | BME280 I2C mode: CSB high, SDO low -> 0x76 |
| `C90` | 100nF | `Capacitor_SMD:C_0402_1005Metric` |  |  |
| `C91` | 10nF | `Capacitor_SMD:C_0402_1005Metric` |  |  |

Block nets: `+3V3`, `GND`, `I2C_SCL`, `I2C_SDA`.

### 3.13 RTC — RTC  U11 RV-3032-C7 + ML621 BACKUP

| Ref | Value | Footprint | DNP | Source |
|---|---|---|---|---|
| `U11` | RV-3032-C7 | `Package_SON:MicroCrystal_RV-3032-C7` |  | RV-3032-C7 pin description; EVI tied low |
| `BT1` | ML621 3.0V 5.8mAh | `Battery:BatteryHolder_Keystone_3034_1x20mm` |  | ML621 rechargeable cell; TCM=3.0 V, TCR=2 kOhm in FW |
| `C92` | 100nF | `Capacitor_SMD:C_0402_1005Metric` |  |  |
| `C93` | 100nF | `Capacitor_SMD:C_0402_1005Metric` |  |  |
| `C56` | 0.1F 5.5V | `Capacitor_SMD:C_1210_3225Metric` | yes |  |

Block nets: `+3V3`, `GND`, `I2C_SCL`, `I2C_SDA`, `RTC_INT`, `VBAT_RTC`.

### 3.14 MCP — GPIO EXPANDER  U16 MCP23017

| Ref | Value | Footprint | DNP | Source |
|---|---|---|---|---|
| `U16` | MCP23017-E/SS | `Package_SO:SSOP-28_5.3x10.2mm_P0.65mm` |  | MCP23017 pinout; A0-A2=GND -> 0x20 |
| `C94` | 100nF | `Capacitor_SMD:C_0402_1005Metric` |  |  |
| `R55` | 10k | `Resistor_SMD:R_0402_1005Metric` |  |  |

Block nets: `+3V3`, `FLASH_CS`, `GND`, `I2C_SCL`, `I2C_SDA`, `LTE_NETLIGHT_3V3`, `LTE_PG`, `LTE_PWRKEY_G`, `LTE_PWR_EN`, `LTE_RESET_G`, `LTE_RI_3V3`, `LTE_STATUS_3V3`, `MCP_INT`, `MCP_RST`, `PGOOD_5V`, `PWRMUX_ST`, `RTC_INT`, `RTD1_CS`, `RTD2_CS`, `RTD3_CS`, `RTD4_CS`.

### 3.15 BUCK4 — 4.0 V LTE BUCK  U14 TPS62130A

| Ref | Value | Footprint | DNP | Source |
|---|---|---|---|---|
| `U14` | TPS62130ARGTR | `Package_DFN_QFN:VQFN-16-1EP_3x3mm_P0.5mm_EP1.68x1.68mm` |  | TPS62130A Pin Functions; FSW=DEF=GND |
| `R34` | 330k | `Resistor_SMD:R_0402_1005Metric` |  |  |
| `R35` | 82.5k | `Resistor_SMD:R_0402_1005Metric` |  |  |
| `R36` | 100k | `Resistor_SMD:R_0402_1005Metric` |  |  |
| `R37` | 100k | `Resistor_SMD:R_0402_1005Metric` |  |  |
| `C60` | 10uF | `Capacitor_SMD:C_0805_2012Metric` |  |  |
| `C61` | 100nF | `Capacitor_SMD:C_0402_1005Metric` |  |  |
| `C62` | 3.3nF | `Capacitor_SMD:C_0402_1005Metric` |  |  |
| `L6` | 2.2uH | `Inductor_SMD:L_1210_3225Metric` |  | TPS62130A recommended 2.2 uH |
| `C63` | 22uF | `Capacitor_SMD:C_1206_3216Metric` |  |  |
| `C64` | 22uF | `Capacitor_SMD:C_1206_3216Metric` |  |  |
| `C65` | 100nF | `Capacitor_SMD:C_0402_1005Metric` |  |  |

Block nets: `+3V3`, `GND`, `LTE_FB`, `LTE_PG`, `LTE_PWR_EN`, `LTE_SS`, `SW_4V`, `VOUT_4V`, `VSYS`.

### 3.16 LTE_PWR — LTE VBAT  U14 OUTPUT / BULK / TVS

| Ref | Value | Footprint | DNP | Source |
|---|---|---|---|---|
| `L8` | Ferrite BLM21PG300SN1D | `Inductor_SMD:L_0805_2012Metric` |  | A7672X HW design 3.1.1: ferrite on VBAT if noise present |
| `C97` | 330uF | `Capacitor_SMD:CP_Elec_6.3x7.7` |  |  |
| `C98` | 100uF | `Capacitor_SMD:C_1210_3225Metric` |  |  |
| `C99` | 1uF | `Capacitor_SMD:C_0402_1005Metric` |  |  |
| `C100` | 100nF | `Capacitor_SMD:C_0402_1005Metric` |  |  |
| `C101` | 33pF | `Capacitor_SMD:C_0402_1005Metric` |  |  |
| `C102` | 10pF | `Capacitor_SMD:C_0402_1005Metric` |  |  |
| `D8` | SMBJ5.0A | `Diode_SMD:D_SMB` |  | A7672X HW design: VBAT TVS, clamp < 10 V |

Block nets: `GND`, `LTE_VBAT`, `VOUT_4V`.

### 3.17 LTE — LTE MODULE  U12 A7672E  CAT-1

| Ref | Value | Footprint | DNP | Source |
|---|---|---|---|---|
| `U12` | A7672E | `Package_LCC:A7672E_LCC-124` |  | A7672X Hardware Design Table 3 |
| `R58` | 680k 1% | `Resistor_SMD:R_0402_1005Metric` |  |  |
| `R59` | 470k 1% | `Resistor_SMD:R_0402_1005Metric` |  |  |
| `Q2` | 2N7002 | `Package_TO_SOT_SMD:SOT-23` |  | A7672X PWRKEY: open-drain low 50 ms; internal pull-up to VBAT |
| `Q3` | 2N7002 | `Package_TO_SOT_SMD:SOT-23` |  | A7672X RESET: open-drain low 2.5 s; internal pull-up to VBAT |
| `R60` | 100k | `Resistor_SMD:R_0402_1005Metric` |  |  |
| `R61` | 100k | `Resistor_SMD:R_0402_1005Metric` |  |  |
| `C103` | 1uF | `Capacitor_SMD:C_0402_1005Metric` |  |  |
| `C104` | 100nF | `Capacitor_SMD:C_0402_1005Metric` |  |  |

Block nets: `ANT_LTE_MOD`, `GND`, `LTE_NETLIGHT_1V8`, `LTE_PWRKEY`, `LTE_PWRKEY_G`, `LTE_RESET`, `LTE_RESET_G`, `LTE_RI_1V8`, `LTE_STATUS_1V8`, `LTE_UART_RX_1V8`, `LTE_UART_TX_1V8`, `LTE_VBAT`, `LTE_VBAT_ADC`, `LTE_VDD_1V8`, `SIM_CLK`, `SIM_DATA`, `SIM_DET`, `SIM_RST`, `SIM_VDD`.

### 3.18 LEVEL — 1.8 V / 3.3 V LEVEL SHIFT  U15 TXS0108E

| Ref | Value | Footprint | DNP | Source |
|---|---|---|---|---|
| `U15` | TXS0108EPWR | `Package_SO:TSSOP-20_4.4x6.5mm_P0.65mm` |  | TXS0108E pin configuration; VCCA=1.8 V, VCCB=3.3 V |
| `R62` | 10k | `Resistor_SMD:R_0402_1005Metric` |  |  |
| `C105` | 100nF | `Capacitor_SMD:C_0402_1005Metric` |  |  |
| `C106` | 100nF | `Capacitor_SMD:C_0402_1005Metric` |  |  |

Block nets: `+3V3`, `GND`, `LTE_NETLIGHT_1V8`, `LTE_NETLIGHT_3V3`, `LTE_RI_1V8`, `LTE_RI_3V3`, `LTE_STATUS_1V8`, `LTE_STATUS_3V3`, `LTE_UART_RX_1V8`, `LTE_UART_RX_3V3`, `LTE_UART_TX_1V8`, `LTE_UART_TX_3V3`, `LTE_VDD_1V8`, `TXS_OE`.

### 3.19 SIM — SIM SOCKET + ESD  J3 / D5 / D6

| Ref | Value | Footprint | DNP | Source |
|---|---|---|---|---|
| `J3` | SIM 2FF + DET | `Connector_JAE:JAE_SIM_Card_SF72S006` |  | JAE SF72S006: C1 VDD, C2 RST, C3 CLK, C5 GND, C7 I/O, CSW/DSW card detect |
| `D5` | USBLC6-2SC6 | `Package_TO_SOT_SMD:SOT-23-6` |  | SIM ESD: USBLC6-2 substitute for ESDA6V1W5 (data + clock) |
| `D6` | USBLC6-2SC6 | `Package_TO_SOT_SMD:SOT-23-6` |  | SIM ESD: USBLC6-2 substitute for ESDA6V1W5 (reset + VDD) |

Block nets: `GND`, `SIM_CLK`, `SIM_DATA`, `SIM_DET`, `SIM_RST`, `SIM_VDD`.

### 3.20 ANT — LTE ANTENNA  RF2

| Ref | Value | Footprint | DNP | Source |
|---|---|---|---|---|
| `R63` | 0R | `Resistor_SMD:R_0402_1005Metric` |  |  |
| `C107` | DNP | `Capacitor_SMD:C_0402_1005Metric` | yes |  |
| `C108` | DNP | `Capacitor_SMD:C_0402_1005Metric` | yes |  |
| `RF2` | LTE | `Connector_Coaxial:U.FL_Hirose_U.FL-R-SMT-1_Vertical` |  | LTE antenna connector |

Block nets: `ANT_LTE`, `ANT_LTE_MOD`, `GND`.

### 3.21 RS485 — ISOLATED RS-485  U17 ADM2587E

| Ref | Value | Footprint | DNP | Source |
|---|---|---|---|---|
| `U17` | ADM2587E | `Package_SO:SOIC-20W_7.5x12.8mm_P1.27mm` |  | ADM2587E Table 9; VISOOUT tied to VISOIN; 3.3 V VDD |
| `C109` | 100nF | `Capacitor_SMD:C_0402_1005Metric` |  |  |
| `C110` | 10uF | `Capacitor_SMD:C_0805_2012Metric` |  |  |
| `C111` | 100nF | `Capacitor_SMD:C_0402_1005Metric` |  |  |
| `C112` | 10uF | `Capacitor_SMD:C_0805_2012Metric` |  |  |
| `R64` | 120R | `Resistor_SMD:R_0402_1005Metric` | yes |  |
| `J2` | TERM | `Connector_PinHeader_2.54mm:PinHeader_1x02_P2.54mm_Vertical` |  | Termination jumper: fit to enable 120 ohm |
| `R65` | 680R | `Resistor_SMD:R_0402_1005Metric` |  |  |
| `R66` | 680R | `Resistor_SMD:R_0402_1005Metric` |  |  |
| `D7` | SM712 | `Package_TO_SOT_SMD:SOT-23` |  | SM712 RS-485 bus TVS |
| `J4` | RS485 | `TerminalBlock:TerminalBlock_bornier-3_P5.08mm` |  | RS-485 A / B / isolated ground |

Block nets: `+3V3`, `GND`, `ISO_GND`, `RS485_A`, `RS485_B`, `RS485_DE`, `RS485_RXD`, `RS485_TXD`, `TERM_NODE`, `VISO_3V3`.

### 3.22 TP — TEST POINTS

| Ref | Value | Footprint | DNP | Source |
|---|---|---|---|---|
| `TP1` | GND | `TestPoint:TestPoint_Pad_D1.0mm` |  | Test point |
| `TP2` | 3V3 | `TestPoint:TestPoint_Pad_D1.0mm` |  | Test point |
| `TP3` | 5V | `TestPoint:TestPoint_Pad_D1.0mm` |  | Test point |
| `TP4` | 4V | `TestPoint:TestPoint_Pad_D1.0mm` |  | Test point |
| `TP5` | SDA | `TestPoint:TestPoint_Pad_D1.0mm` |  | Test point |
| `TP6` | SCL | `TestPoint:TestPoint_Pad_D1.0mm` |  | Test point |
| `TP7` | 485A | `TestPoint:TestPoint_Pad_D1.0mm` |  | Test point |
| `TP8` | 485B | `TestPoint:TestPoint_Pad_D1.0mm` |  | Test point |

Block nets: `+3V3`, `GND`, `I2C_SCL`, `I2C_SDA`, `RS485_A`, `RS485_B`, `VOUT_4V`, `VOUT_5V`.

### 3.23 PWR — ERC POWER FLAGS

| Ref | Value | Footprint | DNP | Source |
|---|---|---|---|---|
| `PF1` | GND | `` |  | ERC power source flag |
| `PF2` | ISO_GND | `` |  | ERC power source flag |
| `PF3` | VIN_PROT | `` |  | ERC power source flag |
| `PF4` | VOUT_5V | `` |  | ERC power source flag |
| `PF5` | USB_VBUS | `` |  | ERC power source flag |
| `PF6` | VOUT_4V | `` |  | ERC power source flag |
| `PF7` | LTE_VBAT | `` |  | ERC power source flag |
| `PF8` | VDDA_3V3 | `` |  | ERC power source flag |

Block nets: `GND`, `ISO_GND`, `LTE_VBAT`, `USB_VBUS`, `VDDA_3V3`, `VIN_PROT`, `VOUT_4V`, `VOUT_5V`.

---

## 4. Net table (authoritative)

One row per named net. A net is complete when every listed pin is on it and no other pin is. This is the same data as `hardware/cch01-connections.md`, grouped by net instead of by part.

| Net | Nodes | Pins (ref.pin) |
|---|---:|---|
| `+3V3` | 63 | U4.1, U4.3, C57.1, C58.1, C59.1, R36.1, U3.2, U3.3, U3.11, U3.17, L7.1, C66.1, C67.1, C68.1, R38.1, R39.1, R40.1, R41.1, R42.1, R43.1, R44.1, U5.3, U5.7, U5.8, C77.1, R46.1, U2.19, U2.20, C78.1, C79.1, R48.1, U6.19, U6.20, C81.1, C82.1, R50.1, U7.19, U7.20, C84.1, C85.1, R52.1, U8.19, U8.20, C87.1, C88.1, R54.1, U10.2, U10.6, U10.8, C90.1, C91.1, U11.6, C92.1, U16.9, C94.1, R55.1, U15.20, C106.1, U17.2, U17.8, C109.1, C110.1, TP2.1 |
| `ANT_2G4` | 3 | L3.2, C76.1, RF1.1 |
| `ANT_2G4_MATCH` | 3 | U3.1, L3.1, C75.1 |
| `ANT_LTE` | 3 | R63.2, C108.1, RF2.1 |
| `ANT_LTE_MOD` | 3 | U12.60, R63.1, C107.1 |
| `BOOT_N` | 3 | U3.15, R39.2, SW3.1 |
| `BUCK_BOOT` | 2 | U1.7, C40.1 |
| `BUCK_EN` | 3 | U1.2, R24.2, R25.1 |
| `BUCK_FB` | 3 | U1.5, R27.2, R28.1 |
| `BUCK_RT` | 2 | U1.4, R26.1 |
| `FLASH_CS` | 3 | U5.1, R46.2, U16.25 |
| `GND` | 192 | J1.2, D3.2, R23.2, C37.2, C38.2, C39.2, U1.1, U1.9, R25.2, R26.2, R28.2, C41.2, C42.2, C43.2, C44.2, C45.2, R30.2, U13.3, U13.4, U13.5, U13.12, R32.2, R33.2, C46.2, C47.2, C48.2, C49.2, C50.2, C51.2, C52.2, C53.2, U4.4, U4.6, U4.9, C54.2, C55.2, C57.2, C58.2, C59.2, U14.6, U14.7, U14.8, U14.15, U14.16, R35.2, R37.2, C60.2, C61.2, C62.2, C63.2, C64.2, C65.2, U3.33, C66.2, C67.2, C68.2, C69.2, C70.2, C71.2, X1.2, X1.4, C72.2, C73.2, C74.2, SW2.2, SW3.2, R45.2, C75.2, C76.2, U5.4, C77.2, U2.10, U2.15, U2.16, U2.21, C78.2, C79.2, U6.10, U6.15, U6.16, U6.21, C81.2, C82.2, U7.10, U7.15, U7.16, U7.21, C84.2, C85.2, U8.10, U8.15, U8.16, U8.21, C87.2, C88.2, U10.1, U10.5, U10.7, C90.2, C91.2, U11.4, U11.5, BT1.2, C92.2, C93.2, C56.2, U16.10, U16.15, U16.16, U16.17, U16.29, C94.2, USB1.A1, USB1.A12, USB1.B1, USB1.B12, D1.2, D2.2, R56.2, R57.2, C95.2, C96.2, C97.2, C98.2, C99.2, C100.2, C101.2, C102.2, D8.2, U12.2, U12.17, U12.18, U12.29, U12.39, U12.45, U12.46, U12.54, U12.58, U12.59, U12.61, U12.62, U12.63, U12.64, U12.65, U12.69, U12.70, U12.71, U12.72, U12.73, U12.74, U12.75, U12.76, U12.77, U12.78, U12.79, U12.80, U12.81, U12.82, U12.83, U12.84, U12.85, U12.86, U12.87, U12.88, U12.89, U12.91, U12.92, U12.94, R59.2, Q2.2, Q3.2, R60.2, R61.2, C103.2, C104.2, U15.10, C105.2, C106.2, J3.C5, J3.DSW, D5.2, D6.2, C107.2, C108.2, U17.1, U17.3, U17.9, U17.10, C109.2, C110.2, TP1.1, PF1.1 |
| `GPIO8_STRAP` | 2 | U3.14, R40.2 |
| `I2C_SCL` | 6 | U3.5, R42.2, U10.4, U11.8, U16.12, TP6.1 |
| `I2C_SDA` | 6 | U3.4, R41.2, U10.3, U11.2, U16.13, TP5.1 |
| `ISO_GND` | 10 | U17.11, U17.14, U17.16, U17.20, C111.2, C112.2, R66.2, D7.3, J4.3, PF2.1 |
| `LTE_FB` | 3 | U14.5, R34.2, R35.1 |
| `LTE_NETLIGHT_1V8` | 2 | U12.52, U15.5 |
| `LTE_NETLIGHT_3V3` | 2 | U16.2, U15.16 |
| `LTE_PG` | 3 | U14.4, R36.2, U16.7 |
| `LTE_PWRKEY` | 2 | U12.1, Q2.3 |
| `LTE_PWRKEY_G` | 3 | U16.26, Q2.1, R60.1 |
| `LTE_PWR_EN` | 3 | U14.13, R37.1, U16.6 |
| `LTE_RESET` | 2 | U12.16, Q3.3 |
| `LTE_RESET_G` | 3 | U16.27, Q3.1, R61.1 |
| `LTE_RI_1V8` | 2 | U12.4, U15.6 |
| `LTE_RI_3V3` | 2 | U16.5, U15.15 |
| `LTE_SS` | 2 | U14.9, C62.1 |
| `LTE_STATUS_1V8` | 2 | U12.66, U15.4 |
| `LTE_STATUS_3V3` | 2 | U16.1, U15.17 |
| `LTE_UART_RX_1V8` | 2 | U12.9, U15.3 |
| `LTE_UART_RX_3V3` | 2 | U3.16, U15.18 |
| `LTE_UART_TX_1V8` | 2 | U12.10, U15.2 |
| `LTE_UART_TX_3V3` | 2 | U3.13, U15.19 |
| `LTE_VBAT` | 13 | L8.2, C97.1, C98.1, C99.1, C100.1, C101.1, C102.1, D8.1, U12.55, U12.56, U12.57, R58.1, PF7.1 |
| `LTE_VBAT_ADC` | 3 | U12.51, R58.2, R59.1 |
| `LTE_VDD_1V8` | 5 | U12.15, C103.1, U15.1, R62.1, C105.1 |
| `MCP_INT` | 3 | U3.6, R43.2, U16.20 |
| `MCP_RST` | 2 | U16.18, R55.2 |
| `MUX_ILIM` | 2 | U13.10, R33.1 |
| `MUX_SS` | 2 | U13.11, C46.1 |
| `PGOOD_5V` | 4 | U1.6, R29.2, R30.1, U16.4 |
| `PWRMUX_ST` | 3 | R31.2, R32.1, U16.3 |
| `PWRMUX_ST_RAW` | 2 | U13.9, R31.1 |
| `RESET_N` | 4 | U3.7, R38.2, C74.1, SW2.1 |
| `RS485_A` | 7 | U17.13, U17.18, R64.1, R65.2, D7.1, J4.1, TP7.1 |
| `RS485_B` | 7 | U17.15, U17.17, J2.2, R66.1, D7.2, J4.2, TP8.1 |
| `RS485_DE` | 4 | U3.8, R45.1, U17.5, U17.6 |
| `RS485_RXD` | 2 | U3.27, U17.4 |
| `RS485_TXD` | 2 | U3.28, U17.7 |
| `RTC_INT` | 3 | R44.2, U11.3, U16.28 |
| `RTD1_A1` | 3 | U2.5, U2.6, CN5.1 |
| `RTD1_A2` | 3 | U2.7, C80.1, CN5.2 |
| `RTD1_B` | 4 | U2.8, U2.9, C80.2, CN5.3 |
| `RTD1_BIAS` | 3 | U2.1, U2.2, R47.1 |
| `RTD1_CS` | 3 | U2.13, R48.2, U16.21 |
| `RTD1_RREF_LO` | 3 | U2.3, U2.4, R47.2 |
| `RTD2_A1` | 3 | U6.5, U6.6, CN6.1 |
| `RTD2_A2` | 3 | U6.7, C83.1, CN6.2 |
| `RTD2_B` | 4 | U6.8, U6.9, C83.2, CN6.3 |
| `RTD2_BIAS` | 3 | U6.1, U6.2, R49.1 |
| `RTD2_CS` | 3 | U6.13, R50.2, U16.22 |
| `RTD2_RREF_LO` | 3 | U6.3, U6.4, R49.2 |
| `RTD3_A1` | 3 | U7.5, U7.6, CN7.1 |
| `RTD3_A2` | 3 | U7.7, C86.1, CN7.2 |
| `RTD3_B` | 4 | U7.8, U7.9, C86.2, CN7.3 |
| `RTD3_BIAS` | 3 | U7.1, U7.2, R51.1 |
| `RTD3_CS` | 3 | U7.13, R52.2, U16.23 |
| `RTD3_RREF_LO` | 3 | U7.3, U7.4, R51.2 |
| `RTD4_A1` | 3 | U8.5, U8.6, CN8.1 |
| `RTD4_A2` | 3 | U8.7, C89.1, CN8.2 |
| `RTD4_B` | 4 | U8.8, U8.9, C89.2, CN8.3 |
| `RTD4_BIAS` | 3 | U8.1, U8.2, R53.1 |
| `RTD4_CS` | 3 | U8.13, R54.2, U16.24 |
| `RTD4_RREF_LO` | 3 | U8.3, U8.4, R53.2 |
| `SIM_CLK` | 4 | U12.32, J3.C3, D5.3, D5.4 |
| `SIM_DATA` | 4 | U12.31, J3.C7, D5.1, D5.6 |
| `SIM_DET` | 2 | U12.34, J3.CSW |
| `SIM_RST` | 4 | U12.33, J3.C2, D6.1, D6.6 |
| `SIM_VDD` | 7 | U12.30, C104.1, J3.C1, D5.5, D6.3, D6.4, D6.5 |
| `SPI_MISO` | 6 | U3.10, U5.2, U2.14, U6.14, U7.14, U8.14 |
| `SPI_MOSI` | 6 | U3.12, U5.5, U2.11, U6.11, U7.11, U8.11 |
| `SPI_SCK` | 6 | U3.9, U5.6, U2.12, U6.12, U7.12, U8.12 |
| `SW_4V` | 4 | U14.1, U14.2, U14.3, L6.1 |
| `SW_5V` | 3 | U1.8, C40.2, L1.1 |
| `TERM_NODE` | 2 | R64.2, J2.1 |
| `TXS_OE` | 2 | U15.11, R62.2 |
| `USB_CC1` | 2 | USB1.A5, R56.1 |
| `USB_CC2` | 2 | USB1.B5, R57.1 |
| `USB_DM` | 5 | U3.25, USB1.A7, USB1.B7, D1.3, D1.4 |
| `USB_DP` | 5 | U3.26, USB1.A6, USB1.B6, D1.1, D1.6 |
| `USB_VBUS` | 12 | U13.2, C49.1, C50.1, USB1.A4, USB1.A9, USB1.B4, USB1.B9, D1.5, D2.1, C95.1, C96.1, PF5.1 |
| `VBAT_RTC` | 4 | U11.1, BT1.1, C93.1, C56.1 |
| `VDDA_3V3` | 6 | U3.31, U3.32, L7.2, C69.1, C70.1, PF8.1 |
| `VDD_SPI_DEC` | 2 | U3.18, C71.1 |
| `VIN_24V` | 2 | J1.1, F1.1 |
| `VIN_FUSED` | 4 | F1.2, D3.1, Q1.3, D4.1 |
| `VIN_GATE` | 3 | Q1.1, R23.1, D4.2 |
| `VIN_PROT` | 10 | Q1.2, Q1.4, C37.1, C38.1, C39.1, U1.3, R24.1, C41.1, C42.1, PF3.1 |
| `VISO_3V3` | 5 | U17.12, U17.19, C111.1, C112.1, R65.1 |
| `VOUT_4V` | 9 | U14.14, R34.1, L6.2, C63.1, C64.1, C65.1, L8.1, TP4.1, PF6.1 |
| `VOUT_5V` | 12 | R27.1, L1.2, C43.1, C44.1, C45.1, R29.1, U13.6, U13.7, C47.1, C48.1, TP3.1, PF4.1 |
| `VSYS` | 14 | U13.1, U13.8, C51.1, C52.1, C53.1, U4.5, U4.8, C54.1, C55.1, U14.10, U14.11, U14.12, C60.1, C61.1 |
| `XTAL_N` | 3 | U3.29, X1.3, C73.1 |
| `XTAL_P` | 3 | U3.30, X1.1, C72.1 |

---

## 5. Verification checklist

- [ ] 184 components placed (no duplicates, no missing refs).
- [ ] 105 named nets; 0 single-pin nets.
- [ ] 97 pins intentionally no-connect, each flagged.
- [ ] Power flags on `GND`, `ISO_GND`, `VIN_PROT`, `VOUT_5V`, `USB_VBUS`, `VOUT_4V`, `LTE_VBAT`, `VDDA_3V3`.
- [ ] EasyEDA ERC clean (or every warning documented).
- [ ] Netlist diff against `hardware/cch01.net` is empty.

## 6. Items that still need a supplier footprint

- `Package_LCC:A7672E_LCC-124` (`U12`, A7672E 124-pin LCC).
- `Package_SON:MicroCrystal_RV-3032-C7` (`U11`, RV-3032-C7).

Both must come from the EasyEDA library or be created before layout.
