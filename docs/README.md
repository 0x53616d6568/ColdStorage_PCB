# CCH-01 documentation

This folder is the engineering handover for the CCH-01 cold-chain monitoring board. The
EasyEDA Pro schematic is authoritative; these documents explain the intent, record decisions,
and track what is still open.

## Read in this order

| # | Document | What it answers |
|---|---|---|
| 1 | [project-state.md](project-state.md) | Where the design is, what is confirmed, what is blocking |
| 2 | [design-review-2026-12-05.md](design-review-2026-12-05.md) | What a static review of the current netlist found |
| 3 | [todo.md](todo.md) | What to do next, in priority order |
| 4 | [architecture.md](architecture.md) | How acquisition, storage, power and communications are intended to work |
| 5 | [pinmap.md](pinmap.md) | ESP32-C3 pin allocation and GPIO-budget analysis |
| 6 | [bom.md](bom.md) | Key parts, LCSC codes and passive groups |
| 7 | [decisions.md](decisions.md) | Why the design looks the way it does |
| 8 | [validation.md](validation.md) | How the board will be tested and calibrated |
| 9 | [design-evidence.md](design-evidence.md) | Datasheet citations behind every pin-to-net assignment |
| 10 | [easyeda-import.md](easyeda-import.md) | How rev B enters EasyEDA Pro, and how to verify it |
| 11 | [easyeda-change-spec.md](easyeda-change-spec.md) | Manual change list, used only if the import is rejected |

## Status vocabulary

| Term | Meaning |
|---|---|
| **Confirmed** | Present in the schematic and reviewed; change requires a decision |
| **Proposed** | Part of the design direction but not yet placed or validated |
| **Open** | No decision yet; blocks layout or firmware |
| **Blocked** | Cannot proceed until a specific dependency is resolved |

## Source snapshot

The current documents are based on the EasyEDA backup
`Cold Storage_backup/Cold Storage_2026-12-05-19-54.epro2` (editor `3.2.209`). The live project
file is `Cold Storage.eprj2`; if the two differ, the live file wins.

## Generated hardware design artifacts

The KiCad artefacts in `hardware/` are generated from the authoritative model
`hardware/cch01_design.py` by `hardware/generate_schematic.py`:

| Artifact | Purpose |
|---|---|
| `hardware/cch01.kicad_sch` | Generated schematic (A0 page, 23 block outlines) |
| `hardware/cch01.kicad_sym` + `hardware/sym-lib-table` | Generated `cch01` symbol library |
| `hardware/cch01.net` | Generated KiCad netlist |
| `hardware/cch01-bom.csv`, `hardware/cch01-bom-summary.csv` | Generated BOM |
| `hardware/cch01-connections.md`, `hardware/cch01-design-report.md` | Generated pin/net reports |
| `hardware/cch01-kicad-import.zip` | Import package for EasyEDA Pro (see [easyeda-import.md](easyeda-import.md)) |
| `hardware/generate_easyeda_spec.py` | Generates [easyeda-change-spec.md](easyeda-change-spec.md) |
| `hardware/make_import_zip.py` | Builds and verifies `cch01-kicad-import.zip` |
| `hardware/check_easyeda_netlist.py` | Compares an EasyEDA netlist export against `cch01.net` |

Regenerate with:

```sh
cd hardware
python generate_schematic.py
python generate_easyeda_spec.py
python make_import_zip.py
```

The EasyEDA Pro project (`Cold Storage.eprj2`) has not yet been updated to rev B. The supported route
is the KiCad import in [easyeda-import.md](easyeda-import.md); the manual change list in
[easyeda-change-spec.md](easyeda-change-spec.md) is the fallback if the importer rejects the archive.

## Conventions

- Signal names use the schematic net names where they exist (`SPI_SCK`, `SDA_I2C`, `U-RX`, …).
- GPIO numbers are the ESP32-C3 GPIO numbers, not package pin numbers. Both are given in
  [pinmap.md](pinmap.md).
- Temperatures are in °C, humidity in %RH, pressure in hPa, unless stated otherwise.
- “3-wire RTD” means the MAX31865 3-wire configuration, not a generic 3-terminal sensor.
