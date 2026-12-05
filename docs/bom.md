# Bill of materials — CCH-01 rev B

**Source of truth:** `hardware/cch01-bom.csv` (one row per part) and
`hardware/cch01-bom-summary.csv` (grouped by value/footprint), both generated from
`hardware/cch01_design.py`.
**Manufacturing target:** JLCPCB assembly.
**Status:** rev-B baseline. LCSC stock and assembly class must be checked before ordering; the
LCSC codes below are the known baseline codes and are **not** yet confirmed for every new part.

> This document records the key parts and passive groups so the design intent is reviewable
> without opening the project. The generated CSVs are authoritative for refs and quantities.

---

## 1. Key integrated circuits and modules

| Ref | Manufacturer part | LCSC | Package | Function | Notes |
|---|---|---|---|---|---|
| U1 | `LMR38020FSQDDARQ1` | C20345530 | HSOP-8 | 24 V → 5 V synchronous buck | 4.2–80 V in, 2 A, 400 kHz |
| U2, U6, U7, U8 | `MAX31865ATP+T` | C118474 | TQFN-20 EP | PT1000 RTD front end ×4 | 3-wire, 4.02 kΩ RREF |
| U3 | `ESP32-C3FN4` | C2848860 | QFN-32 EP | MCU, RISC-V, 4 MB flash | Fixed; frozen pin map |
| U4 | `TLV76733QWDRBRQ1` | C5220143 | VSON-8 | 5 V → 3.3 V LDO | 1 A, fixed 3.3 V |
| U5 | `W25Q128JVSIQ` | C97521 | SOIC-8 | 16 MB SPI NOR log | CS from MCP23017 |
| U10 | `BME280` | C92489 | LGA-8 | T / RH / pressure | I²C 0x76 |
| U11 | `RV-3032-C7-32.768kHz-2.5PPM-TA-QC` | C5127802 | SMD 3215-8P | Battery-backed RTC | I²C 0x51; ML621 backup |
| U12 | `A7672E` | TBD | LCC-124 | LTE Cat-1 modem | Custom footprint |
| U13 | `TPS2121RUXR` | TBD | VQFN-HR-12 | 5 V / USB power mux | IN1 = 5 V buck priority |
| U14 | `TPS62130ARGTR` | TBD | VQFN-16 | 5 V → 4.0 V LTE buck | 2.5 MHz, 2.2 µH |
| U15 | `TXS0108EPWR` | TBD | TSSOP-20 | 1.8 V ↔ 3.3 V level shift | VCCA = A7672E VDD_1V8 |
| U16 | `MCP23017-E/SS` | TBD | SSOP-28 | I²C GPIO expander | 0x20; CS + modem control |
| U17 | `ADM2587E` | TBD | SOIC-20W | Isolated RS-485 transceiver | 3.3 V VDD, integrated DC-DC |
| X1 | `X322540MMB4SI` | C5210647 | 3225-4P | 40 MHz crystal | 15 pF loads, no series L |
| USB1 | `USB-C 16P` | C52209111 | SMD | USB-C receptacle | USB 2.0 device |
| RF1, RF2 | `BWIPX-1-001E` | C496552 | SMD | U.FL antenna connectors | 2.4 GHz + LTE |
| D1, D5, D6 | `USBLC6-2SC6` | C323793 | SOT-23-6 | USB / SIM ESD | D5/D6 replace ESDA6V1W5 |
| D2 | `SMF5.0A` | C132591 | SOD-123 | USB VBUS TVS | 5 V stand-off |
| D3 | `SMBJ33A` | TBD | SMB | 24 V TVS | 33 V stand-off |
| D4 | `BZT52C15` | TBD | SOD-123 | Reverse-FET gate clamp | 15 V |
| D7 | `SM712` | TBD | SOT-23 | RS-485 bus TVS | Asymmetric |
| D8 | `SMBJ5.0A` | TBD | SMB | LTE VBAT TVS | Clamp < 10 V |
| Q1 | `DMP6023LE` | TBD | SOT-223 | Reverse-polarity P-FET | S in, D out |
| Q2, Q3 | `2N7002` | TBD | SOT-23 | PWRKEY / RESET open-drain | Isolate 4 V domain |
| F1 | 1.5 A slow fuse | TBD | 1206 | 24 V input fuse | |
| BT1 | `ML621` 3.0 V 5.8 mAh | TBD | Holder | RTC backup | −20…+60 °C only |
| SW2, SW3 | `TS-1088-AR02016` | C720477 | SMD | Reset / BOOT buttons | |
| J1 | 24 V terminal | TBD | 5.08 mm 2-pin | 24 V input | |
| J2 | 2-pin header | TBD | 2.54 mm | RS-485 termination jumper | |
| J3 | `JAE SF72S006` | TBD | SIM 2FF | SIM socket + card detect | |
| J4 | RS-485 terminal | TBD | 5.08 mm 3-pin | A / B / ISO_GND | |
| CN5–CN8 | `XY2500R-G-3.5-3P` | C880573 | 3.5 mm 3-pin | PT1000 probe connectors | 3-wire |

> `U9` is reserved and unused. The designator sequence is U1–U8, U10–U17.

---

## 2. Connectors and interfaces

| Ref | Part | Interface | Pinout / use |
|---|---|---|---|
| USB1 | USB-C 16-pin | Native USB 2.0 device | VBUS, GND, D+, D−, CC1, CC2; SBU no-connect |
| RF1 | U.FL | 2.4 GHz antenna | SIG, GND |
| RF2 | U.FL | LTE antenna | SIG, GND |
| J1 | 5.08 mm 2-pin | 24 V input | `VIN_24V`, `GND` |
| J2 | 2.54 mm 2-pin | RS-485 termination | Fits the 120 Ω `R64` |
| J3 | JAE SF72S006 | SIM | VDD, RST, CLK, GND, VPP, I/O, CSW/DSW |
| J4 | 5.08 mm 3-pin | RS-485 | `RS485_A`, `RS485_B`, `ISO_GND` |
| CN5–CN8 | 3.5 mm 3-pin | PT1000 | `A1_x`, `A2_x`, `B_x` |
| TP1–TP8 | 1.0 mm pad | Test points | GND, 3V3, 5V, 4V, SDA, SCL, 485A, 485B |

### 3-wire RTD mapping

| Connector pin | Net | MAX31865 pin |
|---:|---|---|
| 1 | `RTDx_A1` | `FORCE+` + `FORCE2` |
| 2 | `RTDx_A2` | `RTDIN+` |
| 3 | `RTDx_B` | `RTDIN−` + `FORCE−` |

Confirm the connector pin numbering against the selected connector datasheet and the probe
assembly before building cables.

---

## 3. Passive groups

Exact refs are in `hardware/cch01-bom.csv`. Grouped summary:

### Capacitors

| Value | Package | Qty | Use |
|---|---|---:|---|
| 100 nF | 0402 | 34 | Local decoupling |
| 10 µF | 0805 | 9 | Rail bulk |
| 22 µF | 1206 | 6 | Buck output / VSYS bulk |
| 1 µF | 0402 | 7 | Rail / EN / SS |
| 10 nF | 0402 | 5 | RTD differential |
| 15 pF | 0402 | 2 | 40 MHz crystal load |
| 1.5 pF | 0402 | 2 | 2.4 GHz match |
| 10 µF / 50 V | 1206 | 3 | 24 V input |
| 3.3 nF | 0402 | 1 | TPS62130A SS |
| 33 pF | 0402 | 1 | LTE VBAT |
| 10 pF | 0402 | 1 | LTE VBAT |
| 330 µF | 6.3×7.7 elec | 1 | LTE burst bulk |
| 100 µF | 1210 | 1 | LTE bulk |
| 0.1 F 5.5 V | 1210 | 1 (DNP) | Supercap alternative to ML621 |

### Resistors

| Value | Package | Qty | Use |
|---|---|---:|---|
| 10 kΩ | 0402 | 13 | Pull-ups / straps |
| 100 kΩ | 0402 | 10 | Dividers / enables |
| 4.7 kΩ | 0402 | 2 | I²C pull-ups |
| 5.1 kΩ | 0402 | 2 | USB-C CC pull-downs |
| 4.02 kΩ 0.1 % | 0603 | 4 | MAX31865 reference |
| 64.9 kΩ | 0402 | 1 | LMR38020 RT (400 kHz) |
| 24.9 kΩ | 0402 | 1 | LMR38020 FB bottom |
| 6.8 kΩ | 0402 | 1 | LMR38020 EN divider |
| 36 kΩ | 0402 | 1 | TPS2121 ILIM (~3 A) |
| 150 kΩ | 0402 | 1 | 5 V PG divider |
| 330 kΩ | 0402 | 1 | TPS62130A FB top |
| 82.5 kΩ | 0402 | 1 | TPS62130A FB bottom |
| 680 kΩ 1 % | 0402 | 1 | VBAT_ADC divider top |
| 470 kΩ 1 % | 0402 | 1 | VBAT_ADC divider bottom |
| 680 Ω | 0402 | 2 | RS-485 bias |
| 0 Ω | 0402 | 1 | LTE antenna series |
| 120 Ω | 0402 | 1 (DNP) | RS-485 termination via J2 |

### Inductors / ferrites

| Value | Package | Qty | Use |
|---|---|---:|---|
| 22 µH | 1210 | 1 | 5 V buck |
| 2.2 µH | 1210 | 1 | 4 V buck |
| 2.4 nH | 0402 | 1 | 2.4 GHz match |
| 600 Ω @ 100 MHz | 0603 | 1 | VDDA filter |
| `BLM21PG300SN1D` | 0805 | 1 | LTE VBAT ferrite |

---

## 4. BOM gaps / not yet selected

| Function | Status | Notes |
|---|---|---|
| LCSC codes for new parts | **Open** | MCP23017, ADM2587E, A7672E, TPS2121, TPS62130A, TXS0108E, ML621, SM712, 2N7002, DMP6023LE, SMBJ parts, fuse, connectors |
| A7672E exact variant | **Open** | Band set and suffix |
| 24 V input protection values | Provisional | F1/D3/Q1/D4 chosen; verify against the installation surge spec |
| RS-485 isolation rating | Provisional | ADM2587E; verify working voltage vs installation |
| RTC backup | Chosen | ML621, but limited to −20…+60 °C; supercap `C56` is DNP alternative |
| Probe assembly | **Open** | Cable, sheath, connector IP rating |
| Enclosure / mounting | **Open** | Mechanical, IP rating |

---

## 5. Procurement rules

1. Check the manufacturer datasheet, exact package and EasyEDA footprint before ordering.
2. Check the LCSC part number and current stock; “similar” part numbers are not interchangeable.
3. Confirm the JLCPCB assembly class (Basic vs Extended) and the assembly fee impact.
4. Confirm the operating-temperature range for every part used in the cold chamber. The ML621
   backup cell and the electrolytic `C97` are the two parts to check first.
5. Confirm the lifecycle status; avoid NRND parts for a production design.
6. For polarized parts (USB-C, electrolytics, diodes), check the JLCPCB rotation/orientation in
   the CPL file.
7. Two footprints are custom and must come from the EasyEDA library or be created before layout:
   `Package_LCC:A7672E_LCC-124` and `Package_SON:MicroCrystal_RV-3032-C7`.
