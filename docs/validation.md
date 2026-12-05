# Validation and test plan — CCH-01

**Status:** rev B (6 December 2026). The P0 defects listed in
[design-review-2026-12-05.md](design-review-2026-12-05.md) are closed in the generated rev-B
netlist; tests that depended on those fixes are now unblocked.

This document defines how the CCH-01 board is brought up, calibrated and validated. It is written
against the generated rev-B design (`hardware/cch01.kicad_sch` / `hardware/cch01.net`) and the
EasyEDA change spec [easyeda-change-spec.md](easyeda-change-spec.md).

The plan is intentionally written before layout. Test points, connectors and firmware hooks must be
designed in, not added afterwards.

---

## 1. Scope and test phases

| Phase | Purpose | Build |
|---|---|---|
| **EVT** — engineering validation | Prove the schematic and bring-up sequence; find design errors | First assembled prototype |
| **DVT** — design validation | Prove accuracy, environmental range, EMC and reliability | Revised prototype, close to production |
| **PVT / production** | Repeatable factory test and calibration | Production build |

This document covers EVT and DVT. Production test limits are derived from DVT results and are not
fixed yet.

### Exit criteria

- Every P0 test passes, or has a written waiver in [decisions.md](decisions.md).
- RTD accuracy meets the product requirement across the target range.
- The board survives the cold-soak and power-cycling tests without losing committed records.
- No unresolved safety issue on the 24 V input, USB or RTC backup.

---

## 2. Prerequisites

Before any powered test:

1. The original P0 defects DR-01 through DR-04 are closed in the rev-B netlist (SPI, unique CS,
   I²C, flash supply). Without them the digital and storage tests were not meaningful.
2. The P1 items DR-05 through DR-09 have been implemented or explicitly waived.
3. The GPIO and UART maps are frozen in [pinmap.md](pinmap.md).
4. The assembly has passed visual inspection and a bare-board resistance check.
5. The firmware build used for the test is tagged and its commit hash is recorded.

---

## 3. Equipment

| Equipment | Use |
|---|---|
| Bench supply, 0–60 V / 3 A, current-limited | 24 V input, brownout, reverse-polarity |
| Bench supply, USB 5 V source | Service-mode power and USB OR-ing tests |
| Bench DMM, 6½ digit | Rail voltages, reference resistors, RTD resistance |
| Oscilloscope, ≥100 MHz, differential probe | Ripple, load steps, SPI/I²C, reset timing |
| Electronic load | 5 V and 3.3 V load steps, thermal margin |
| Dry-block calibrator or stirred bath | RTD accuracy at −40, −10, 0, +25, +60, +85 °C |
| Reference thermometer, calibrated | True temperature for RTD comparison |
| Precision decade resistor / RTD simulator | End-to-end channel check without a probe |
| Temperature/humidity chamber | Cold soak, thermal cycling, humidity |
| Thermal camera | Hot spots, LDO/buck margin, BME280 self-heating |
| USB protocol analyser (optional) | USB enumeration and traffic |
| RF power meter / VNA | Antenna match and coexistence (LTE/Wi-Fi) |
| EMC pre-scan setup | Radiated/conducted emissions (DVT) |
| ESD gun, surge generator | Input and connector protection (DVT) |

Calibrate the reference thermometer and DMM before the accuracy runs and record the calibration
dates.

---

## 4. EVT — bring-up

### 4.1 Unpowered checks

| ID | Test | Method | Pass criterion |
|---|---|---|---|
| E-01 | Visual inspection | Microscope; check orientation, solder bridges, tombstoning, QFN exposed pads | No bridges, all polarized parts correct |
| E-02 | Rail resistance | DMM from each rail to GND | No short; reading consistent with the rail capacitors |
| E-03 | Reference resistors | Measure R15, R17, R19, R21 | 4.02 kΩ ±0.1 % at 25 °C |
| E-04 | Continuity | Check 24 V, 5 V, 3.3 V, GND, USB, RTD connector pins | Point-to-point continuity matches the netlist |
| E-05 | Isolation | Check VBUS-to-5 V, RTD inputs-to-GND, antenna feed | No unintended low-impedance path |

### 4.2 Power and boot

| ID | Test | Method | Pass criterion |
|---|---|---|---|
| E-10 | 24 V input | Current-limited 24 V; raise slowly | Input current below the expected quiescent value; no heating |
| E-11 | 5 V rail | Measure at `VOUT_5V`; scope ripple | 5.0 V ±5 %; ripple within the buck target |
| E-12 | 3.3 V rail | Measure at the LDO output; scope ripple | 3.3 V ±3 %; ripple < 30 mV<sub>pp</sub> |
| E-13 | Load step | Step the 3.3 V load from idle to worst case | No reset, no oscillation; deviation recovers within the target |
| E-14 | Thermal | Run at 24 V, full load, 30 min; thermal camera | U1 and U4 below their rated junction temperature with margin |
| E-15 | Brownout | Slow ramp down/up; fast interruption | Defined reset; no latch-up; firmware restarts |
| E-16 | Reverse polarity | Apply reversed 24 V through a current-limited source (DVT) | No damage, or protection device survives as designed |
| E-17 | Boot | Apply power; check `CHIP_EN`, strapping pins, boot log | Boots reliably; GPIO2/8/9 states are safe at reset |
| E-18 | Reset / BOOT buttons | Press SW2/SW3 | Reset works; BOOT enters download mode |
| E-19 | USB enumeration | Connect USB-C to a host | Device enumerates; service power and data both function |
| E-20 | UART service | Connect the USB Serial/JTAG port | Boot log and console work |

> E-16 is destructive and only runs on a dedicated DVT board.

### 4.3 Digital buses

| ID | Test | Method | Pass criterion |
|---|---|---|---|
| E-30 | SPI to MCU | Scope SCK/MOSI/MISO/CS at U3 and at each MAX31865 | Clean edges, correct idle level, no contention |
| E-31 | Unique CS | Assert each CS in turn | Only the intended device responds |
| E-32 | Flash ID | Read JEDEC ID from U5 | `EF 40 18` (W25Q128) |
| E-33 | Flash read/write | Write a pattern, read back, verify across the array | No bit errors |
| E-34 | I²C scan | Scan the bus with pull-ups fitted | BME280 at `0x76`; RV-3032-C7 at `0x51`; MCP23017 at `0x20`; no unexpected devices |
| E-35 | I²C signal integrity | Scope SDA/SCL at 100 kHz and 400 kHz | Rise time and levels within spec; no ringing |
| E-36 | RTC communication | Read/write time registers | Time increments; no bus errors |
| E-37 | MCP23017 config | Write control registers; read back | Expander configuration holds before CS asserts |

E-30 to E-33 are closed by the rev-B netlist fixes (DR-01..DR-05). E-34 to E-36 are closed by DR-03;
E-37 adds the new expander path.

### 4.4 RTD channels

| ID | Test | Method | Pass criterion |
|---|---|---|---|
| E-40 | Channel presence | Read each MAX31865 configuration and fault register | All four respond; correct 3-wire bit |
| E-41 | Simulated RTD | Substitute a precision resistor for each probe | Reported temperature matches the resistor value within the target |
| E-42 | Open circuit | Disconnect one lead | Fault reported on the correct channel |
| E-43 | Short circuit | Short the RTD inputs | Fault reported; no damage |
| E-44 | Cross-channel | Inject a signal on one channel only | No crosstalk into the other three |
| E-45 | Noise | Scope the RTD inputs with a probe connected | Noise within the accuracy budget; no switching artefacts |

### 4.5 Environmental sensor and RTC

| ID | Test | Method | Pass criterion |
|---|---|---|---|
| E-50 | BME280 identity | Read chip ID | `0x60` |
| E-51 | BME280 plausibility | Compare with a reference hygrometer/thermometer | Temperature and humidity within the datasheet accuracy after warm-up |
| E-52 | BME280 self-heating | Compare board reading with ambient after 30 min | Offset characterised and documented |
| E-53 | RTC drift | Compare with a reference clock over 24 h and 7 d | Drift within the selected crystal/RTC spec |
| E-54 | RTC backup | Remove main power; restore after 1 h / 24 h | Time retained; no corruption |
| E-55 | RTC backup current | Measure `VBACKUP` current | Within the ML621 / trickle-charger budget |

E-54/E-55 are implemented with the ML621 backup and the internal trickle charger (ADR-020); the
supercapacitor alternative is DNP.

### 4.6 LTE and level shift

| ID | Test | Method | Pass criterion |
|---|---|---|---|
| E-60 | LTE power-up sequence | Apply `VBAT`, pulse PWRKEY 50 ms, pulse RESET 2.5 s | STATUS reads high after ~7 s |
| E-61 | Level shift loopback | Drive the modem UART path through the TXS0108E | Full-duplex data frames reach the ESP32 |
| E-62 | USB service power | Run from USB VBUS only | 5 V mux selects USB; no back-feed |
| E-63 | Modem transmit current | Bench load at 24 V with LTE transmit burst | Within supply / bulk-cap design; no 3.3 V collapse |

---

## 5. DVT — accuracy and calibration

### 5.1 RTD accuracy

Test each channel at the product's target points. The rev-B target range is **−40…+85 °C**:
points **−40, −10, 0, +25, +60, +85 °C**.

Procedure per channel and point:

1. Stabilise the dry block/bath at the set point; verify with the reference thermometer.
2. Insert the probe to the specified depth; wait for the specified soak time.
3. Record at least 30 samples; compute mean and standard deviation.
4. Compare the mean with the reference; record the error.
5. Repeat with the probe cable at the specified length.

| ID | Test | Method | Pass criterion |
|---|---|---|---|
| D-10 | Accuracy at each point | Within ±0.3 °C system target (ADR-022) | Within the system target |
| D-11 | Repeatability | Standard deviation within the budget; no drift over the run |
| D-12 | Channel-to-channel spread | All four channels agree within the stated tolerance at the same temperature |
| D-13 | Lead resistance | Compare short and long cable; 3-wire compensation works as expected |
| D-14 | Reference tolerance | Verify the 4.02 kΩ resistor value is used in the conversion |

### 5.2 Calibration

- Two-point or multi-point calibration per channel; store offset/gain keyed by channel and probe
  serial number.
- Calibrate with the probe and cable that will ship with the unit where possible.
- Do not calibrate out a fault.

### 5.3 Log integrity

| ID | Test | Method | Pass criterion |
|---|---|---|---|
| D-20 | Record round-trip | Write known records, read back | Byte-identical payload; CRC valid |
| D-21 | Power-loss during write | Cut power at random points during a write; repeat ≥100 times | No corrupt committed record; log recovers on boot |
| D-22 | Full-flash behaviour | Fill the log to the retention target | Oldest records rotate/erase as designed; no stall |
| D-23 | Wear estimate | Calculate bytes/day × retention vs endurance | Retention target met with margin; documented |
| D-24 | Timestamp integrity | Combine RTC backup and log recovery | No duplicate or out-of-order committed records after power loss |

D-21 to D-24 depend on ADR-014 (record format) and ADR-020 (RTC backup).

---

## 6. DVT — environmental

| ID | Test | Method | Pass criterion |
|---|---|---|---|
| D-30 | Cold start | Soak unpowered at the minimum temperature; power on | Boots; rails in spec; no latch-up |
| D-31 | Operating cold | Soak powered at the minimum temperature; run acquisition | RTD and BME280 readings valid; no resets |
| D-32 | Hot operating | Soak at the maximum temperature; full load | Thermal margin; no throttling or reset |
| D-33 | Thermal cycling | Cycle between min and max; dwell; repeat | No solder/crack failures; readings stable |
| D-34 | Humidity / condensation | High humidity with cycling; inspect | No leakage-induced errors; conformal coating decision recorded |
| D-35 | Frost | Operate below freezing in humid air | No blockage of the pressure sensor or connector; recovery after defrost |
| D-36 | Vibration / drop | Per the enclosure and shipping spec | No intermittent connections |

### 7. DVT — EMC, ESD and power quality

| ID | Test | Method | Pass criterion |
|---|---|---|---|
| D-40 | Radiated emissions pre-scan | 30 MHz–1 GHz, with and without the modem transmitting | Margin to the target limit |
| D-41 | Conducted emissions | 150 kHz–30 MHz on the 24 V input | Margin to the target limit |
| D-42 | ESD — enclosure | Contact/air discharge at the enclosure and connectors | No reset, no lost records, no damage |
| D-43 | ESD — RTD connectors | Discharge on the probe terminals | No damage; fault recovers |
| D-44 | Surge — 24 V input | Combination wave per the product spec | Protection survives; no safety hazard |
| D-45 | Surge — RS-485 | Once the transceiver is fitted | Protection survives; bus recovers |
| D-46 | Fast transient / burst | 24 V input and signal lines | No reset or corruption |

### 8. DVT — communications

#### 8.1 LTE

| ID | Test | Pass criterion |
|---|---|---|
| D-50 | Network registration | Registers on the target bands with the target SIM |
| D-51 | Transmit current | Peak current within the supply/bulk-cap design; no 3.3 V collapse |
| D-52 | Antenna match | VSWR within the modem/antenna spec across the bands |
| D-53 | Coexistence | LTE and Wi-Fi/BLE do not corrupt each other or the RTD readings |
| D-54 | Upload reliability | Records upload after retries; no duplicates or gaps |

#### 8.2 RS-485

| ID | Test | Method | Pass criterion |
|---|---|---|---|
| D-60 | Point-to-point | Correct data at the target baud and cable length |
| D-61 | Multi-drop | Several nodes on the bus; termination/bias correct |
| D-62 | Common-mode | Offset within the transceiver range; no errors |
| D-63 | Fault | Short A/B, disconnect, wrong polarity | No damage; recovery |

---

## 9. Safety

- Treat the 24 V input and the LTE supply as energy sources. Use a current-limited supply for first
  power-on.
- Do not run the reverse-polarity or surge tests on the only prototype.
- A lithium backup cell (if selected) needs a holder, polarity check and shipping review.
- RF exposure: do not touch the antenna during transmit tests.
- The cold chamber and dry block are hazards; follow the lab procedure.

---

## 10. Test record template

Copy this block per test run.

```
Test ID:
Date:
Board serial / revision:
Firmware commit:
Equipment (model / cal date):
Conditions (temperature, humidity, supply):
Procedure deviation:
Raw data / file:
Result: PASS / FAIL / BLOCKED
Notes:
Reviewer:
```

Store raw captures, scope screenshots and calibration files with the build record. A pass without
the raw data is not evidence.

---

## 11. Open test-plan items

| Item | Status | Depends on |
|---|---|---|
| Final temperature range and accuracy target | **Resolved** | Product requirements → ADR-022 |
| Production test fixture and limits | Open | DVT results |
| Flash retention target and wear budget | Open | ADR-014 |
| RTC hold-up requirement | **Resolved** | ML621 / ADR-020 |
| EMC standard and limits | Open | Market/enclosure |
| RS-485 isolation and protection levels | **Resolved** | ADR-017 |
| LTE band set and carrier approval | **Resolved** | ADR-016 |
| Calibration interval and field-check method | Open | Product/service model |
