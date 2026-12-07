# Project state — CCH-01 rev B

**Snapshot:** 7 December 2026
**Reference design:** `hardware/cch01.kicad_sch` + `hardware/cch01.net`, generated from
`hardware/cch01_design.py`.
**EasyEDA:** the live project has not yet been updated to rev B. Import
`hardware/cch01-kicad-import.zip` as a new project; see [easyeda-import.md](easyeda-import.md).
**Phase:** Schematic complete (rev B) / EasyEDA import + PCB layout next
**Next gate:** EasyEDA netlist parity, then placement.

---

## 1. One-paragraph summary

Rev B is a complete schematic: 24 V input protection and a 5 V buck, a TPS2121 power mux with
USB service mode, a 3.3 V LDO, a 4.0 V LTE buck, the ESP32-C3FN4 with crystal / USB / 2.4 GHz RF,
four MAX31865 PT1000 channels, a BME280, an RV-3032-C7 RTC with ML621 backup, a W25Q128 log
flash, an MCP23017 GPIO expander, an A7672E LTE Cat-1 modem with SIM and level shifting, and an
isolated ADM2587E RS-485 transceiver. The KiCad netlist has **184 components, 105 named nets and
97 intentional no-connects**; `kicad-cli sch erc` reports **0 violations**. The original P0
findings (SPI/I²C not connected, shared chip-selects, flash supply) are closed in the netlist.
Rev B still has to be loaded into EasyEDA Pro — `hardware/cch01-kicad-import.zip` is the prepared,
verified import package — and two custom footprints (A7672E, RV-3032-C7) must be created before
layout.

---

## 2. Blocks in rev B

| Block | Key parts | State |
|---|---|---|
| 24 V input + protection | J1, F1, D3, Q1, D4 | Drawn |
| 5 V buck | U1 LMR38020, L1 22 µH | Drawn |
| Power mux | U13 TPS2121 | Drawn |
| 3.3 V LDO | U4 TLV767 | Drawn |
| 4.0 V LTE buck | U14 TPS62130A, L6 2.2 µH | Drawn |
| MCU / clock / reset / RF | U3 ESP32-C3FN4, X1, L3, RF1 | Drawn |
| USB-C service | USB1, D1, D2 | Drawn |
| Log flash | U5 W25Q128 | Drawn |
| RTD ×4 | U2/U6/U7/U8 MAX31865, CN5–CN8 | Drawn |
| Environment | U10 BME280 | Drawn |
| RTC + backup | U11 RV-3032-C7, BT1 ML621 | Drawn |
| GPIO expander | U16 MCP23017 | Drawn |
| LTE | U12 A7672E, L8, D8, Q2/Q3 | Drawn |
| Level shift | U15 TXS0108E | Drawn |
| SIM + ESD | J3 SF72S006, D5/D6 | Drawn |
| LTE antenna | RF2 | Drawn |
| Isolated RS-485 | U17 ADM2587E, D7, J2, J4 | Drawn |
| Test points | TP1–TP8 | Drawn |

---

## 3. Confirmed decisions

| # | Decision | Evidence |
|---|---|---|
| 1 | ESP32-C3FN4 is the fixed MCU | U3 |
| 2 | Four PT1000 channels via four MAX31865 | U2, U6, U7, U8 |
| 3 | 3-wire RTD wiring, 4.02 kΩ 0.1 % RREF | U2/U6/U7/U8, R47/R49/R51/R53 |
| 4 | BME280 local environment, I²C 0x76 | U10 |
| 5 | RV-3032-C7 RTC, ML621 backup | U11, BT1 |
| 6 | W25Q128 16 MB SPI NOR log | U5 |
| 7 | Native USB on GPIO18/19, USB Serial/JTAG service | U3, USB1 |
| 8 | UART0 → RS-485, UART1 → LTE | U3, U17, U15 |
| 9 | 24 V → 5 V buck → TPS2121 mux → VSYS | U1, U13 |
| 10 | 3.3 V LDO + 4.0 V LTE buck | U4, U14 |
| 11 | MCP23017 for CS + modem control | U16 |
| 12 | A7672E LTE Cat-1 + SIM + level shift | U12, J3, U15 |
| 13 | Isolated RS-485 (ADM2587E) at 3.3 V | U17 |
| 14 | −40…+85 °C, ±0.3 °C target with calibration | ADR-022 |
| 15 | External 2.4 GHz + LTE antennas via U.FL | RF1, RF2 |

---

## 4. Resolved design-review findings

| ID | Finding | Resolution |
|---|---|---|
| DR-01 | SPI not connected | GPIO4/5/6 |
| DR-02 | Shared MAX31865 CS | MCP23017 GPA0–GPA3 |
| DR-03 | I²C not connected / no pull-ups | GPIO0/1, R41/R42 |
| DR-04 | Flash VCC through C7 | U5.VCC on +3V3, C77 to GND |
| DR-05 | Flash CS from missing MCP23017 | FLASH_CS on U16 GPA4 |
| DR-06 | RTC no backup | ML621 BT1 (temperature-limited) |
| DR-07 | USB VBUS isolated | TPS2121 mux, USB service mode |
| DR-08 | No 24 V protection | F1/D3/Q1/D4 |
| DR-09 | Minimal RTD protection | Review item; differential cap fitted |
| DR-10 | EP not grounded | U3.33 on GND |
| DR-11 | VDD3P3 filter unconnected | L7/C66–C70 on +3V3/VDDA_3V3 |

---

## 5. Readiness checklist

- [x] MCU, power tree, USB, RF drawn
- [x] Four MAX31865 channels, BME280, RTC, flash drawn
- [x] SPI/I²C assigned, unique CS, flash supply/CS fixed
- [x] RTC backup defined
- [x] 24 V input protection defined
- [x] LTE and RS-485 added
- [x] UART and GPIO budget resolved
- [x] KiCad ERC clean
- [ ] EasyEDA updated to rev B and netlist parity confirmed
- [ ] Custom footprints (A7672E, RV-3032-C7) available
- [ ] PCB layout started
- [ ] Firmware architecture and bring-up plan written

---

## 6. Next gate

Do not start PCB placement until:

1. The EasyEDA netlist matches `hardware/cch01.net`.
2. The two custom footprints exist.
3. LCSC codes for the new parts are confirmed.
4. The remaining P1 items in [todo.md](todo.md) that affect layout are closed or waived.
