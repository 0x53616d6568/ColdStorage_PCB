# Getting rev B into EasyEDA Pro

**Status:** prepared 7 December 2026.

The rev-B design exists as a validated KiCad 8 project. This page describes how it is brought into
EasyEDA Pro, and how to verify the result.

You do not need to rebuild anything by hand. EasyEDA Pro imports KiCad projects directly.

---

## 1. Why not edit the EasyEDA project file directly

The local EasyEDA Pro project (`Cold Storage.eprj2`) is a **SQLite database** whose document
payloads are stored as encrypted, non-block-aligned blobs (entropy ≈ 8.0 bit/byte). There is no
documented format, and the editor rewrites the whole project on save. Writing into it from outside
would risk corrupting the live project for no benefit, because EasyEDA Pro already has a supported
import path for exactly this case.

The readable artifacts on disk are the `.epro2` backups, which are ZIP archives containing
`project2.json`, the native `.epru` document stream, and page images. Those are app-generated
exports, not an authoring format.

---

## 2. The import package

`hardware/cch01-kicad-import.zip`

| Entry | Purpose |
|---|---|
| `cch01/cch01.kicad_pro` | KiCad 8 project |
| `cch01/cch01.kicad_sch` | A0 schematic, 23 block outlines |
| `cch01/cch01.kicad_sym` | `cch01` symbol library (generated) |
| `cch01/sym-lib-table` | Points at `${KIPRJMOD}/cch01.kicad_sym` |

The package is self-contained: extracted to an empty folder, `kicad-cli` still exports the netlist
with **184 components / 202 nets (105 named + 97 intentional no-connects)** and ERC reports **0
violations**. No external symbol library is required.

Rebuild and re-verify it after any change to the design model:

```sh
cd hardware
python generate_schematic.py
python make_import_zip.py
```

There is no `.kicad_pcb` yet — layout has not started. The current EasyEDA PCB document is also
empty (metadata only), so nothing is discarded by importing as a new project.

---

## 3. Import steps

1. Close the open project so the **start page** is visible.
2. Choose **Import → KiCad**.
3. Select `hardware/cch01-kicad-import.zip`.
4. Import as a **new project** (for example `CCH-01 rev B`), not into `Cold Storage`.
5. Open the imported schematic and confirm all four block groups are present.

EasyEDA Pro supports KiCad projects "below 10.0", and this is KiCad 8.0.5, so the importer accepts
it directly. Do not re-zip the folder by hand — the archive is already in the layout the importer
expects.

Keep the `Cold Storage` project untouched; it holds the rev-A schematic and is the reference for the
change list in [easyeda-change-spec.md](easyeda-change-spec.md).

---

## 4. What to expect after import

- Symbols arrive from the bundled `cch01` library; they are simple rectangular bodies with correct
  pin numbers and names.
- Wires, local labels and the 105 named nets come across, because they are real KiCad connectivity
  (ERC is clean).
- **Footprints are names only.** 176 real parts carry a KiCad footprint string (for example
  `Package_QFP:LQFP-32`), but the footprint libraries are not bundled. Assign LCSC parts and
  footprints in EasyEDA before layout. This matches the open items in [bom.md](bom.md).
- Two custom footprints still have to be supplied: `Package_LCC:A7672E_LCC-124` and
  `Package_SON:MicroCrystal_RV-3032-C7`.

---

## 5. Verification

After import, export the netlist from EasyEDA Pro (**File → Export → Netlist**; the Protel format is
the easiest to read) and run the comparison tool:

```sh
cd hardware
python check_easyeda_netlist.py path\to\easyeda_export.net
```

It auto-detects KiCad s-expression, Protel/Altium, CSV and JSON netlists, then compares two things:

- **components** — every reference designator on both sides;
- **connectivity** — for each pin, the exact set of pins it shares a net with. This is independent
  of net naming, so EasyEDA's renamed or auto-numbered nets do not create false alarms.

It also reports which of the 105 named nets kept their names. Exit code is 0 only when components
and pin-level connectivity both match.

Expected fingerprint:

| Quantity | Value |
|---|---|
| Components | 184 |
| Nets | 202 (105 named + 97 no-connect) |
| Pins compared | 742 |
| ERC violations (KiCad) | 0 |

The four RTD channels must appear as `RTD1_CS`…`RTD4_CS` driven from the MCP23017, and the modem
UART as `LTE_UART_TX` / `LTE_UART_RX` crossing the TXS0108E. If either is missing, the import lost
connectivity and the change list in [easyeda-change-spec.md](easyeda-change-spec.md) is the fallback.
