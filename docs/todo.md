# Engineering todo — CCH-01

Priorities:

- **P0** — blocks the acquisition/storage subsystem or the schematic review gate.
- **P1** — needed for a reliable, manufacturable first build.
- **P2** — polish, documentation, and second-order validation.

Update this file as items close. Keep the evidence links to the design review.

---

## P0 — Schematic blockers

- [ ] **Connect the external SPI bus to the MCU.**
  Assign SCK, MOSI and MISO to free ESP32-C3 GPIOs and add the labels at U3.
  See [DR-01](design-review-2026-12-05.md#dr-01---p0---external-spi-bus-is-not-connected-to-the-mcu).
- [ ] **Give each MAX31865 a unique chip-select.**
  Replace the four `CSx from U5` labels with `RTD1_CS` … `RTD4_CS`, or add a decoder/expander.
  Define the reset/default state so no two devices are selected.
  See [DR-02](design-review-2026-12-05.md#dr-02---p0---all-four-max31865-chip-selects-share-one-net-name).
- [ ] **Connect I²C to the MCU and add pull-ups.**
  Assign SDA/SCL, add one pull-up pair to +3.3 V, and add test points.
  See [DR-03](design-review-2026-12-05.md#dr-03---p0---ic-bus-is-not-connected-to-the-mcu-and-has-no-pull-ups).
- [ ] **Fix the W25Q128 supply.**
  Connect `U5.VCC` directly to +3.3 V and move C7 to VCC-to-GND decoupling.
  See [DR-04](design-review-2026-12-05.md#dr-04---p0---w25q128-vcc-appears-to-connect-only-through-c7-to-33-v).
- [ ] **Resolve the W25Q128 CS# driver.**
  Either drive it from an MCU GPIO or add the intended MCP23017. Remove the
  `MCP23017GPA4` label if the expander is not fitted.
  See [DR-05](design-review-2026-12-05.md#dr-05---p1---w25q128-cs-is-labelled-for-an-mcp23017-that-is-not-fitted).
- [ ] **Freeze the GPIO map.**
  Fill in the “assigned” column in [pinmap.md](pinmap.md) and confirm no strapping pin is
  driven at reset.
- [ ] **Resolve the UART budget.**
  UART0 is reserved for the service header. LTE and RS-485 both need a UART. Choose:
  a UART mux, a shared service/production connector, USB Serial/JTAG for service, or a
  different topology. Record the decision.
- [ ] **Run ERC and review every warning.**
  Pay special attention to power pins, no-connect flags, and same-name net labels.

---

## P1 — Design completion

### Power and protection

- [ ] Add 24 V input fuse/PTC, TVS, reverse-polarity protection and (if required) a common-mode
  choke. Verify U1’s 80 V rating against the clamp.
- [ ] Decide whether USB is data-only or a supported power source. If supported, add OR-ing and
  reverse-current blocking.
- [ ] Add a bulk capacitor near the LTE modem supply (when the modem is added).
- [ ] Review the 3.3 V rail load: ESP32 peaks, four MAX31865s, BME280, RTC, flash, modem logic.
  Confirm U4 thermal margin.

### Sensors and analog

- [ ] Add RTD series resistors, common-mode capacitors and ESD protection per the MAX31865
  reference design, without degrading the 0.1 % reference accuracy.
- [ ] Confirm the MAX31865 3-wire configuration bit and the fault-detection procedure.
- [ ] Define the probe assembly: 3-wire Class A PT1000, cable length, sheath, connector, IP
  rating, strain relief and shield termination.
- [ ] Add test points for RTD+ / RTD− on at least one channel.
- [ ] Verify the BME280 placement: away from the modem, buck, LDO and ESP32 heat; provide a
  vent/path to representative air if the board is inside an enclosure.
- [ ] Verify the BME280 I²C address strap (SDO low → 0x76) and the RTC address.

### Time and storage

- [ ] Select the RTC backup source (coin cell, rechargeable cell or supercapacitor) and add the
  OR-ing/charging circuit.
- [ ] Define the log retention target and calculate flash wear:
  record size × sample rate × retention period vs. W25Q128 endurance.
- [ ] Define a power-loss-safe record format (sequence number, CRC, commit marker).
- [ ] Add a flash hold-up capacitor or early-warning circuit if a write can be interrupted by
  power loss.

### Communications

- [ ] Select the exact A7672E variant and read its hardware design guide.
- [ ] Add the LTE supply, bulk capacitance, PWRKEY/RESET/STATUS, SIM interface and RF path.
- [ ] Select the RS-485 transceiver; decide isolation, termination, bias and ESD/surge.
- [ ] Add the RS-485 A/B differential pair, connector and protection at the board edge.
- [ ] Confirm the antenna keep-out and the coax/U.FL routing.

### Mechanical and manufacturing

- [ ] Define the board outline, mounting holes, connector edge positions and enclosure.
- [ ] Add fiducials and test points.
- [ ] Check every LCSC part for stock, assembly class and lifecycle.
- [ ] Generate the JLCPCB BOM/CPL and review the rotation/orientation of polarized parts.

---

## P2 — Validation and documentation

- [ ] Write the firmware architecture: acquisition task, validation, logger, alarm manager,
  LTE manager, RS-485 manager, watchdog.
- [ ] Define the sample interval, upload interval, retry policy and alarm thresholds.
- [ ] Write the calibration procedure for the four RTD channels.
- [ ] Run a cold-soak test (−30 °C to +60 °C or the target range).
- [ ] Run an EMC pre-scan and a modem transmit-current test.
- [ ] Measure RTC drift with and without the backup supply.
- [ ] Measure BME280 self-heating inside the enclosure.
- [ ] Update this repository after each schematic milestone and tag the release.

---

## Definition of done for the schematic gate

- [ ] All P0 items closed or explicitly waived.
- [ ] GPIO/UART map frozen and recorded in [pinmap.md](pinmap.md).
- [ ] ERC clean.
- [ ] BOM reviewed for stock and assembly class.
- [ ] Design review findings closed with a note in [decisions.md](decisions.md).
- [ ] PCB layout can start without unresolved netlist questions.
