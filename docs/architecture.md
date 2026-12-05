# CCH-01 architecture

**Purpose:** define how the cold-chain monitor acquires, validates, stores and communicates
measurements, and which constraints the PCB and firmware must respect.

**Status:** design baseline. Items marked **Open** are not decided; items marked **Proposed** are
part of the direction but not yet in the schematic.

---

## 1. Product goal

CCH-01 monitors static cold rooms and refrigerated transport chambers. It must:

- Measure multiple points with external PT1000 probes.
- Measure local ambient temperature, relative humidity and pressure.
- Timestamp and log measurements locally.
- Deliver telemetry and alarms over LTE.
- Expose data to a local controller over RS-485.
- Keep measurement quality and data integrity ahead of cost.

### Primary use cases

1. **Static cold room** — chamber air plus several product/location probes.
2. **Refrigerated transport** — chamber and selected positions while the vehicle is moving.
3. **Remote supervision** — LTE telemetry and alarm delivery.
4. **Local integration** — RS-485 to a PLC, controller or building system.
5. **Traceability** — retain timestamped records through network outages.

### Design priorities

1. Measurement reliability and data integrity.
2. Robust operation in cold and electrically noisy environments.
3. Enough temperature channels for meaningful spatial monitoring.
4. Cellular and wired communications.
5. Manufacturability and component availability.
6. Cost optimisation without compromising measurement quality.

---

## 2. System blocks

```
External PT1000 ×4 ──> MAX31865 ×4 ──┐
                                     │ SPI
BME280 (T/RH/P) ─────────────────────┤ I²C
RV-3032-C7 RTC + ML621 ──────────────┤
MCP23017 (CS / modem control) ───────┤
                                     ▼
                              ESP32-C3FN4
                                     │
      ┌──────────────┬───────────────┼───────────────┬──────────────┐
      ▼              ▼               ▼               ▼              ▼
W25Q128 16 MB   USB-C / USB     UART0 → ADM2587E  UART1 → TXS0108E  MCP23017
local log       Serial/JTAG     isolated RS-485   → A7672E LTE     control/status
```

The MCU is fixed: **ESP32-C3FN4**, QFN-32, 4 MB embedded flash. Peripheral allocation must fit
around the existing wired pins, not the other way round. The frozen map is in
[pinmap.md](pinmap.md).

---

## 3. Temperature acquisition — PT1000 + MAX31865

### 3.1 Why PT1000

- Platinum RTDs are stable and repeatable over the cold-chain range.
- PT1000 has a higher nominal resistance than PT100, so a given lead resistance has a smaller
  relative effect.
- Industrial probe assemblies are available with suitable cable, sheath, connector and IP rating.

### 3.2 Channel arrangement

| Channel | Sensor | Front end | Connector | Purpose |
|---|---|---|---|---|
| RTD1 | PT1000 | U2 MAX31865 | CN5 | Primary chamber |
| RTD2 | PT1000 | U6 MAX31865 | CN6 | Second location |
| RTD3 | PT1000 | U7 MAX31865 | CN7 | Third location |
| RTD4 | PT1000 | U8 MAX31865 | CN8 | Fourth location |

The four probes are spatial channels, not necessarily four different products. The mechanical
installation defines what each probe measures.

### 3.3 3-wire vs 4-wire

| Wiring | Advantage | Trade-off |
|---|---|---|
| 3-wire | Fewer conductors; common industrial compromise; MAX31865 compensates lead resistance | Compensation assumes the lead resistances are matched |
| 4-wire | Best rejection of lead resistance; preferred for long cables / high accuracy | More conductors, cost and connector contacts |

**Current design: 3-wire.** The schematic ties `FORCE+`/`FORCE2` and `RTDIN−`/`FORCE−` at each
front end. Keep the probe specification, connector pinout, MAX31865 configuration, PCB routing,
firmware configuration and calibration procedure consistent with this choice.

If a 4-wire probe is later required, change the connector, front-end wiring and configuration
together; do not mix 3-wire and 4-wire channels without a clear channel map.

### 3.4 MAX31865 configuration

| Item | Requirement |
|---|---|
| RTD type | PT1000 |
| Reference resistor | 4.02 kΩ, 0.1 %, low TCR (R15/R17/R19/R21) |
| Wiring | 3-wire |
| Bus | Shared SPI |
| Chip select | One unique CS per device (currently **not** implemented — see review) |
| DRDY | Optional; poll the status register if not used |
| Fault detection | Enable open-circuit / short-circuit / over/under-voltage detection |
| Decoupling | Local bypass close to each IC |
| Input filter | Differential and common-mode filtering per the MAX31865 reference design |

Do not copy a generic MAX31865 circuit without checking the PT1000 reference resistor and the
3-wire/4-wire register setting.

### 3.5 Shared SPI

```
ESP32-C3 SPI            MAX31865 ×4 + W25Q128
SPI_SCK   ────────────> SCLK
SPI_MOSI  ────────────> SDI / DI
SPI_MISO  <──────────── SDO / DO
RTD1_CS   ────────────> U2 #CS
RTD2_CS   ────────────> U6 #CS
RTD3_CS   ────────────> U7 #CS
RTD4_CS   ────────────> U8 #CS
FLASH_CS  ────────────> U5 #CS
3V3/GND   ────────────> each device
```

Rules:

- Only the selected device may drive MISO.
- Pull every CS high (or to its inactive state) during reset so no device is selected.
- Keep SPI traces short and away from the buck, modem supply and antenna feed.
- If GPIOs are short, decode the CS lines or use an I²C expander; do not tie CS lines together.

### 3.6 Probe connectors and protection

Each probe needs a labelled, keyed/locking connector with strain relief and a defined shield
strategy. The current 3-pin terminal blocks are a starting point; the final connector must match
the probe assembly and the installation.

Protection/filtering to evaluate:

- Series resistors and differential/common-mode capacitors per the MAX31865 datasheet.
- ESD protection at the connector, with low leakage and low capacitance.
- Cable shield termination at the enclosure entry.
- Surge/transient exposure for long cables.

Protection components must not degrade the 0.1 % reference accuracy.

---

## 4. Local environment — BME280

| Measurement | Use |
|---|---|
| Ambient temperature | Electronics enclosure / local air |
| Relative humidity | Condensation and moisture trend |
| Pressure | Context / optional |

- Interface: I²C.
- Address: SDO tied low → 0x76 (verify the exact part variant).
- Pull-ups: one pair on the bus, not one pair per board/module.
- Placement: away from the buck, LDO, ESP32, modem and antenna; provide a vent path if the board
  is inside a sealed enclosure.
- The BME280 measures the **electronics environment**, not necessarily the chamber air. The
  external PT1000 probes are the compliance sensors.

---

## 5. Timekeeping — RV-3032-C7

- I²C RTC with battery-backed timekeeping.
- Preserves timestamps across power loss and network outages.
- Network time (when LTE is available) can correct the RTC, but must not be required for basic
  logging.
- Backup source: **Open** — coin cell, rechargeable cell or supercapacitor, with the OR-ing/
  charging circuit required by the RTC datasheet.
- Verify package, backup voltage, current consumption, temperature range and drift before
  layout.

Timestamp rules:

- Keep a `time_valid` flag separate from the timestamp string.
- If the RTC is invalid at boot, log with `time_valid = false` and a monotonic counter; do not
  invent a wall-clock time.
- Record the RTC drift/correction source in diagnostics.

---

## 6. Local storage — W25Q128

The design includes a **Winbond W25Q128 16 MB SPI NOR** flash. It is intended for timestamped
records during network outages.

Selection criteria:

- Retention period × sample rate × record size.
- Write endurance and wear levelling.
- Power-loss behaviour.
- Temperature range.
- File-system robustness.

Record design:

- Fixed or self-describing record format.
- Schema version.
- Sequence number.
- Timestamp + validity flag.
- Per-channel validity/status.
- CRC or equivalent integrity check.
- Explicit units/scaling.

A simple record could contain:

```
schema_version, sequence, timestamp, time_valid,
temperature_1..4, ambient_temperature, relative_humidity, pressure,
battery_voltage, modem_status, alarm_flags, crc
```

Do not replace a failed reading with zero. Use a validity/status field per channel and distinguish
“no reading”, “out of range”, “open circuit” and “short circuit”.

---

## 7. Communications

### 7.1 LTE — SIMCom A7672E

- Host interface: **UART1** (GPIO7 TX / GPIO10 RX) through a **TXS0108E** level shifter
  (`VCCA` = A7672E `VDD_1V8` 1.8 V, `VCCB` = 3.3 V).
- Role: telemetry, alarms, remote supervision.
- Dedicated **TPS62130A** 5 V → 4.0 V buck for `VBAT`, with 330 µF + 100 µF + ceramics and an
  `SMBJ5.0A` TVS. Do not power it from the 3.3 V sensor LDO.
- `PWRKEY`/`RESET` driven by 2N7002 open-drain NMOS from the MCP23017 (internal pull-ups to
  VBAT); PWRKEY low 50 ms, RESET low 2.5 s, STATUS high after ~7 s.
- SIM: JAE SF72S006 socket with card detect, `USBLC6-2SC6` ESD arrays.
- `VBAT_ADC` divider (680 k/470 k) to the module ADC pin.
- RF connector `RF2` (U.FL) with a defined keep-out and coexistence with the 2.4 GHz radio.

See [decisions.md](decisions.md#adr-016--a7672e-lte-cat-1-with-4-v-buck-and-level-shift).

### 7.2 RS-485 — isolated, ADM2587E

- **ADM2587E** integrated isolated transceiver, powered from **3.3 V** (logic `VIH = 0.7 × VDD`;
  5 V would require 3.5 V and the ESP32 cannot drive it).
- `DE` and `/RE` tied to `RS485_DE` (GPIO3), with a 100 kΩ pull-down (driver disabled at boot).
- A/B differential pair; 120 Ω termination selectable with jumper `J2`; 680 Ω bias; `SM712` bus
  TVS at the connector `J4` (A / B / `ISO_GND`).
- `VISOOUT` tied to `VISOIN`; isolated 3.3 V rail `VISO_3V3`.
- Keep the connector and protection at the board edge and preserve the isolation barrier.

See [decisions.md](decisions.md#adr-017--isolated-rs-485-with-adm2587e).

### 7.3 USB-C native USB + service power

- D− = GPIO18, D+ = GPIO19.
- CC1/CC2 each have a 5.1 kΩ pull-down to GND (device/sink).
- Low-capacitance `USBLC6-2SC6` ESD on D+/D−; `SMF5.0A` TVS on VBUS.
- Route D+/D− as a 90 Ω differential pair.
- **USB service mode:** VBUS feeds `IN2` of the **TPS2121** mux; the 5 V buck feeds `IN1`
  (priority). `OUT` = `VSYS`. The board can run from USB when 24 V is absent.

See [decisions.md](decisions.md#adr-019--usb-service-mode-power-mux-tps2121).

### 7.4 Service interface

Service, flashing and console use the ESP32-C3 **USB Serial/JTAG** peripheral on GPIO18/19. There
is no UART service header; the two hardware UARTs are reserved for RS-485 (UART0) and LTE
(UART1). See [decisions.md](decisions.md#adr-021--uart-usb-serialjtag-service-uart0-rs-485-uart1-lte).

---

## 8. Power architecture

```
24 V ──> F1 ──> D3 ──> Q1 ──> VIN_PROT ──> U1 LMR38020 buck ──> 5 V ─┐
                                                                       │ IN1
USB VBUS ──> D2 ───────────────────────────────────────────────────────┤ TPS2121 ──> VSYS
                                                                       │ IN2
                    VSYS ──> U4 TLV76733 LDO ──> 3.3 V ──> ESP32, sensors, flash, RTC, expander
                    VSYS ──> U14 TPS62130A buck ──> 4.0 V ──> A7672E VBAT
                    VSYS ──> ADM2587E VDD (3.3 V logic)
```

Requirements:

- 24 V input protection: fuse `F1`, TVS `D3`, reverse-polarity P-FET `Q1`, gate clamp `D4`.
- 5 V buck sized for the 3.3 V rail plus the 4 V LTE buck input.
- TPS2121 mux: 5 V has priority; USB is the service fallback; `ST` divided to the expander.
- 3.3 V LDO thermal margin checked at maximum load and maximum ambient.
- 4 V LTE buck sized for the 2 A transmit peak with bulk capacitance.
- Star/return-path layout: modem and buck return currents must not flow through the RTD analog
  area.
- Isolated RS-485 has its own `ISO_GND` domain from the ADM2587E DC-DC.

---

## 9. I²C bus

Devices that can share the bus:

| Device | Address | Notes |
|---|---|---|
| BME280 | 0x76 (SDO low) | Fitted (`U10`) |
| RV-3032-C7 | 0x51 | Fitted (`U11`) |
| MCP23017 | 0x20 (A0–A2 = GND) | Fitted (`U16`); CS and modem control |
| ADS1115 | 0x48–0x4B | Not used; no analogue channel identified |

Rules:

- One coordinated pull-up pair to 3.3 V (`R41`/`R42`, 4.7 kΩ).
- Check total bus capacitance and target clock rate.
- Keep the bus away from the modem RF and switching nodes.
- Add test points for SDA, SCL, 3V3 and GND (`TP5`, `TP6`, `TP2`, `TP1`).
- If the bus leaves the board, use a buffer/extender; ordinary I²C is not intended for long
  cables.

---

## 10. GPIO and expansion

The ESP32-C3 does not have enough GPIOs for the full product (SPI + 4 CS + I²C + LTE UART +
RS-485 UART + DE + modem control). The detailed budget is in [pinmap.md](pinmap.md).

**Decision (ADR-018):** use the **MCP23017** for the slow signals that would otherwise burn GPIOs
(chip selects, modem control, power enables). It is not used for SPI clock/data or UART timing.

Resolved allocations:

1. **MCP23017** for the four MAX31865 CS lines and the flash CS, plus LTE PWRKEY/RESET and the
   LTE status/enable inputs.
2. **UART via USB Serial/JTAG** for service; UART0 and UART1 for RS-485 and LTE respectively, so
   no mux is needed.

Do not use an expander for timing-critical signals unless the latency and power-up state have been
validated.

---

## 11. Firmware architecture

Recommended platform: ESP-IDF + FreeRTOS.

| Task | Responsibility | Blocking policy |
|---|---|---|
| Acquisition | Read MAX31865 ×4 and BME280 | Bounded execution time |
| Time service | Maintain RTC and timestamp validity | Must not depend on LTE |
| Validation | Range, rate-of-change and cross-probe checks | Fast, deterministic |
| Logger | Append records to W25Q128 | Buffered; handle write faults |
| Alarm manager | Thresholds, duration, sensor faults | Runs even when LTE is offline |
| LTE manager | Modem state machine and telemetry | Must not block acquisition |
| RS-485 manager | Field protocol and bus handling | Independent of LTE |
| Diagnostics | Watchdog, reset cause, supply/modem status | Continuous or periodic |

Rules:

- Sampling and upload are independent schedules.
- Use queues/ring buffers between tasks; do not share mutable measurement structures without
  synchronisation.
- The logger must be power-loss aware.
- A watchdog must cover the acquisition and logger tasks, not just the idle task.

### Acquisition sequence

1. Initialise power and MCU peripherals.
2. Initialise I²C and identify the expected devices.
3. Initialise SPI and configure the four MAX31865 channels.
4. Initialise the RTC and validate the timestamp.
5. Initialise local storage.
6. Initialise LTE and RS-485 independently.
7. Start the periodic acquisition scheduler.
8. Read all RTD channels.
9. Read BME280 data.
10. Read supply/battery monitoring, if present.
11. Validate each measurement and attach status flags.
12. Timestamp and sequence the record.
13. Append to local storage.
14. Evaluate alarms.
15. Queue telemetry.
16. Transmit when the modem/network is available.
17. Retain unsent records and retry with a bounded policy.

---

## 12. Data model

Example record (illustrative, not measured data):

```json
{
  "schema_version": 1,
  "sequence": 12540,
  "timestamp": "2026-12-05T16:30:00Z",
  "time_valid": true,
  "temperature": {
    "probe_1_c": 3.8,
    "probe_2_c": 4.1,
    "probe_3_c": 3.9,
    "probe_4_c": null
  },
  "environment": {
    "ambient_temperature_c": 5.2,
    "relative_humidity_percent": 68.4,
    "pressure_hpa": 1008.2
  },
  "status": {
    "probe_1_ok": true,
    "probe_2_ok": true,
    "probe_3_ok": true,
    "probe_4_ok": false,
    "rtc_ok": true,
    "storage_ok": true,
    "cellular_connected": false
  },
  "alarms": {
    "temperature_high": false,
    "temperature_low": false,
    "sensor_fault": true
  }
}
```

Data-quality rules:

- Never substitute zero for a failed reading.
- Keep a validity/status field per channel.
- Distinguish no reading, out of range, open circuit and short circuit.
- Preserve the last valid value only as a separate field; do not present it as fresh.
- Keep timestamp validity separate from the timestamp string.
- Version the schema.

---

## 13. Alarms and faults

| Alarm | Detection basis |
|---|---|
| High temperature | Probe above the configured upper limit |
| Low temperature | Probe below the configured lower limit |
| Temperature excursion | Outside limits for a configured duration |
| Sensor disconnected | MAX31865 open-circuit fault |
| Sensor short circuit | MAX31865 fault detection |
| Implausible reading | Range and rate-of-change checks |
| Sensor disagreement | Difference between probes exceeds tolerance |
| RTC invalid | RTC not initialised or time validity lost |
| Storage failure | Write/verify error |
| Cellular unavailable | Modem/network timeout |
| Power warning | Supply/battery below threshold |

Thresholds, delay times, hysteresis and escalation are product requirements. Do not hard-code
regulatory limits until the target application and customer requirements are known.

---

## 14. PCB layout guidance

### Placement

1. Each MAX31865 close to its RTD connector.
2. The 4.02 kΩ reference resistor close to its MAX31865.
3. Short, symmetric RTD input paths per the datasheet.
4. RTD analog traces away from the buck, modem, antenna feed and switching nodes.
5. Local decoupling directly beside each IC supply pin.
6. BME280 in representative air, away from heat sources.
7. RTC and backup components per the RTC layout guidance.
8. LTE supply loop compact and wide.
9. RF path isolated from the RTD analog area.
10. Continuous ground reference where possible, following the RF/modem reference layout.

### Grounding

- Define the analog return path for the RTD front ends.
- Do not route modem peak-current returns through the RTD area.
- Avoid arbitrary ground-plane cuts under sensitive signals.
- Define the chassis/shield connection deliberately.
- If RS-485 is isolated, define the isolated power and ground domains explicitly.

### Protection

- ESD at the RTD connectors, with low leakage/capacitance.
- Differential/common-mode filtering per the MAX31865 datasheet.
- RS-485 ESD/surge at the board edge.
- 24 V input protection at the connector.

---

## 15. Open architecture decisions

1. Exact GPIO map (SPI, CS, I²C, UART, DE).
2. 3-wire vs 4-wire probes for the production build.
3. Exact probe assembly, cable length, connector and IP rating.
4. MAX31865 package and input filter/protection values.
5. BME280 on the main PCB or in a remote sensor assembly.
6. RTC backup method.
7. ADS1115: needed or not.
8. MCP23017 vs decoder vs neither.
9. UART allocation: service vs LTE vs RS-485.
10. Exact A7672E variant and power/RF implementation.
11. RS-485 isolation and protection.
12. Storage retention target and record format.
13. Sample interval, upload interval and alarm response time.
14. Product-specific temperature limits and hysteresis.
15. Final LCSC codes and JLCPCB assembly availability.

Record the decisions in [decisions.md](decisions.md).
