# Design evidence — datasheet citations

**Purpose:** record where each non-obvious connection comes from, so the schematic is
traceable to a manufacturer document instead of a guess. Every pin→net assignment in
`hardware/cch01_design.py` carries a `source` string; this file expands those strings.

**Rule:** if a connection is not in this table and not a datasheet reference circuit, it does
not belong in the schematic. Add the citation first, then wire it.

---

## 1. Evidence by block

| Block | Part(s) | Document / section | Facts used |
|---|---|---|---|
| PWR_IN | J1, F1, D3, Q1, D4 | CCH-01 requirement; DMP6023LE DS; BZT52C15 DS; SMBJ33A DS | 24 V primary; series fuse; 33 V standoff TVS below LMR38020 80 V abs max; P-FET reverse polarity (S to input, D to load, G pulled low, 15 V G-S clamp) |
| BUCK5 | U1, L1 | LMR38020 datasheet, Table 6-1 pin functions and Table 9-1 design values | VIN 3, EN 2, RT 4, FB 5, PG 6, BOOT 7, SW 8; 22 µH and 400 kHz for 5 V |
| MUX | U13 | TPS2121 datasheet, Pin Functions / Table 9-3 | PR1→IN1 selects IN1 priority; CP2→GND disables the comparator; OV1/OV2→GND disables OVP; ILIM = 65.2/R^0.861 (36 kΩ ≈ 3 A); ST open-drain to OUT |
| LDO | U4 | TLV767-Q1 datasheet, Table 5-1 (DRB fixed) | 1 OUT, 2 NC, 3 SNS (tied to OUT), 4 GND, 5 EN, 6 GND, 7 NC, 8 IN, EP GND |
| BUCK4 | U14, L6 | TPS62130A datasheet, Pin Functions; recommended 2.2 µH | SW 1–3, PG 4, FB 5, AGND 6, FSW 7, DEF 8, SS/TR 9, AVIN 10, PVIN 11–12, EN 13, VOS 14, PGND 15–16; FSW=DEF=GND (2.5 MHz); VREF 0.8 V; 330 k/82.5 k = 4.0 V |
| ESP | U3, X1, L3, RF1, L7 | ESP32-C3 datasheet, Table 2-1; hardware design guidelines | QFN-32 pinout; GPIO18/19 native USB; GPIO20/21 UART0; internal-flash pins 19–24 unavailable; 40 MHz crystal with 15 pF loads, no series inductor; VDD_SPI pin 18 decouple only; VDDA filtered |
| FLASH | U5 | W25Q128 datasheet pin description | 1 /CS, 2 DO/IO1, 3 /WP/IO2, 4 GND, 5 DI/IO0, 6 CLK, 7 /HOLD/IO3, 8 VCC; /WP and /HOLD pulled high |
| RTD1–4 | U2, U6, U7, U8, CN5–CN8 | MAX31865 datasheet, Pin Description and 3-wire reference circuit | 1 BIAS, 2 REFIN+, 3 REFIN−, 4 ISENSOR, 5 FORCE+, 6 FORCE2, 7 RTDIN+, 8 RTDIN−, 9 FORCE−; 3-wire ties FORCE+/FORCE2 and RTDIN−/FORCE−; 4.02 kΩ RREF for PT1000; 10 nF differential |
| BME | U10 | BME280 datasheet | I²C mode: CSB high, SDO low → 0x76; 1 GND, 2 CSB, 3 SDI, 4 SCK, 5 SDO, 6 VDDIO, 7 GND, 8 VDD |
| RTC | U11, BT1 | RV-3032-C7 datasheet; ML621 datasheet | 1 VBACKUP, 2 SDA, 3 INT, 4 EVI, 5 VSS, 6 VDD, 7 CLKOUT, 8 SCL; internal trickle charger TCM=3.0 V / TCR=2 kΩ; ML621 3.0 V 5.8 mAh, charge 2.8–3.25 V |
| MCP | U16 | MCP23017 datasheet, 28-pin | 1–8 GPB0–GPB7, 9 VDD, 10 VSS, 12 SCL, 13 SDA, 15–17 A0–A2 (GND → 0x20), 18 /RESET, 19 INTB, 20 INTA, 21–28 GPA0–GPA7, 29 EP; INTA→MCP_INT, INTB NC |
| USB | USB1, D1, D2 | USB-C 2.0 receptacle; USBLC6-2 datasheet | CC1/CC2 5.1 kΩ sink pull-downs; D+/D− flow-through ESD; VBUS TVS |
| LTE_PWR | L8, C97, D8 | A7672X Hardware Design, §3.1.1 | VBAT 3.4–4.2 V (3.8 V typ), 2 A peak; ≥300 µF bulk; 33 pF/10 pF/0.1 µF/1 µF ceramics; TVS clamp < 10 V; optional BLM21PG300SN1D ferrite |
| LTE | U12, Q2, Q3, R58/R59 | A7672X Hardware Design, Table 3 and power-on/off timing | 124-pin LCC; VBAT pins 55–57; VDD_1V8 pin 15 (50 mA); PWRKEY low 50 ms, RESET low 2.5 s (internal pull-ups to VBAT → open-drain NMOS); STATUS high after ~7 s; USIM pins 30–34; VBAT_ADC pin 51 |
| LEVEL | U15 | TXS0108E datasheet | VCCA=1.8 V (A7672E VDD_1V8), VCCB=3.3 V; OE high enables; A/B pin pairing |
| SIM | J3, D5, D6 | JAE SF72S006 datasheet; USBLC6-2 datasheet | C1 VDD, C2 RST, C3 CLK, C5 GND, C6 VPP, C7 I/O, CSW/DSW card detect; USBLC6-2 replaces the obsolete ESDA6V1W5 |
| ANT | RF2, R63, C107, C108 | A7672X Hardware Design RF section | U.FL connector; 0 Ω series; DNP shunt matching placeholders |
| RS485 | U17, D7, J2, J4, R64–R66 | ADM2587E datasheet, Table 9; SM712 datasheet | 1/3/9/10 GND1, 2/8 VDD (3.3 V), 4 RXD, 5 /RE, 6 DE, 7 TXD, 11/14/16/20 GND2, 12 VISOOUT → 19 VISOIN, 13 Y, 15 Z, 17 B, 18 A; isolated 3.3 V; 120 Ω termination via jumper; 680 Ω bias; SM712 bus TVS |

---

## 2. Constraints that drove a non-obvious choice

| Constraint | Why it matters |
|---|---|
| ADM2587E `VDD` must be 3.3 V, not 5 V | Logic `VIH = 0.7 × VDD`; at 5 V that is 3.5 V, which a 3.3 V ESP32 cannot drive |
| A7672E PWRKEY/RESET are open-drain NMOS | The module has internal pull-ups to VBAT; an external pull-up would fight them, and the NMOS isolates the 4 V domain from the 3.3 V GPIO |
| TXS0108E `VCCA` from A7672E `VDD_1V8` | The module UART/status are 1.8 V; the ESP32 is 3.3 V; the level shifter needs the real 1.8 V rail |
| TPS2121 `ST` is pulled up to OUT | A direct connection would put 5 V on an MCP23017 input; a 100 k/100 k divider to `PWRMUX_ST` keeps it ≤ 3.3 V |
| `PGOOD_5V` uses a 100 k/150 k divider | A pull-up to 3.3 V would read "good" when the 5 V rail is absent (USB-only mode); the divider reads 0 V without 5 V |
| ML621 is −20 to +60 °C | It cannot meet −40 to +85 °C; RTC backup is only guaranteed inside the cell range. The DNP supercapacitor `C56` is the wide-temperature alternative |
| RS-485 `DE` has a 100 kΩ pull-down | The driver is disabled at boot, so the UART0 ROM log cannot reach the bus; set `EFUSE_UART_PRINT_CONTROL=3` in production |
| ESP32-C3 `VDD_SPI` (pin 18) is decouple-only | It is an internal-flash supply, not a 3.3 V input; tying it to 3.3 V is wrong |

---

## 3. Where the machine-readable evidence lives

- Per-pin map: `hardware/cch01-connections.md` (one row per symbol pin).
- Net map: `hardware/cch01.net` (KiCad netlist) and section 4 of
  `docs/easyeda-change-spec.md`.
- Component model: `hardware/cch01_design.py` (`source=` on each part).
- Datasheet text extracts: kept outside the repo in the build environment; cite the
  manufacturer document and section here, not the temporary path.
