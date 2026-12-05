#!/usr/bin/env python3
"""Generate docs/easyeda-change-spec.md from the authoritative design model.

The EasyEDA project cannot be edited from a script (it is a binary project
database), so this spec is the human-applicable change list.  It is derived
from the same ``cch01_design.py`` model that produces the KiCad schematic and
netlist, so the component values, footprints and pin->net assignments here are
guaranteed to match ``hardware/cch01.net``.

Run from the hardware/ directory:

    python generate_easyeda_spec.py
"""

import os
from collections import OrderedDict, defaultdict

import cch01_design as D

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), "docs", "easyeda-change-spec.md")


def pin_net(part, num):
    return part["pins"].get(str(num))


def main():
    # nets -> list of (ref, pin, pinname)
    netpins = defaultdict(list)
    for p in D.PARTS:
        for pin in D.SYMBOLS[p["lib"]]["pins"]:
            n = pin_net(p, pin[0])
            if n:
                netpins[n].append((p["ref"], str(pin[0]), pin[1]))

    by_block = OrderedDict()
    for col in D.COLUMNS:
        for b in col:
            by_block[b] = [p for p in D.PARTS if p["block"] == b]

    L = []
    a = L.append
    a("# EasyEDA change spec — CCH-01 rev B")
    a("")
    a("**Purpose:** bring the EasyEDA Pro schematic in line with the generated "
      "KiCad rev-B design.")
    a("**Source of truth:** `hardware/cch01_design.py` → `hardware/cch01.net` / "
      "`hardware/cch01-connections.md`.")
    a("**Status:** target change list; the KiCad schematic and netlist are the "
      "reference implementation.")
    a("")
    a("> The EasyEDA project is a binary database and cannot be edited from a "
      "script. Apply these changes in the EasyEDA Pro editor, then export a new "
      "netlist and diff it against `hardware/cch01.net`. Do not invent pins or "
      "connections: every row below is traceable to a datasheet pin table in "
      "`docs/design-evidence.md`.")
    a("")
    a("---")
    a("")
    a("## 0. How to apply")
    a("")
    a("1. Work block by block in the order of section 3. Each block is a "
      "self-contained power/signal island.")
    a("2. For every row, confirm the value and footprint. Footprints named here "
      "are stock KiCad 8 footprints; map them to the closest EasyEDA footprint "
      "and verify pad numbering against the part datasheet.")
    a("3. Wire pins exactly as the net table in section 4. Same-named labels are "
      "one net in both EasyEDA and KiCad, so a label is sufficient.")
    a("4. Remove the obsolete items in section 2 before adding replacements; do "
      "not leave two parts on the same net.")
    a("5. Export the EasyEDA netlist and compare node-for-node with "
      "`hardware/cch01.net`. The two files should agree on 184 components and "
      "105 named nets (plus 97 intentional no-connects).")
    a("")
    a("### Annotation policy")
    a("")
    a("- **Reused refs:** the major parts keep their baseline designators "
      "(`U1`–`U11`, `D1`, `D2`, `L1`, `RF1`, `X1`, `SW2`, `SW3`, `USB1`, "
      "`CN5`–`CN8`). Rewire them to the rev-B nets.")
    a("- **New refs:** the rev-B passives are annotated `C37`–`C112` and "
      "`R23`–`R66`; new ICs are `U12`–`U17`, new diodes `D3`–`D8`, new "
      "inductors/ferrites `L6`–`L8`, new connectors `J1`–`J4`, new transistors "
      "`Q1`–`Q3`, `BT1`, `F1`, `TP1`–`TP8`, `PF1`–`PF8`.")
    a("- **Superseded passives:** the baseline `C1`–`C36` and `R1`–`R22` are "
      "**not** carried into rev B. They are replaced by the re-annotated set "
      "above (for example the crystal load caps are now `C72`/`C73`, not "
      "`C8`/`C9`). Delete the old passive block so no stale part floats on a "
      "rev-B net.")
    a("- **No-connect:** leave a pin unconnected only where the net table shows "
      "no entry; mark it with a no-connect flag so ERC stays clean.")
    a("")
    a("---")
    a("")
    a("## 1. Block map")
    a("")
    a("| Column | Blocks |")
    a("|---:|---|")
    for i, col in enumerate(D.COLUMNS):
        a("| %d | %s |" % (i + 1, ", ".join(col)))
    a("")
    a("---")
    a("")
    a("## 2. Removed or superseded items")
    a("")
    a("| Item | Action | Reason |")
    a("|---|---|---|")
    a("| `C1`–`C36`, `R1`–`R22` | Delete | Superseded by the rev-B re-annotated "
      "passive set |")
    a("| `L2` 24 nH crystal series inductor | Delete | Not used; the 40 MHz "
      "crystal needs only the two 15 pF load caps |")
    a("| `ESDA6V1W5` SIM ESD array | Delete / do not fit | Obsolete; replaced by "
      "two `USBLC6-2SC6` (`D5`, `D6`) |")
    a("| `U9` | Not used | Designator reserved; no part |")
    a("| `CSx from U5` net label | Delete | Replaced by `RTD1_CS`–`RTD4_CS` and "
      "`FLASH_CS` |")
    a("| `MCP23017GPA4` net label | Delete | Replaced by the fitted `U16` "
      "MCP23017 with named nets |")
    a("")
    a("---")
    a("")
    a("## 3. Component changes by block")
    a("")
    a("Each table lists the target components for the block. `DNP` parts are "
      "placed but not fitted. The `Source` column names the datasheet or "
      "reference circuit that fixes the wiring.")
    a("")
    for bname, parts in by_block.items():
        a("### 3.%d %s — %s" % (
            list(by_block).index(bname) + 1, bname,
            D.BLOCK_TITLES.get(bname, bname)))
        a("")
        a("| Ref | Value | Footprint | DNP | Source |")
        a("|---|---|---|---|---|")
        for p in parts:
            a("| `%s` | %s | `%s` | %s | %s |" % (
                p["ref"], p["value"].replace("|", "\\|"),
                p["footprint"].replace("|", "\\|"),
                "yes" if p["dnp"] else "",
                (p["source"] or "").replace("|", "\\|")))
        a("")
        block_nets = sorted({n for p in parts for n in p["pins"].values() if n})
        a("Block nets: " + ", ".join("`%s`" % n for n in block_nets) + ".")
        a("")
    a("---")
    a("")
    a("## 4. Net table (authoritative)")
    a("")
    a("One row per named net. A net is complete when every listed pin is on it "
      "and no other pin is. This is the same data as "
      "`hardware/cch01-connections.md`, grouped by net instead of by part.")
    a("")
    a("| Net | Nodes | Pins (ref.pin) |")
    a("|---|---:|---|")
    for net in sorted(netpins):
        pins = netpins[net]
        a("| `%s` | %d | %s |" % (
            net, len(pins),
            ", ".join("%s.%s" % (r, pn) for r, pn, _ in pins)))
    a("")
    a("---")
    a("")
    a("## 5. Verification checklist")
    a("")
    a("- [ ] 184 components placed (no duplicates, no missing refs).")
    a("- [ ] 105 named nets; 0 single-pin nets.")
    a("- [ ] 97 pins intentionally no-connect, each flagged.")
    a("- [ ] Power flags on `GND`, `ISO_GND`, `VIN_PROT`, `VOUT_5V`, "
      "`USB_VBUS`, `VOUT_4V`, `LTE_VBAT`, `VDDA_3V3`.")
    a("- [ ] EasyEDA ERC clean (or every warning documented).")
    a("- [ ] Netlist diff against `hardware/cch01.net` is empty.")
    a("")
    a("## 6. Items that still need a supplier footprint")
    a("")
    a("- `Package_LCC:A7672E_LCC-124` (`U12`, A7672E 124-pin LCC).")
    a("- `Package_SON:MicroCrystal_RV-3032-C7` (`U11`, RV-3032-C7).")
    a("")
    a("Both must come from the EasyEDA library or be created before layout.")
    a("")

    with open(OUT, "w", encoding="utf-8", newline="\n") as f:
        f.write("\n".join(L))
    print("wrote", OUT)


if __name__ == "__main__":
    main()
