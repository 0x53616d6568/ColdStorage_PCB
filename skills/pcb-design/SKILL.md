---
name: pcb-design
description: Datasheet-first schematic and PCB design workflow for the CCH-01 cold-chain monitor and similar mixed-signal boards. Use when capturing requirements, selecting parts, drawing or reviewing a schematic, generating a netlist/BOM, checking ERC, or preparing an EasyEDA/KiCad change set.
---

# PCB design — datasheet-first workflow

This skill is the project-local rulebook for schematic work on CCH-01. It exists because the
board mixes a 24 V input, a 2 A cellular burst load, isolated RS-485, precision RTD front ends
and a battery-backed RTC. A plausible-looking connection is not evidence; a datasheet pin
function, a reference circuit, and a netlist check are.

## 1. Non-negotiable rules

1. **No invented connections.** Every pin-to-net decision must trace to a datasheet pin table,
   a manufacturer reference circuit, or an explicit project decision. If the source is unclear,
   mark the net `TBD` and open a review item; do not guess.
2. **Pin numbers, not just names.** Datasheets reuse names (`VDD`, `GND`, `A`, `B`). Record the
   package and pin number. Package variants of the same part can have different pinouts.
3. **One source of truth.** The schematic/netlist is authoritative. BOM, pin map, and change
   spec are generated from or checked against it.
4. **Separate domains.** Keep 24 V, 5 V, 3.3 V, 4 V LTE, 1.8 V modem I/O, isolated RS-485 and
   analog RTD returns visually and electrically distinct. Name nets by domain, not by colour.
5. **Every added part earns its place.** A capacitor, pull-up, TVS or jumper needs a function and
   a datasheet or reference-design justification. "Typical" is not a reason.

## 2. Workflow

### 2.1 Capture the requirement

Write down, before choosing parts:

- input range and connector, surge/ESD environment, reverse-polarity expectation;
- load list with peak and average current, and which loads may be simultaneous;
- measurement range, accuracy, resolution, probe wiring and cable length;
- communication interfaces, isolation, termination and fail-safe requirements;
- operating and storage temperature for every block, not just the enclosure;
- service access (USB, UART, test points, boot/reset), and what must work with the lid closed;
- manufacturing target (JLCPCB assembly class, reflow profile, moisture sensitivity).

### 2.2 Select parts against the requirement

For each block:

1. Read the datasheet's **absolute maximum**, **recommended operating** and **pin function**
   tables. Note the package and thermal pad.
2. Copy the manufacturer's **reference circuit** for the mode you are using (3-wire RTD,
   half-duplex RS-485, priority power mux, etc.).
3. Calculate the values you must calculate: feedback dividers, current-limit resistors,
   switching frequency, inductor, soft-start, termination, bias, pull-ups.
4. Check the **temperature grade** and lifecycle status. A part rated only to +60 °C cannot be
   claimed for an +85 °C product.
5. Check the **logic levels** at every domain boundary. A 1.8 V modem UART does not drive a
   3.3 V MCU directly.

### 2.3 Draw the schematic

- Place the connector and protection first, then the power tree, then the loads.
- Draw the power tree as a single line: input → protection → buck → mux → rails. Label the
  current path and the peak current on each rail.
- Put decoupling at the pin it serves. Show the value and the intended loop.
- Use one unique chip-select per SPI device, or a decoder with a defined reset state.
- Give every I²C bus one pull-up pair and one set of test points.
- Show the reset/default state of every enable, chip-select, and bus-direction pin.
- Mark do-not-populate parts explicitly (termination, alternative backup, antenna matching).
- Keep unused pins either no-connected with an ERC flag or tied to a defined level. Never leave
  a control input floating because "the firmware will set it".

### 2.4 Generate and check the netlist

1. Export the netlist from the schematic tool.
2. Check for:
   - duplicate references;
   - single-pin nets;
   - nets with no driver where a driver is required;
   - power pins with no source;
   - pins connected to the wrong domain;
   - no-connect flags on pins that are actually used.
3. Run ERC. Treat every error as real until proven otherwise. Warnings need a written reason.
4. Cross-check the netlist against the pin map and the BOM. A netlist that disagrees with the
   pin map is a defect in one of them.

### 2.5 Review gates

A schematic is not ready for layout until:

- [ ] Every IC pin has a datasheet citation in the design notes.
- [ ] Every power rail has a source, a load list, and a bulk/decoupling plan.
- [ ] Every domain boundary has a level check.
- [ ] Every connector has a pinout and a cable/probe definition.
- [ ] Every bus has a default state, termination and fail-safe plan.
- [ ] Every part is available in the target assembly class and temperature grade.
- [ ] The netlist exports cleanly and ERC has no unexplained errors.
- [ ] The BOM matches the netlist and the change spec matches both.

## 3. CCH-01 block rules

### Power

- 24 V input: fuse, TVS, reverse-polarity protection, then the buck. Check the TVS clamp against
  the buck and FET ratings.
- 5 V buck: calculate the divider from the datasheet reference, the switching frequency from the
  RT table, and the inductor from the ripple/current limit. Do not copy a generic inductor.
- Priority mux: set the priority pin and comparator pin explicitly. Calculate the current limit
  from the datasheet equation. Confirm reverse-current blocking before relying on it.
- LTE rail: a dedicated high-current buck, not the 3.3 V sensor LDO. Check the module's peak
  current and bulk-capacitance requirement.

### LTE

- Follow the module hardware-design guide for VBAT bulk, ceramics, TVS, PWRKEY/RESET timing and
  SIM ESD.
- Use a transistor or open-drain stage for PWRKEY/RESET when the module domain is above the MCU
  domain. Do not expose a 4 V pull-up to a 3.3 V expander pin.
- Level-shift the 1.8 V UART and status outputs.
- Keep the antenna trace short and add a matching network footprint; values are tuned, not guessed.

### RS-485

- Isolated transceiver: connect VISOOUT to VISOIN, decouple both sides, tie DE and /RE together
  for half-duplex, and provide a default-to-receive pull-down.
- Add termination (selectable), fail-safe bias, and a bus TVS.
- Keep the isolated ground and the logic ground separate until the isolation barrier.

### RTD

- MAX31865 3-wire: FORCE+ and FORCE2 to A1; RTDIN+ to A2; RTDIN− and FORCE− to B.
- RREF between REFIN+ and REFIN−/ISENSOR; BIAS to REFIN+.
- 10 nF differential input capacitor for a 1 kΩ RTD.
- One unique CS per device; pull up each CS so the device is inactive at reset.

### RTC backup

- The RV-3032-C7 charger is configured in firmware; the hardware only needs the cell and the
  decoupling.
- Check the cell's temperature range against the product range. If it is narrower, document the
  limitation and provide an alternative footprint. Do not claim the full range for the backup.

## 4. KiCad and EasyEDA notes

- KiCad: generate a flat or hierarchical schematic with global labels; export the netlist with
  `kicad-cli sch export netlist`. Run `kicad-cli sch erc`.
- EasyEDA Pro: the live `.eprj2` is a SQLite project; schematic pages live in the `.epru` stream.
  Do not edit it with ad-hoc SQL. Produce a change spec with exact refs, pins, nets, values and
  footprints, then apply it in the GUI.
- Keep a `hardware/` directory with the KiCad project, the netlist, the BOM and a README that
  states which artifact is authoritative.

## 5. Evidence trail

For every non-obvious choice, record:

- the datasheet file/page or URL;
- the table or figure used;
- the calculation (with units);
- the resulting value and tolerance;
- the net names affected.

If the evidence is missing, the choice is **Open**, not **Confirmed**.
