# Design review — 5 December 2026

**Scope:** Static review of the EasyEDA Pro schematic snapshot
`Cold Storage_backup/Cold Storage_2026-12-05-19-54.epro2`.
**Method:** The `.epro2` backup is a ZIP containing `Cold Storage.epru`. The `.epru` was parsed
for symbols, component placement, wires and net labels, and a geometric netlist was built from
pin coordinates and wire segments. Component metadata (MPN, LCSC code, package) was read from the
EasyEDA device records.
**Not an ERC:** This is a connectivity review, not an electrical rule check. Confirm every item
in EasyEDA Pro before changing the schematic.

---

## Severity

| Level | Meaning |
|---|---|
| **P0** | Prevents the acquisition or storage subsystem from working; must be fixed before layout |
| **P1** | Important for reliability, compliance or bring-up; decide before layout freeze |
| **P2** | Verify / cleanup; can be handled during layout review |

---

## Findings

### DR-01 — P0 — External SPI bus is not connected to the MCU

**Observed:** The nets `SPI_SCK`, `SPI_MOSI` and `SPI_MISO` appear at U2, U5, U6, U7 and U8
(the four MAX31865s and the W25Q128). There are no matching net labels, wires or pins at U3
(ESP32-C3). The unconnected U3 pins include GPIO3, GPIO4, GPIO5, GPIO6, GPIO7 and GPIO10.

**Impact:** The MCU cannot talk to any RTD front end or the external flash.

**Recommendation:** Assign the external SPI bus to free GPIOs, add the net labels at U3, and
record the assignment in [pinmap.md](pinmap.md). Keep the internal-flash pins (GPIO11–GPIO17)
untouched.

---

### DR-02 — P0 — All four MAX31865 chip-selects share one net name

**Observed:** Each MAX31865 `#CS` pin has its own 10 kΩ pull-up and a net label with the same
text, `CSx from U5`. There is no unique CS net per device and no driver at the MCU.

**Impact:** In EasyEDA, same-named net labels are the same net. All four converters would be
selected together, so SPI reads would collide and the bus would not work.

**Recommendation:** Give each device a unique CS net (`RTD1_CS` … `RTD4_CS`) driven by a GPIO,
a 74HC138-type decoder, or an I²C expander. If a decoder is used, define the inactive state and
the power-up default so no two devices are selected at reset.

---

### DR-03 — P0 — I²C bus is not connected to the MCU and has no pull-ups

**Observed:** `SDA_I2C` and `SCL_I2C` appear only at U10 (BME280) and U11 (RV-3032-C7). There
are no matching labels or wires at U3, and no resistors from SDA/SCL to +3.3 V.

**Impact:** The environmental sensor and RTC are unreachable and the bus has no defined idle
level.

**Recommendation:** Assign SDA/SCL to free GPIOs, add one pair of pull-ups (start with 2.2–4.7 kΩ
and check bus capacitance), and add test points. Do not add a second pull-up pair on a sensor
breakout.

---

### DR-04 — P0 — W25Q128 `VCC` appears to connect only through C7 to +3.3 V

**Observed:** The extracted net contains only `C7.2` and `U5.8 (VCC)`. `C7.1` is on `+3.3V`.
In other words, the flash supply pin is separated from the 3.3 V rail by a 100 nF capacitor.

**Impact:** If this is what the schematic says, the flash has no DC supply. C7 should be a
decoupling capacitor from VCC to GND, not a series element.

**Recommendation:** Verify in EasyEDA. The intended topology is `+3.3V → U5.VCC`, with C7 from
`U5.VCC` to `GND` placed close to the pin. Add a bulk capacitor if the layout is far from the
regulator.

---

### DR-05 — P1 — W25Q128 `CS#` is labelled for an MCP23017 that is not fitted

**Observed:** U5 `CS#` is connected to the net label `MCP23017GPA4` and to a 10 kΩ pull-up
(R13). No MCP23017 appears in the BOM or the schematic.

**Impact:** The external flash is permanently deselected. If the intent is to drive it from the
ESP32, the net is wrong; if the intent is an expander, the expander is missing.

**Recommendation:** Decide whether the W25Q128 is driven directly by an MCU GPIO or by an
expander. If the expander is kept, add it to the schematic and BOM and define its reset state.
If the W25Q128 is not needed for the first build, mark it DNP and remove the net label.

---

### DR-06 — P1 — RTC backup supply is missing

**Observed:** U11 `VBACKUP` is connected only to the net `BackUp battery 3.3V`. There is no
battery, supercapacitor, diode OR-ing or charging circuit in the BOM.

**Impact:** The RTC loses time when the main 3.3 V rail is off, defeating the timestamp-
continuity requirement.

**Recommendation:** Select a backup source (primary coin cell, rechargeable cell or
supercapacitor) and add the OR-ing/charging network required by the RV-3032-C7 datasheet.
Record the choice in [decisions.md](decisions.md).

---

### DR-07 — P1 — USB VBUS is isolated from the 5 V rail

**Observed:** `+VBUS` connects to USB1, D2, C20, L5 and D1. L5 feeds `+VBUS_Filtered`, which
connects only to C21. There is no path from `+VBUS_Filtered` to `+5V`.

**Impact:** The board cannot be powered from USB. That may be intentional (data-only USB), but
it is not stated in the design notes.

**Recommendation:** Decide whether USB is data-only or a supported power source. If USB power is
required, add a power-path/OR-ing circuit, reverse-current blocking, and a clear priority between
24 V and USB. If data-only, document it and consider removing the unused VBUS filtering parts.

---

### DR-08 — P1 — No 24 V input protection

**Observed:** The 24 V input reaches U1 `VIN`/`EN` through C1/C2. There is no fuse, TVS,
reverse-polarity device, or common-mode choke in the BOM.

**Impact:** A miswired or transient-prone 24 V installation can destroy the buck and the rest of
the board.

**Recommendation:** Add input protection appropriate to the installation: fuse or PTC, TVS
clamp, reverse-polarity MOSFET or diode, and optionally a common-mode choke. Verify U1’s 80 V
rating against the transient clamp.

---

### DR-09 — P1 — RTD input protection/filtering is minimal

**Observed:** Each MAX31865 channel has a 10 nF differential capacitor across `RTDIN+`/`RTDIN−`
(C27, C30, C33, C36). There are no series resistors, common-mode capacitors, or ESD devices on
the connector side.

**Impact:** Long probe cables can inject ESD and RF noise into the RTD front end. The MAX31865
datasheet recommends an input filter; the current network may be insufficient for an industrial
installation.

**Recommendation:** Review the MAX31865 reference design and add a differential/common-mode
filter and ESD protection that do not compromise the 0.1 % reference accuracy. Keep the filter
close to the IC and the protection close to the connector.

---

### DR-10 — P2 — U3 exposed pad is not shown tied to GND

**Observed:** U3 pin 33 (EP) is unconnected in the extracted netlist.

**Impact:** The QFN thermal pad should be soldered to a grounded copper area for thermal and
electrical reasons.

**Recommendation:** Verify the symbol/footprint connection. If the pad is not a schematic pin,
ensure the footprint has a GND pad and the layout stitches it to the ground plane.

---

### DR-11 — P2 — VDD3P3 filter input appears unconnected

**Observed:** The VDD3P3 filter is L4 with C13/C15 on one side and C14 on the other. The
C13/C15/L4 input node is unnamed in the extracted netlist; no +3.3 V label was found on it.

**Impact:** If confirmed, the ESP32 main digital supply (VDD3P3, pins 2/3) is not powered.

**Recommendation:** Verify in EasyEDA. The intended topology is `+3.3V → C13/C15 → L4 → C14 →
U3 VDD3P3`. Add the +3.3 V label or wire if it is missing.

---

## Positive observations

- The 3-wire RTD wiring is consistent across all four channels.
- The 4.02 kΩ 0.1 % reference resistors are present and correctly associated with each MAX31865.
- The USB-C CC pins have independent 5.1 kΩ pull-downs.
- The USB data pair has ESD protection (USBLC6-2SC6) and the VBUS input has a TVS.
- The 2.4 GHz matching network and U.FL connector are present.
- The reset and BOOT buttons have pull-ups and the BOOT pin is on GPIO9.
- The BME280 is strapped for I²C (CSB high, SDO low → address 0x76).
- The W25Q128 has IO2/IO3 pull-ups, which is good practice for SPI NOR.

---

## Recommended review order

1. Fix DR-01, DR-02 and DR-03 together — they define the MCU pin map.
2. Fix DR-04 and DR-05 — they determine whether the external flash is usable.
3. Decide DR-06 and DR-07 — they affect enclosure, power and connector strategy.
4. Add DR-08 and DR-09 — they affect layout and installation robustness.
5. Verify DR-10 and DR-11 during the symbol/footprint review.
6. Re-run ERC and update [pinmap.md](pinmap.md) and [todo.md](todo.md).


---

## Resolution status — rev B (6 December 2026)

The findings above were resolved in the generated rev-B design (`hardware/cch01_design.py` →
`hardware/cch01.net`). This section records the closing action; the original findings are kept for
history.

| Finding | Severity | Resolution | Where it landed |
|---|---|---|---|
| DR-01 | P0 | Closed | `SPI_SCK`/`SPI_MISO`/`SPI_MOSI` at U3 GPIO4/5/6 |
| DR-02 | P0 | Closed | `RTD1_CS`-`RTD4_CS` via MCP23017 GPA0-GPA3 |
| DR-03 | P0 | Closed | I2C GPIO0/1 + `R41`/`R42` + TP5/TP6 |
| DR-04 | P0 | Closed | `U5.VCC` on `+3V3`, `C77` decoupling |
| DR-05 | P1 | Closed | `FLASH_CS` via MCP23017 GPA4 |
| DR-06 | P1 | Closed (temperature-limited) | ML621 backup on `VBACKUP` (ADR-020) |
| DR-07 | P1 | Closed | TPS2121 mux, USB service mode (ADR-019) |
| DR-08 | P1 | Closed | F1 / D3 / Q1 / D4 |
| DR-09 | P1 | Deferred | Differential cap present; series/ESD review opened |
| DR-10 | P2 | Closed | U3.33 on GND |
| DR-11 | P2 | Closed | L7/C66-C70 on `+3V3`/`VDDA_3V3` |

The revised review checklist is:

1. Re-run the ERC: `kicad-cli sch erc --severity-all --format report -o cch01-erc.rpt hardware/cch01.kicad_sch` — **0 violations**.
2. Re-export the netlist: `kicad-cli sch export netlist --format kicadsexpr -o cch01.net hardware/cch01.kicad_sch`.
3. Confirm the node count and single-pin checks in `hardware/cch01-design-report.md`.
4. Apply the rev-B change set to the EasyEDA project per [easyeda-change-spec.md](easyeda-change-spec.md).
