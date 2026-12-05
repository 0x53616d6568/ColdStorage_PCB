# Project state — CCH-01

**Snapshot:** 5 December 2026
**Source:** `Cold Storage_backup/Cold Storage_2026-12-05-19-54.epro2` (EasyEDA Pro 3.2.209)
**Phase:** Schematic capture / architecture definition
**Next gate:** Schematic review sign-off before PCB placement

---

## 1. One-paragraph summary

The core board is drawn: 24 V → 5 V → 3.3 V power, ESP32-C3FN4 with crystal, reset/BOOT
buttons, native USB-C with ESD, 2.4 GHz antenna matching, four MAX31865 RTD front ends with
3-wire PT1000 connectors, a BME280, an RV-3032-C7 RTC, and a W25Q128 16 MB SPI flash. The
sensor and storage blocks are placed and labelled, but the **SPI and I²C buses are not yet tied
to the MCU**, and several support items (I²C pull-ups, RTC backup, flash supply/CS, input
protection) need review. LTE and RS-485 are architecture decisions only; they are not in the
schematic yet.

---

## 2. What is captured in the schematic

### 2.1 Power

| Ref | Part | Function | State |
|---|---|---|---|
| U1 | LMR38020FSQDDARQ1 | 24 V → 5 V synchronous buck | Drawn |
| U4 | TLV76733QWDRBRQ1 | 5 V → 3.3 V LDO | Drawn |
| L1 | 1.8 nH | Buck switch node inductor | Drawn |
| C1, C2, C5, C6 | 4.7 µF / 22 µF | Input bulk and decoupling | Drawn |
| R1–R4 | 100 k / 25.5 k / 24.9 k | Enable, RT, feedback | Drawn |
| D2 | SMF5.0A | VBUS transient clamp | Drawn |
| — | — | 24 V fuse / TVS / reverse-polarity protection | **Missing** |
| — | — | USB/24 V OR-ing or reverse-current blocking | **Open** |

### 2.2 MCU, clock, reset and RF

| Ref | Part | Function | State |
|---|---|---|---|
| U3 | ESP32-C3FN4 | MCU, QFN-32, 4 MB flash | Drawn |
| X1 | 40 MHz crystal | Main clock | Drawn |
| C8, C9 | 15 pF | Crystal load capacitors | Drawn |
| L2 | 24 nH | Crystal series element | Drawn |
| L3, C11, C12 | 2.4 nH / 1.5 pF | 2.4 GHz matching | Drawn |
| RF1 | U.FL / I-PEX | External antenna | Drawn |
| SW2 | Tact switch | Reset (CHIP_EN) | Drawn |
| SW3 | Tact switch | BOOT (GPIO9) | Drawn |
| R7–R10 | 10 kΩ | Strapping / EN pull-ups | Drawn |
| C23 | 1 µF | EN debounce | Drawn |

### 2.3 USB-C and service UART

| Ref | Part | Function | State |
|---|---|---|---|
| USB1 | 16-pin USB-C receptacle | Native USB device | Drawn |
| D1 | USBLC6-2SC6 | D+/D− ESD protection | Drawn |
| R5, R6 | 5.1 kΩ | CC1/CC2 sink pull-downs | Drawn |
| L5 | 120 Ω @ 100 MHz ferrite | VBUS filtering | Drawn |
| C20, C21 | 1 µF | VBUS filtering | Drawn |
| — | 4-pin header | UART0 service (GND / TX / RX / 3V3) | **Not in BOM** |

### 2.4 Temperature acquisition

| Ref | Part | Function | State |
|---|---|---|---|
| U2, U6, U7, U8 | MAX31865ATP+T | PT1000 RTD-to-digital, one per channel | Drawn |
| R15, R17, R19, R21 | 4.02 kΩ, 0.1 %, 0603 | RTD reference resistors | Drawn |
| R10–R14, R16, R18, R20, R22 | 10 kΩ | CS pull-ups / bias | Drawn |
| C27, C30, C33, C36 | 10 nF | Differential RTD input capacitors | Drawn |
| CN5–CN8 | 3-pin 3.5 mm terminal | 3-wire PT1000 connectors | Drawn |
| — | — | Series RTD resistors / ESD / common-mode filter | **Review** |

The wiring at each MAX31865 is **3-wire**:

- `FORCE+` and `FORCE2` are tied together at the connector side.
- `RTDIN−` and `FORCE−` are tied together at the connector side.
- `RTDIN+` is the sense line.

This matches the MAX31865 3-wire configuration, but the configuration register, fault detection
and cable-compensation procedure still need to be validated on the bench.

### 2.5 Storage, environment and time

| Ref | Part | Function | State |
|---|---|---|---|
| U5 | W25Q128JVSIQ | 16 MB SPI NOR log storage | Drawn; supply/CS review |
| C7 | 100 nF | Flash decoupling | Drawn; appears in series with VCC |
| R11, R12 | 10 kΩ | Flash IO2/IO3 pull-ups | Drawn |
| R13 | 10 kΩ | Flash CS# pull-up | Drawn |
| U10 | BME280 | Local temperature / RH / pressure | Drawn |
| U11 | RV-3032-C7 | Battery-backed RTC | Drawn |
| R22 | 10 kΩ | RTC EVI strap | Drawn |
| — | — | RTC backup cell / supercapacitor | **Missing** |
| — | — | I²C pull-ups | **Missing** |

---

## 3. What is not in the schematic yet

| Block | Status | Notes |
|---|---|---|
| LTE modem | Proposed | SIMCom A7672E family; UART, SIM, PWRKEY/RESET, RF, dedicated supply |
| RS-485 | Proposed | 3.3 V transceiver, DE/RE, termination, bias, ESD/surge, isolation decision |
| GPIO expander | Conditional | MCP23017 and/or 74HC138 decoder; not fitted |
| ADS1115 | Optional | Only if a real analogue channel is identified |
| 24 V input protection | Missing | Fuse, TVS, reverse-polarity, common-mode choke as required |
| Test points | Missing | 3V3, GND, SDA, SCL, SPI, UART, RF |
| Mounting holes / board outline | Missing | PCB layout not started |
| Enclosure / probe assemblies | Open | Mechanical and ingress protection not defined |

---

## 4. Confirmed decisions

| # | Decision | Evidence |
|---|---|---|
| 1 | ESP32-C3FN4 is the fixed MCU | U3 in schematic; do not change family |
| 2 | Four PT1000 channels via four MAX31865 | U2, U6, U7, U8 |
| 3 | 3-wire RTD wiring | FORCE+/FORCE2 and RTDIN−/FORCE− tied |
| 4 | 4.02 kΩ 0.1 % reference resistors | R15, R17, R19, R21 |
| 5 | BME280 for local environment | U10, I²C mode (CSB tied high) |
| 6 | RV-3032-C7 for RTC | U11 |
| 7 | W25Q128 16 MB SPI NOR for local log | U5 |
| 8 | Native USB on GPIO18/19 | U3 pins 25/26 |
| 9 | UART0 service on GPIO20/21 | U3 pins 27/28, labels U-RX/U-TX |
| 10 | 24 V → 5 V → 3.3 V power tree | U1, U4 |
| 11 | External 2.4 GHz antenna via U.FL | RF1, L3/C11/C12 |

---

## 5. Blocking findings (summary)

These are detailed in [design-review-2026-12-05.md](design-review-2026-12-05.md). Treat them as
“verify and resolve in EasyEDA”, not as final verdicts.

| ID | Priority | Finding |
|---|---|---|
| DR-01 | **P0** | External SPI bus is not connected to the MCU |
| DR-02 | **P0** | All four MAX31865 CS lines share the net name `CSx from U5` |
| DR-03 | **P0** | I²C bus is not connected to the MCU and has no pull-ups |
| DR-04 | **P0** | W25Q128 `VCC` appears to connect only through C7 to +3.3 V |
| DR-05 | P1 | W25Q128 `CS#` is labelled `MCP23017GPA4`; no MCP23017 is fitted |
| DR-06 | P1 | RTC `VBACKUP` has no backup source |
| DR-07 | P1 | USB VBUS is isolated from the 5 V rail (data-only USB?) |
| DR-08 | P1 | No 24 V input fuse / TVS / reverse-polarity protection |
| DR-09 | P1 | RTD inputs have only a differential capacitor; no series/ESD review |
| DR-10 | P2 | U3 exposed pad (pin 33) is not shown tied to GND in the extracted netlist |
| DR-11 | P2 | VDD3P3 filter input (L4.1 / C13 / C15) appears unconnected to +3.3 V |

---

## 6. Readiness checklist

- [x] MCU selected and placed
- [x] Power tree drawn
- [x] USB-C and ESD drawn
- [x] 2.4 GHz matching and antenna connector drawn
- [x] Four MAX31865 channels drawn
- [x] BME280 and RTC drawn
- [x] W25Q128 drawn
- [ ] SPI bus assigned to MCU GPIOs
- [ ] Unique CS per MAX31865
- [ ] I²C bus assigned and pulled up
- [ ] Flash supply and CS verified
- [ ] RTC backup supply defined
- [ ] 24 V input protection defined
- [ ] LTE modem and RS-485 added
- [ ] UART allocation resolved (service vs LTE vs RS-485)
- [ ] GPIO budget resolved (expander/decoder decision)
- [ ] Schematic ERC clean
- [ ] PCB layout started
- [ ] Firmware architecture and bring-up plan written

---

## 7. Next gate

Do not start PCB placement until:

1. DR-01, DR-02, DR-03 and DR-04 are resolved or explicitly waived.
2. The GPIO and UART maps are frozen in [pinmap.md](pinmap.md).
3. The power input protection and RTC backup decisions are recorded in
   [decisions.md](decisions.md).
4. The BOM is checked for LCSC stock and assembly class.

The detailed action list is in [todo.md](todo.md).
