# Design decisions — CCH-01

This is the decision log for the CCH-01 cold-chain monitoring board. Each entry records what was
decided, why, and what it costs. The EasyEDA schematic is the implementation; this file is the
reasoning behind it.

Status vocabulary follows [docs/README.md](README.md):

| Status | Meaning |
|---|---|
| **Confirmed** | Implemented in the schematic and reviewed. Changing it needs a new decision. |
| **Proposed** | Direction agreed, not yet placed or validated. |
| **Open** | No decision. Blocks layout, firmware, or procurement. |
| **Superseded** | Replaced by a later entry; kept for history. |

When a decision changes, do not rewrite the old entry. Add a new one and mark the old one
**Superseded by ADR-xxx**.

---

## Index

| ADR | Decision | Status |
|---|---|---|
| ADR-001 | ESP32-C3FN4 as the MCU | Confirmed |
| ADR-002 | Four independent MAX31865 RTD channels | Confirmed |
| ADR-003 | PT1000 probes, 3-wire, 4.02 kΩ 0.1 % reference | Confirmed |
| ADR-004 | BME280 for local environment | Confirmed |
| ADR-005 | RV-3032-C7 for timekeeping | Confirmed |
| ADR-006 | W25Q128 16 MB SPI NOR for local logs | Confirmed |
| ADR-007 | USB-C native USB + UART0 service header | Confirmed |
| ADR-008 | 24 V → 5 V → 3.3 V power tree | Confirmed |
| ADR-009 | LTE Cat-1 modem for remote upload | Resolved by ADR-016 |
| ADR-010 | RS-485 for local wired integration | Resolved by ADR-017 |
| ADR-011 | GPIO expansion strategy | Resolved by ADR-018 |
| ADR-012 | USB power and data role | Resolved by ADR-019 |
| ADR-013 | RTC backup source | Resolved by ADR-020 |
| ADR-014 | Log retention and record format | Open (firmware) |
| ADR-015 | UART allocation | Resolved by ADR-021 |
| ADR-016 | A7672E LTE Cat-1 with 4 V buck and level shift | Confirmed |
| ADR-017 | Isolated RS-485 with ADM2587E | Confirmed |
| ADR-018 | MCP23017 GPIO expander and allocation | Confirmed |
| ADR-019 | USB service-mode power mux (TPS2121) | Confirmed |
| ADR-020 | ML621 RTC backup with internal trickle charger | Confirmed (temperature-limited) |
| ADR-021 | UART: USB Serial/JTAG service, UART0 RS-485, UART1 LTE | Confirmed |
| ADR-022 | −40…+85 °C, ±0.3 °C accuracy target and calibration | Confirmed (target) |
| ADR-023 | 24 V input protection | Confirmed |

---

## ADR-001 — ESP32-C3FN4 as the MCU

**Status:** Confirmed
**Date:** 5 December 2026

### Context

The board needs a small, low-cost MCU with native USB, 2.4 GHz Wi-Fi/BLE, enough GPIO for four
RTD front ends plus storage and communications, and a QFN package that JLCPCB can assemble.

### Decision

Use the **ESP32-C3FN4** (`U3`, LCSC C2848860): QFN-32, RISC-V, 4 MB embedded flash, native USB
Serial/JTAG on GPIO18/19, and an external 40 MHz crystal.

### Consequences

- GPIO18/19 are USB, not UART. GPIO20/21 are UART0.
- GPIO11–GPIO17 are consumed by the embedded flash and are not spare I/O.
- GPIO2, GPIO8 and GPIO9 are strapping pins and need reset-state review.
- The C3 has only two UART controllers (UART0 and UART1). This drives ADR-015.
- The available GPIO budget is tight; see [pinmap.md](pinmap.md). Do not swap the MCU family to
  avoid the pin-budget problem without revisiting this ADR.

---

## ADR-002 — Four independent MAX31865 RTD channels

**Status:** Confirmed
**Date:** 5 December 2026

### Context

A cold-storage installation typically monitors several points (air, product, evaporator, door).
Multiplexing one front end would add analog switches, leakage and settling errors, and would make
simultaneous acquisition harder.

### Decision

Use **four MAX31865ATP+T** front ends (`U2`, `U6`, `U7`, `U8`), one per 3-pin RTD connector
(`CN5`–`CN8`), each with its own 4.02 kΩ reference resistor and SPI interface.

### Consequences

- Four chip-selects are required. They are currently all labelled `CSx from U5`; this is a P0
  schematic defect (DR-02) and must be resolved with unique CS nets or a decoder.
- Four devices share SCK/MOSI/MISO, so the SPI bus must reach the MCU (DR-01).
- Each channel needs its own calibration and fault-detection path.
- The 3.3 V rail must carry four MAX31865 quiescent currents plus conversion peaks.

---

## ADR-003 — PT1000 probes with a 4.02 kΩ 0.1 % reference

**Status:** Confirmed (current wiring); production probe assembly **Open**
**Date:** 5 December 2026

### Context

PT1000 has a nominal 1000 Ω at 0 °C and roughly 3.85 Ω/°C, giving about 10× the signal of a PT100
and therefore less sensitivity to lead and switch resistance. The MAX31865 is specified for a
reference resistor of roughly 4× the RTD resistance at the low end of the range.

### Decision

- Sensor: **PT1000**, Class A target (exact probe assembly TBD).
- Reference: **4.02 kΩ, 0.1 %, 0603** per channel (`R15`, `R17`, `R19`, `R21`).
- Wiring: **3-wire** at each front end — `FORCE+`/`FORCE2` and `RTDIN−`/`FORCE−` are tied, and
  the third lead reaches `RTDIN+`.
- Connector: 3-pin 3.5 mm terminal block (`CN5`–`CN8`).

### Consequences

- The MAX31865 3-wire bit must be set in firmware and the lead-resistance compensation verified.
- A 3-wire probe cannot fully cancel unequal lead resistance; cable length and lead gauge become
  part of the accuracy budget.
- 4-wire probes would need a different connector and wiring; that is an open production choice.
- Reference resistor tolerance and tempco dominate the absolute accuracy budget. Do not substitute
  a 1 % part.

---

## ADR-004 — BME280 for local temperature, humidity and pressure

**Status:** Confirmed
**Date:** 5 December 2026

### Context

The installation benefits from ambient temperature/humidity and barometric pressure for
condensation, defrost and altitude context, separate from the product probes.

### Decision

Use a **BME280** (`U10`, LCSC C92489) in I²C mode (`CSB` tied high), on the shared I²C bus.

### Consequences

- I²C must reach the MCU and have pull-ups (DR-03).
- Address is set by `SDO`: low → `0x76`, high → `0x77`. Verify the fitted strap.
- The BME280 measures its own local environment. Placement away from the buck, LDO, ESP32 and
  modem is a layout requirement, not an optional polish.
- Self-heating must be characterised inside the enclosure.

---

## ADR-005 — RV-3032-C7 for timekeeping

**Status:** Confirmed; backup source **Open** (ADR-013)
**Date:** 5 December 2026

### Context

Cold-chain records need trustworthy timestamps across power loss and network outages. The ESP32-C3
has no battery-backed RTC domain.

### Decision

Use the **RV-3032-C7** (`U11`, LCSC C5127802), a 32.768 kHz I²C RTC with a backup supply pin.

### Consequences

- The RTC shares the I²C bus and therefore depends on DR-03 being fixed.
- `VBACKUP` currently has no source (DR-06). The board cannot hold time across power loss until
  ADR-013 is resolved.
- Drift, backup current and switchover behaviour need bench measurement; see
  [validation.md](validation.md).

---

## ADR-006 — W25Q128 16 MB SPI NOR for local logs

**Status:** Confirmed placement; interface integrity **Blocked** (DR-04, DR-05)
**Date:** 5 December 2026

### Context

The product must keep a local record when the network is unavailable, and 4 MB of internal flash is
shared with firmware and OTA.

### Decision

Use a **W25Q128JVSIQ** (`U5`, LCSC C97521), 16 MB SPI NOR, on the same SPI bus as the MAX31865s.

### Consequences

- The flash needs a real `VCC` connection and decoupling; the extracted netlist currently shows
  `VCC` reaching +3.3 V only through C7 (DR-04).
- `CS#` is labelled `MCP23017GPA4`, but no MCP23017 is fitted (DR-05). It must be driven by an MCU
  GPIO or the expander decision must be made first.
- Sharing SPI with the RTDs means the flash and RTD accesses need mutually exclusive chip-selects
  and a defined bus-idle state.
- Endurance and retention depend on record size and rate; see ADR-014.

---

## ADR-007 — USB-C for native USB and UART0 for service

**Status:** Confirmed hardware; dual-use policy **Open**
**Date:** 5 December 2026

### Context

The board needs a factory/service connection for flashing, logs and calibration, and a USB device
port for configuration and diagnostics.

### Decision

- **USB-C** receptacle (`USB1`) wired to the ESP32-C3 native USB pins GPIO18/19, with `USBLC6-2SC6`
  ESD protection and CC pull-downs.
- **UART0** on GPIO20/21 brought to a 4-pin service header (`GND`, `ESP_TX`, `ESP_RX`, `3V3` ref).
- USB is currently **data-only**: VBUS is isolated from the 5 V rail (DR-07).

### Consequences

- The service header and any future UART peripheral must not drive UART0 at the same time
  (ADR-015).
- If USB power is enabled later, OR-ing and reverse-current protection are required (ADR-012).
- The USB-C connector and ESD part must be reviewed for the cold-temperature range.

---

## ADR-008 — 24 V → 5 V → 3.3 V power tree

**Status:** Confirmed; input protection **Open**
**Date:** 5 December 2026

### Context

Cold-storage installations commonly provide 24 V DC. The sensors and MCU need a clean 3.3 V rail,
and a future LTE modem needs a supply that can survive transmit current peaks.

### Decision

- **U1** `LMR38020FSQDDARQ1` synchronous buck: 24 V → 5 V, 2 A, 4.2–80 V input.
- **U4** `TLV76733QWDRBRQ1` LDO: 5 V → 3.3 V, 1 A.
- 3.3 V feeds the ESP32-C3, four MAX31865s, BME280, RTC and flash.

### Consequences

- There is currently no fuse/PTC, TVS, reverse-polarity protection or common-mode choke at the
  24 V input (DR-08). This is a P1 blocker for a field build.
- The buck's 80 V rating must be checked against the chosen clamp voltage.
- The LDO dissipates `(5 V − 3.3 V) × I`. Four MAX31865s plus ESP32 peaks must be summed and the
  thermal margin checked.
- The LTE modem must **not** be powered from the 3.3 V sensor LDO.

---

## ADR-009 — LTE Cat-1 modem for remote upload

**Status:** Resolved by ADR-016
**Date:** 5 December 2026

### Context

Remote cold-storage sites may have no wired network. The product direction is cellular upload of
alarms and periodic records.

### Decision

Use a **SIMCom A7672E-family LTE Cat-1** modem on the board (exact variant TBD), with its own
supply path, SIM interface, `PWRKEY`/`RESET`/`STATUS`, and a cellular antenna system separate from
the ESP32-C3 2.4 GHz Wi-Fi/BLE antenna.

### Consequences

- Exact suffix, band set, supply range and hardware design guide must be selected before layout.
- Transmit bursts need bulk capacitance and a short, wide supply loop.
- The modem needs a UART or USB host interface; the ESP32-C3 has no USB host, so this competes for
  UART1 (ADR-015).
- RF keep-out and antenna coexistence with the ESP32-C3 2.4 GHz radio must be planned.
- Do not place the modem until the power and UART decisions are recorded.

---

## ADR-010 — RS-485 for local wired integration

**Status:** Resolved by ADR-017
**Date:** 5 December 2026

### Context

Some sites have a local PLC, controller or building-management system. RS-485 is the common
industrial bus for that integration.

### Decision

Add an **RS-485 half-duplex transceiver** at the board edge with A/B, DE/RE control, termination
and bias options, and ESD/surge protection.

### Consequences

- Isolation (galvanic vs non-isolated) is **Open**. It changes the power tree, ground domains and
  connector pinout.
- Termination and bias must be selectable or documented for multi-drop installations.
- DE/RE needs a GPIO, adding to the pin budget.
- The transceiver needs a UART; see ADR-015.

---

## ADR-011 — GPIO expansion strategy

**Status:** Resolved by ADR-018
**Date:** 5 December 2026

### Context

The full product needs roughly 14–17 GPIOs (four RTD CS, SPI, I²C, UART, RS-485 DE, modem control,
buttons, status LED), but the ESP32-C3 leaves about 9–10 usable GPIOs after USB, UART0, strapping,
crystal and flash. See [pinmap.md](pinmap.md).

### Options

1. **74HC138 3-to-8 decoder** for the four RTD chip-selects and flash CS. Cheapest; adds decode
   logic and requires mutually exclusive addressing.
2. **MCP23017 I²C expander** for slow control signals (CS, DE, modem control, buttons). Flexible;
   adds an I²C device and reset-state concerns.
3. **Drop the external W25Q128** and log to internal flash or external storage elsewhere. Frees CS
   and board area but weakens the local-log requirement.
4. **Reduce channel count or share functions.** Changes the product, not just the wiring.

### Decision

**None yet.** Do not place an expander or decoder until the option is chosen and recorded here.

### Consequences

- The schematic currently references an MCP23017 (`MCP23017GPA4`) that is not fitted. This is
  misleading and must be removed or implemented (DR-05).
- The GPIO map cannot be frozen until this is resolved.

---

## ADR-012 — USB power and data role

**Status:** Resolved by ADR-019
**Date:** 5 December 2026

### Context

The USB-C port is currently data-only: VBUS is protected by D2/L5 but not connected to the 5 V
rail. A service technician may expect the board to run from USB, and a future product may want to
power or charge from it.

### Options

1. **Data-only.** Keep VBUS isolated. The board always needs 24 V (or another main supply) to run.
2. **USB-powered service mode.** Add an ideal-diode/OR-ing path from VBUS to 5 V, with
   reverse-current blocking and current limiting.
3. **USB power + battery charging.** Adds a charger, fuel gauge and battery management. Out of
   scope for the current board.

### Decision

**None yet.** Record the choice before the USB front end is finalised.

### Consequences

- Option 2 changes the 5 V rail source, the input protection review and the test plan.
- Option 1 must be stated clearly in the user documentation so nobody expects USB power.

---

## ADR-013 — RTC backup source

**Status:** Resolved by ADR-020
**Date:** 5 December 2026

### Context

The RV-3032-C7 has a `VBACKUP` pin but no backup source on the current schematic (DR-06). Without
it, time is lost on every power cycle.

### Options

1. **Primary coin cell** (CR2032 or smaller). Simple, long shelf life, but user-replaceable and
   adds a holder.
2. **Rechargeable cell** (ML/VL series). Solderable, needs a charging resistor/diode and charge
   current review.
3. **Supercapacitor.** Short hold-up (days to weeks), no replacement, but limited and self-discharges.
4. **No backup.** Accept time loss and resynchronise from the network on every boot.

### Decision

**None yet.** The choice depends on the required hold-up time, service interval and enclosure.

### Consequences

- The backup circuit needs OR-ing/charging and a measurable backup current.
- A coin cell may be a shipping/logistics issue (lithium) and needs a holder height check.
- Drift and switchover must be measured; see [validation.md](validation.md).

---

## ADR-014 — Log retention and record format

**Status:** Open
**Date:** 5 December 2026

### Context

The W25Q128 provides 16 MB. Retention depends on record size, sample rate and how many channels
are stored. Power loss during a write can corrupt the log if the format is naive.

### Options

- Fixed-size records with sequence number, timestamp, channel bitmap, CRC and a commit marker.
- Append-only log with a two-sector ping-pong header.
- Filesystem (LittleFS/FAT) on the flash; simpler firmware, more wear and complexity.

### Decision

**None yet.** Define the retention target first, then calculate wear and choose the format.

### Consequences

- Retention target drives sample rate, compression and whether 16 MB is enough.
- The format must be recoverable after an interrupted write.
- A flash hold-up capacitor or early-warning circuit may be needed.

---

## ADR-015 — UART allocation

**Status:** Resolved by ADR-021
**Date:** 5 December 2026

### Context

The ESP32-C3 has **UART0** and **UART1** only. UART0 is currently the service header
(GPIO20/21). LTE and RS-485 each want a UART, and the service port must remain usable.

### Options

1. **UART mux** between service, LTE and RS-485. One UART, external mux, firmware-controlled.
2. **USB Serial/JTAG for service**, leaving UART0 and UART1 for LTE and RS-485. Frees both UARTs
   but changes the factory/service procedure.
3. **Shared service/production connector** with a mode pin. Fewer parts, more operator error.
4. **Drop one peripheral** (for example, RS-485 via an SPI transceiver or no LTE).

### Decision

**None yet.** Do not finalise the communications schematic until this is recorded.

### Consequences

- The choice changes the connector, the pin map and the firmware architecture.
- Whatever is chosen, two active transmitters must never drive the same net.

---

## ADR-016 — A7672E LTE Cat-1 with 4 V buck and level shift

**Status:** Confirmed
**Date:** 6 December 2026
**Resolves:** ADR-009

### Decision

Use a **SIMCom A7672E** Cat-1 module (`U12`, 124-pin LCC) with:

- Dedicated **TPS62130A** 5 V → 4.0 V buck (`U14`) for `VBAT` (3.4–4.2 V, 2 A peak), 330 µF +
  100 µF + ceramics, and an `SMBJ5.0A` TVS (`D8`).
- `VBAT_ADC` divider `R58`/`R59` (680 k/470 k) to pin 51.
- `PWRKEY`/`RESET` driven by **2N7002** open-drain NMOS (`Q2`/`Q3`) from the MCP23017, so the
  4 V module domain is isolated from the 3.3 V GPIO.
- UART and status through a **TXS0108E** (`U15`), `VCCA` = A7672E `VDD_1V8` (pin 15, 1.8 V),
  `VCCB` = 3.3 V.
- `JAE SF72S006` SIM socket (`J3`) with card detect, plus two `USBLC6-2SC6` ESD arrays.
- LTE U.FL antenna `RF2` with a 0 Ω series and DNP shunt placeholders.

### Consequences

- The 5 V buck (LMR38020, 2 A) is close to the A7672E 2 A GSM-class peak; Cat-1 average/peak is
  lower and the 330 µF bulk covers bursts. Verify with a transmit-current test.
- The A7672E 124-pin LCC footprint is custom and must be created or imported.
- The 1.8 V UART crossover is fixed: module TXD (pin 9) → `LTE_UART_RX`, module RXD (pin 10) →
  `LTE_UART_TX`.
- Antenna coexistence with the 2.4 GHz radio must be validated.

---

## ADR-017 — Isolated RS-485 with ADM2587E

**Status:** Confirmed
**Date:** 6 December 2026
**Resolves:** ADR-010

### Decision

Use the **ADM2587E** integrated isolated RS-485 transceiver (`U17`) at the board edge:

- Powered from **3.3 V**, not 5 V: logic `VIH = 0.7 × VDD`; at 5 V that is 3.5 V, which the
  ESP32-C3 cannot drive.
- `VISOOUT` (pin 12) tied to `VISOIN` (pin 19) per the datasheet; isolated 3.3 V on `VISO_3V3`.
- `DE` and `/RE` tied together to `RS485_DE` (GPIO3) with a 100 kΩ pull-down.
- 120 Ω termination `R64` selectable with jumper `J2`; 680 Ω bias `R65`/`R66`; `SM712` bus TVS
  `D7`.
- Connector `J4` = A / B / `ISO_GND`.

### Consequences

- The isolated ground domain (`ISO_GND`) is separate from `GND`; layout must keep the barrier.
- The 120 Ω termination is DNP by default and fitted only at a physical bus end.
- The 100 kΩ pull-down keeps the driver disabled at boot, so the UART0 ROM log cannot reach the
  bus. For production, set `EFUSE_UART_PRINT_CONTROL=3`.
- Isolation working voltage must be checked against the installation.

---

## ADR-018 — MCP23017 GPIO expander and allocation

**Status:** Confirmed
**Date:** 6 December 2026
**Resolves:** ADR-011

### Decision

Use an **MCP23017-E/SS** (`U16`) at I²C `0x20` (`A0`/`A1`/`A2` = GND) for slow signals:

- GPA0–GPA3 → `RTD1_CS`–`RTD4_CS`; GPA4 → `FLASH_CS`; GPA5/GPA6 → LTE PWRKEY/RESET gates;
  GPA7 → `RTC_INT`.
- GPB0–GPB6 → LTE status/netlight/RI, power-mux status, 5 V power-good, LTE power-enable,
  LTE power-good; GPB7 spare.
- `INTA` → `MCP_INT` (GPIO2). `INTB` is **no-connect**: both outputs default to active driver,
  so tying them together would short two outputs.
- `/RESET` pulled up by `R55` 10 kΩ.

### Consequences

- The expander is not used for SPI clock/data or UART timing.
- All expander outputs default to inputs at power-up, so they do not fight the strapping pins.
- Firmware must configure the expander before using any chip select.

---

## ADR-019 — USB service-mode power mux (TPS2121)

**Status:** Confirmed
**Date:** 6 December 2026
**Resolves:** ADR-012

### Decision

Keep the 24 V primary input and add a **TPS2121** power mux (`U13`):

- `IN1` = 5 V buck (`VOUT_5V`), `IN2` = USB VBUS; `PR1` → `IN1` selects 5 V priority.
- `OUT` = `VSYS`, feeding the 3.3 V LDO and the 4 V LTE buck.
- `CP2` → GND disables the comparator; `OV1`/`OV2` → GND disables OVP.
- `ILIM` = 36 kΩ ≈ 3 A; `C_SS` = 100 nF.
- `ST` is open-drain pulled up to `OUT`; a 100 k/100 k divider gives `PWRMUX_ST` so the
  MCP23017 input never sees 5 V.

### Consequences

- The board can run from USB in service mode, with automatic switchover to the 24 V path.
- USB VBUS still needs the `SMF5.0A` TVS and the `USBLC6-2SC6` data ESD.
- The 5 V buck must not be back-driven; TPS2121 blocks reverse current.

---

## ADR-020 — ML621 RTC backup with internal trickle charger

**Status:** Confirmed, temperature-limited
**Date:** 6 December 2026
**Resolves:** ADR-013

### Decision

Use a solderable rechargeable **ML621** cell (`BT1`, 3.0 V, 5.8 mAh) on the RV-3032-C7
`VBACKUP` pin, charged by the RTC's internal trickle charger (`TCM` = 3.0 V, `TCR` = 2 kΩ).

### Consequences

- The ML621 is rated **−20…+60 °C**, so RTC backup is not guaranteed across the −40…+85 °C
  product range. Document this clearly; the RTC itself still runs on the main rail.
- A DNP 0.1 F 5.5 V supercapacitor (`C56`) is provided as a wide-temperature alternative, at the
  cost of much shorter hold-up.
- Charging current and backup current must be measured; see [validation.md](validation.md).

---

## ADR-021 — UART: USB Serial/JTAG service, UART0 RS-485, UART1 LTE

**Status:** Confirmed
**Date:** 6 December 2026
**Resolves:** ADR-015

### Decision

- Service/flashing/console: **USB Serial/JTAG** (GPIO18/19), no UART.
- **UART0** (GPIO20/21) → RS-485 (`RS485_RXD`/`RS485_TXD`).
- **UART1** (GPIO7 TX / GPIO10 RX) → LTE, through the TXS0108E.
- Remove the 4-pin UART0 service header.

### Consequences

- Both field buses get a hardware UART; the old service header is gone.
- The `RS485_DE` pull-down keeps the bus quiet during the UART0 ROM boot log.
- Factory fixtures must use USB, not a UART header.

---

## ADR-022 — −40…+85 °C, ±0.3 °C accuracy target and calibration

**Status:** Confirmed (target)
**Date:** 6 December 2026

### Decision

Design and validate the RTD path for **−40…+85 °C** with a **±0.3 °C system accuracy target**.
The 4.02 kΩ 0.1 % reference and the MAX31865 are the baseline; absolute accuracy is achieved by
per-channel calibration against a traceable reference.

### Consequences

- ±0.3 °C over the full range is tighter than the MAX31865 + 0.1 % RREF budget alone; a
  higher-precision / lower-TCR RREF and a two-point (or multi-point) calibration are required.
- Calibration coefficients are stored per channel in non-volatile memory.
- The BME280 is not a compliance sensor; the external PT1000 probes are.
- The ML621 backup cell is outside the range (ADR-020).

---

## ADR-023 — 24 V input protection

**Status:** Confirmed
**Date:** 6 December 2026
**Resolves part of:** ADR-008

### Decision

Add, in order: **1.5 A slow fuse** (`F1`), **SMBJ33A TVS** (`D3`), **DMP6023LE P-FET** reverse
polarity (`Q1`, S to input, D to load, gate pulled low), and a **BZT52C15** gate-source clamp
(`D4`). The 33 V stand-off TVS is below the LMR38020 80 V absolute maximum.

### Consequences

- Reverse polarity is blocked by the P-FET, not a Schottky, so the drop is small.
- The 15 V gate clamp protects the DMP6023LE `Vgs` (±20 V max).
- Surge level depends on the installation; verify against the EMC/surge plan.

---

## Decision process

1. State the problem and the constraints in the ADR.
2. List the realistic options, including “do nothing”.
3. Record the decision and its consequences, including what it blocks.
4. Update the affected documents: [pinmap.md](pinmap.md), [bom.md](bom.md),
   [architecture.md](architecture.md), [todo.md](todo.md).
5. If the decision changes the schematic, note the EasyEDA revision or backup date.

Open decisions are tracked as P0/P1 items in [todo.md](todo.md).
