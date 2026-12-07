# Engineering todo — CCH-01 rev B

Priorities:

- **P0** — blocks the schematic/rev-B gate or a manufacturable build.
- **P1** — needed for a reliable first build.
- **P2** — polish, documentation, second-order validation.

Update this file as items close. Keep evidence links to the design review and netlist.

---

## P0 — Rev-B schematic gate

- [x] **External SPI bus connected to the MCU.** `SPI_SCK`=GPIO4, `SPI_MISO`=GPIO5,
  `SPI_MOSI`=GPIO6. Closes DR-01.
- [x] **Unique MAX31865 chip-selects.** `RTD1_CS`–`RTD4_CS` on MCP23017 GPA0–GPA3. Closes DR-02.
- [x] **I²C connected and pulled up.** GPIO0/GPIO1, 4.7 kΩ `R41`/`R42`, test points TP5/TP6.
  Closes DR-03.
- [x] **W25Q128 supply fixed.** `U5.VCC` on `+3V3` with `C77` decoupling. Closes DR-04.
- [x] **W25Q128 CS driven.** `FLASH_CS` from MCP23017 GPA4. Closes DR-05.
- [x] **RTC backup added.** ML621 `BT1` on `VBACKUP`. Closes DR-06 (temperature-limited).
- [x] **USB power decision made.** TPS2121 mux, USB service mode. Closes DR-07.
- [x] **24 V input protection added.** F1 / D3 / Q1 / D4. Closes DR-08.
- [x] **GPIO/UART map frozen.** Recorded in [pinmap.md](pinmap.md).
- [x] **KiCad ERC clean.** `kicad-cli sch erc` reports 0 violations.
- [ ] **Bring rev B into EasyEDA Pro.**
  Import `hardware/cch01-kicad-import.zip` as a new project, per
  [easyeda-import.md](easyeda-import.md). Fallback: apply
  [easyeda-change-spec.md](easyeda-change-spec.md) block by block and delete the superseded
  passives `C1`–`C36`/`R1`–`R22`.
- [ ] **Confirm the EasyEDA netlist matches `hardware/cch01.net`.**
  Export from EasyEDA Pro and run `python hardware/check_easyeda_netlist.py <export>`.
  Expected: 184 components, 202 nets, 742 pins, 105 named nets.
- [ ] **Create/import the two custom footprints** before layout:
  `Package_LCC:A7672E_LCC-124` and `Package_SON:MicroCrystal_RV-3032-C7`.

---

## P1 — Design completion

### Procurement

- [ ] Resolve LCSC codes for every TBD part (MCP23017, ADM2587E, A7672E, TPS2121, TPS62130A,
  TXS0108E, ML621, SM712, 2N7002, DMP6023LE, SMBJ33A/SMBJ5.0A, fuse, terminals, SIM socket).
- [ ] Check stock, assembly class and lifecycle.
- [ ] Confirm the A7672E band set and exact suffix.

### Power and protection

- [ ] Verify the 5 V buck margin against the A7672E transmit peak with the 330 µF bulk.
- [ ] Check the 3.3 V LDO thermal margin at max load and max ambient.
- [ ] Verify the TPS2121 ILIM (36 kΩ ≈ 3 A) against the USB source and the 5 V buck.
- [ ] Confirm the 33 V TVS clamp is below the LMR38020 80 V absolute maximum at the expected
  surge current.
- [ ] Review the reverse-polarity P-FET gate drive across the full 24 V range.

### Sensors and analog

- [ ] Confirm the MAX31865 3-wire configuration bit and fault-detection procedure.
- [ ] Decide whether series resistors / common-mode capacitors / ESD are needed on the RTD
  inputs for the installation; add them without degrading the 0.1 % reference.
- [ ] Select the higher-precision / low-TCR RREF needed for ±0.3 °C (ADR-022).
- [ ] Define the probe assembly: 3-wire Class A PT1000, cable, sheath, connector, IP rating,
  strain relief, shield termination.
- [ ] Verify BME280 placement away from the buck, LDO, modem and ESP32 heat.

### Time and storage

- [ ] Measure ML621 charge/backup current and hold-up time.
- [ ] Define the log retention target and wear budget (ADR-014).
- [ ] Define a power-loss-safe record format.

### Communications

- [ ] Verify the A7672E PWRKEY (50 ms) / RESET (2.5 s) timing in firmware.
- [ ] Verify the TXS0108E OE and the 1.8 V rail from `VDD_1V8`.
- [ ] Verify RS-485 isolation working voltage and the isolated-ground barrier in layout.
- [ ] Confirm the LTE and 2.4 GHz antenna keep-outs and coexistence.

### Mechanical and manufacturing

- [ ] Define the board outline, mounting holes and connector edge positions.
- [ ] Add fiducials.
- [ ] Generate the JLCPCB BOM/CPL and review polarized-part rotations.

---

## P2 — Validation and documentation

- [ ] Write the firmware architecture: acquisition, validation, logger, alarm, LTE, RS-485,
  watchdog, MCP23017 configuration.
- [ ] Define sample/upload intervals, retry policy and alarm thresholds.
- [ ] Write the per-channel RTD calibration procedure.
- [ ] Run the cold-soak and thermal-cycle tests (−40…+85 °C target).
- [ ] Run EMC pre-scan and the modem transmit-current test.
- [ ] Measure RTC drift with and without backup.
- [ ] Measure BME280 self-heating inside the enclosure.
- [ ] Tag each schematic milestone.

---

## Definition of done for the rev-B gate

- [x] All original P0 schematic findings closed in the KiCad netlist.
- [x] GPIO/UART map frozen.
- [x] KiCad ERC clean.
- [ ] EasyEDA schematic updated and its netlist matches the KiCad netlist.
- [ ] BOM reviewed for stock and assembly class.
- [ ] Custom footprints available.
- [ ] PCB layout can start without unresolved netlist questions.
