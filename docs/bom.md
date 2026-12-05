# Bill of materials — CCH-01

**Snapshot:** 5 December 2026, extracted from the EasyEDA backup
`Cold Storage_2026-12-05-19-54.epro2`.
**Manufacturing target:** JLCPCB assembly.
**Status:** functional baseline; LCSC stock and assembly class must be checked before ordering.

> The authoritative BOM is the EasyEDA Pro export. This document records the key parts and the
> passive groups so the design intent is reviewable without opening the project.

---

## 1. Key integrated circuits and modules

| Ref | Manufacturer part | LCSC | Package | Function | Notes |
|---|---|---|---|---|---|
| U1 | `LMR38020FSQDDARQ1` | C20345530 | SOP-8 | 24 V → 5 V synchronous buck | 4.2–80 V input, 2 A |
| U4 | `TLV76733QWDRBRQ1` | C5220143 | SON-8 (3×3) | 5 V → 3.3 V LDO | 1 A, 16 V |
| U3 | `ESP32-C3FN4` | C2848860 | QFN-32-EP (5×5) | MCU, RISC-V, 4 MB flash | Fixed; see pin map |
| U2, U6, U7, U8 | `MAX31865ATP+T` | C118474 | QFN-20-EP (5×5) | PT1000 RTD front end ×4 | 3-wire wiring |
| U5 | `W25Q128JVSIQ` | C97521 | SOIC-8-208mil | 16 MB SPI NOR log storage | Supply/CS review |
| U10 | `BME280` | C92489 | LGA-8 (2.5×2.5) | Temperature / RH / pressure | I²C mode |
| U11 | `RV-3032-C7-32.768kHz-2.5PPM-TA-QC` | C5127802 | SMD3215-8P | Battery-backed RTC | Backup source TBD |
| X1 | `X322540MMB4SI` | C5210647 | SMD3225-4P | 40 MHz crystal | 10 pF load, ±10 ppm |
| USB1 | `HH 16P TYPE-C (Y495)` | C52209111 | SMD | USB-C receptacle | 16-pin, right-angle |
| RF1 | `BWIPX-1-001E` | C496552 | SMD | U.FL / I-PEX antenna connector | 2.4 GHz |
| D1 | `USBLC6-2SC6` | C323793 | SOT-23-6 | USB D+/D− ESD protection | |
| D2 | `SMF5.0A` | C132591 | SOD-123 | VBUS transient clamp | 5 V stand-off |
| SW2, SW3 | `TS-1088-AR02016` | C720477 | SMD 4×3 mm | Tact switches | Reset / BOOT |
| CN5–CN8 | `XY2500R-G-3.5-3P` | C880573 | 3.5 mm, 3-pin | PT1000 probe connectors | 3-wire |

> `U9` is not used in this snapshot. The designator sequence is U1–U8, U10, U11.

---

## 2. Connectors and interfaces

| Ref | Part | Interface | Pinout / use |
|---|---|---|---|
| USB1 | USB-C 16-pin | Native USB 2.0 device | VBUS, GND, D+, D−, CC1, CC2, SBU (NC) |
| RF1 | U.FL / I-PEX | 2.4 GHz antenna | SIG, GND |
| CN5 | 3-pin terminal | PT1000 channel 1 | `A1_1`, `A2_1`, `B_1` |
| CN6 | 3-pin terminal | PT1000 channel 2 | `A1_2`, `A2_2`, `B_2` |
| CN7 | 3-pin terminal | PT1000 channel 3 | `A1_3`, `A2_3`, `B_3` |
| CN8 | 3-pin terminal | PT1000 channel 4 | `A1_4`, `A2_4`, `B_4` |
| — | 4-pin header (not in BOM) | UART0 service | GND / ESP_TX / ESP_RX / 3V3 ref |

### 3-wire RTD mapping

Each channel uses the MAX31865 3-wire configuration:

| Connector pin | Net | MAX31865 pin |
|---:|---|---|
| 1 | `A1_x` | `FORCE+` + `FORCE2` |
| 2 | `A2_x` | `RTDIN+` |
| 3 | `B_x` | `RTDIN−` + `FORCE−` |

Confirm the connector pin numbering against the selected connector datasheet and the probe
assembly before building cables.

---

## 3. Passive groups

### Capacitors — 36 total

| Value / rating | Package | LCSC | Qty | Refs | Use |
|---|---|---|---:|---|---|
| 100 nF 50 V | 0402 | C5137492 | 14 | C2, C4, C7, C10, C13, C19, C25, C26, C28, C29, C31, C32, C34, C35 | Local decoupling |
| 10 nF 10 V | 0201 | C76941 | 5 | C18, C27, C30, C33, C36 | RTD differential / bias |
| 1 µF 6.3 V | 0306 | C2232558 | 7 | C14, C16, C17, C20, C21, C22, C23 | Rail / EN / VBUS |
| 4.7 µF 50 V | 0805 | C7467127 | 1 | C1 | 24 V input |
| 4.7 µF 50 V | 1206 | C29823 | 1 | C24 | 3.3 V output |
| 22 µF 50 V | 2220 | C784103 | 2 | C5, C6 | 5 V bulk |
| 1 µF 25 V | 0603 | C307479 | 1 | C3 | LDO input |
| 10 µF 16 V | 0805 | C54829598 | 1 | C15 | 3.3 V bulk |
| 15 pF 50 V | 0402 | C696887 | 2 | C8, C9 | Crystal load |
| 1.5 pF 50 V | 0201 | C161414 | 2 | C11, C12 | RF matching |

### Resistors — 22 total

| Value | Package | LCSC | Qty | Refs | Use |
|---|---|---|---:|---|---|
| 10 kΩ ±1 % | 01005 | C270305 | 12 | R7–R14, R16, R18, R20, R22 | Pull-ups / straps |
| 4.02 kΩ ±0.1 % | 0603 | C491130 | 4 | R15, R17, R19, R21 | MAX31865 reference |
| 100 kΩ ±5 % | 0402 | C2906883 | 2 | R1, R4 | Enable / PG pull-up |
| 25.5 kΩ ±1 % | 0402 | C2998160 | 1 | R2 | Buck RT |
| 24.9 kΩ ±1 % | 0402 | C138027 | 1 | R3 | Buck feedback |
| 5.1 kΩ ±0.5 % | 0201 | C319556 | 2 | R5, R6 | USB-C CC pull-downs |

### Inductors / ferrites — 5 total

| Value | Package | LCSC | Qty | Refs | Use |
|---|---|---|---:|---|---|
| 1.8 nH | 0603 | C1026 | 1 | L1 | Buck switch node |
| 24 nH | 0201 | C335649 | 1 | L2 | Crystal |
| 2.4 nH | 0201 | C98042 | 1 | L3 | 2.4 GHz matching |
| 2 nH | 0201 | C86125 | 1 | L4 | VDD3P3 filter |
| 120 Ω @ 100 MHz | 0603 | C14709 | 1 | L5 | VBUS ferrite |

---

## 4. BOM gaps / not yet selected

| Function | Status | Notes |
|---|---|---|
| LTE modem | Not selected | SIMCom A7672E family direction; exact suffix, supply, SIM, RF |
| RS-485 transceiver | Not selected | 3.3 V, DE/RE, ESD, termination, isolation decision |
| GPIO expander | Conditional | MCP23017 or 74HC138 decoder |
| RTC backup | Not selected | Coin cell, rechargeable cell or supercapacitor |
| 24 V input protection | Not selected | Fuse/PTC, TVS, reverse-polarity, common-mode choke |
| UART service header | Not in BOM | 4-pin 3.3 V header; pitch and temperature rating TBD |
| Test points | Not selected | 3V3, GND, SDA, SCL, SPI, UART, RF |
| Enclosure / probes | Not selected | Mechanical, cable, IP rating |

---

## 5. Procurement rules

1. Check the manufacturer datasheet, exact package and EasyEDA footprint before ordering.
2. Check the LCSC part number and current stock; “similar” part numbers are not interchangeable.
3. Confirm the JLCPCB assembly class (Basic vs Extended) and the assembly fee impact.
4. Confirm the operating-temperature range for every part used in the cold chamber.
5. Confirm the lifecycle status; avoid NRND parts for a production design.
6. For polarized parts (USB-C, electrolytics, diodes, LEDs), check the JLCPCB rotation/orientation
   in the CPL file.
