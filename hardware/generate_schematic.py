#!/usr/bin/env python3
"""Generate the CCH-01 KiCad schematic, symbol library, BOM and connection table.

The component / net model lives in cch01_design.py.  This script is purely a
renderer: it lays the parts out on an A0 sheet, gives every pin a short stub
and a local label, and lets KiCad merge the labels into nets.  No electrical
decision is made here.

Run from the hardware/ directory:

    python generate_schematic.py
"""

import csv
import os
import re
import uuid
from collections import Counter, OrderedDict, defaultdict

import cch01_design as D

HERE = os.path.dirname(os.path.abspath(__file__))
PROJECT = "cch01"
ROOT = str(uuid.uuid4())
G = 1.27
PIN_PITCH = 2.54
STUB = 3.81
CW = 158.0
GAP = 6.0
COL_X0 = [15.0 + i * 165.0 for i in range(7)]


def snap(v):
    return round(round(v / G) * G, 4)


def U():
    return str(uuid.uuid4())


def q(s):
    return '"' + str(s).replace("\\", "\\\\").replace('"', '\\"') + '"'


# ---------------------------------------------------------------------------
# Symbol geometry
# ---------------------------------------------------------------------------

def geom(sym):
    style = sym["style"]
    if style == "2pin":
        return {
            "body": ("rect", -1.016, -2.54, 1.016, 2.54),
            "pins": [
                {"num": str(sym["pins"][0][0]), "name": sym["pins"][0][1],
                 "type": sym["pins"][0][2], "x": 0.0, "y": 3.81,
                 "angle": 270, "length": 1.27, "side": "top"},
                {"num": str(sym["pins"][1][0]), "name": sym["pins"][1][1],
                 "type": sym["pins"][1][2], "x": 0.0, "y": -3.81,
                 "angle": 90, "length": 1.27, "side": "bottom"},
            ],
            "w": 2.032, "h": 5.08, "style": style,
        }
    if style == "1pin":
        return {
            "body": ("circle", 0.0, 0.0, 0.762),
            "pins": [
                {"num": str(sym["pins"][0][0]), "name": sym["pins"][0][1],
                 "type": sym["pins"][0][2], "x": 0.0, "y": 2.54,
                 "angle": 270, "length": 1.27, "side": "top"},
            ],
            "w": 1.524, "h": 3.81, "style": style,
        }
    # ic
    pins = sorted(sym["pins"],
                  key=lambda p: int(p[0]) if str(p[0]).isdigit() else 0)
    left = pins[0::2]
    right = pins[1::2]
    n = max(len(left), len(right))
    H = (n + 1) * PIN_PITCH
    W = round(sym["width"] / PIN_PITCH) * PIN_PITCH
    out = []
    for side, group in (("left", left), ("right", right)):
        m = len(group)
        for i, p in enumerate(group):
            y = (m - 1) * PIN_PITCH / 2 - i * PIN_PITCH
            if side == "left":
                x, ang = -W / 2 - 2.54, 0
            else:
                x, ang = W / 2 + 2.54, 180
            out.append({"num": str(p[0]), "name": p[1], "type": p[2],
                        "x": x, "y": y, "angle": ang, "length": 2.54,
                        "side": side})
    return {"body": ("rect", -W / 2, -H / 2, W / 2, H / 2),
            "pins": out, "w": W, "h": H, "style": "ic"}


def bbox(part):
    sym = D.SYMBOLS[part["lib"]]
    g = geom(sym)
    if sym["style"] == "2pin":
        return 30.0, 40.0
    if sym["style"] == "1pin":
        return 18.0, 34.0
    return g["w"] + 52.0, g["h"] + 12.0


# ---------------------------------------------------------------------------
# KiCad emitters
# ---------------------------------------------------------------------------

def emit_lib_symbol(symname, sym, prefix):
    g = geom(sym)
    name = "cch01:" + symname
    lines = []
    if sym["style"] == "ic":
        flags = "(pin_names (offset 0.508))"
    else:
        flags = "(pin_numbers hide) (pin_names (offset 0) hide)"
    lines.append("  (symbol %s %s (exclude_from_sim no) (in_bom yes) (on_board yes)"
                 % (q(name), flags))
    lines.append('    (property "Reference" %s (at 0 %.2f 0) (effects (font (size 1.27 1.27))))'
                 % (q(prefix), g["h"] / 2 + 2.54))
    lines.append('    (property "Value" %s (at 0 %.2f 0) (effects (font (size 1.27 1.27))))'
                 % (q(symname), -g["h"] / 2 - 2.54))
    lines.append('    (property "Footprint" "" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))')
    lines.append('    (property "Datasheet" "" (at 0 0 0) (effects (font (size 1.27 1.27)) hide))')
    lines.append('    (symbol %s' % q(symname + "_0_1"))
    body = g["body"]
    if body[0] == "rect":
        _, x1, y1, x2, y2 = body
        fill = "background" if sym["style"] == "ic" else "none"
        lines.append('      (rectangle (start %.3f %.3f) (end %.3f %.3f) '
                     '(stroke (width 0.254) (type default)) (fill (type %s)))'
                     % (x1, y1, x2, y2, fill))
    else:
        _, cx, cy, r = body
        lines.append('      (circle (center %.3f %.3f) (radius %.3f) '
                     '(stroke (width 0.254) (type default)) (fill (type none)))'
                     % (cx, cy, r))
    lines.append('    )')
    lines.append('    (symbol %s' % q(symname + "_1_1"))
    for p in g["pins"]:
        lines.append('      (pin %s line (at %.3f %.3f %d) (length %.2f)'
                     % (p["type"], p["x"], p["y"], p["angle"], p["length"]))
        lines.append('        (name %s (effects (font (size 1.27 1.27))))'
                     % q(p["name"]))
        lines.append('        (number %s (effects (font (size 1.27 1.27))))'
                     % q(p["num"]))
        lines.append('      )')
    lines.append('    )')
    lines.append('  )')
    return "\n".join(lines)


def emit_placed(part, cx, cy, g):
    dnp = "yes" if part["dnp"] else "no"
    inbom = "no" if part["dnp"] else "yes"
    lines = []
    lines.append('  (symbol (lib_id %s) (at %.4f %.4f 0) (unit 1) '
                 '(exclude_from_sim no) (in_bom %s) (on_board yes) (dnp %s)'
                 % (q("cch01:" + part["lib"]), cx, cy, inbom, dnp))
    lines.append('    (uuid %s)' % U())
    if g["style"] == "ic":
        rx, ry = cx - g["w"] / 2, cy - g["h"] / 2 - 1.27
        vx, vy = cx - g["w"] / 2, cy - g["h"] / 2 - 3.81
    else:
        rx, ry = cx + 2.54, cy - 1.27
        vx, vy = cx + 2.54, cy + 1.27
    lines.append('    (property "Reference" %s (at %.4f %.4f 0) '
                 '(effects (font (size 1.27 1.27)) (justify left)))'
                 % (q(part["ref"]), rx, ry))
    lines.append('    (property "Value" %s (at %.4f %.4f 0) '
                 '(effects (font (size 1.27 1.27)) (justify left)))'
                 % (q(part["value"]), vx, vy))
    lines.append('    (property "Footprint" %s (at %.4f %.4f 0) '
                 '(effects (font (size 1.27 1.27)) hide))'
                 % (q(part["footprint"]), cx, cy))
    lines.append('    (property "Datasheet" "" (at %.4f %.4f 0) '
                 '(effects (font (size 1.27 1.27)) hide))' % (cx, cy))
    for p in g["pins"]:
        lines.append('    (pin %s (uuid %s))' % (q(p["num"]), U()))
    lines.append('    (instances (project %s (path "/%s" (reference %s) (unit 1))))'
                 % (q(PROJECT), ROOT, q(part["ref"])))
    lines.append('  )')
    return "\n".join(lines)


def emit_net(part, cx, cy, g):
    out = []
    for p in g["pins"]:
        sx = snap(cx + p["x"])
        sy = snap(cy - p["y"])
        net = part["pins"].get(p["num"])
        if not net:
            out.append('  (no_connect (at %.4f %.4f) (uuid %s))'
                       % (sx, sy, U()))
            continue
        side = p["side"]
        if side == "left":
            ex, ey, rot, just = sx - STUB, sy, 0, "right"
        elif side == "right":
            ex, ey, rot, just = sx + STUB, sy, 0, "left"
        elif side == "top":
            ex, ey, rot, just = sx, sy - STUB, 90, "left"
        else:
            ex, ey, rot, just = sx, sy + STUB, 270, "left"
        ex, ey = snap(ex), snap(ey)
        out.append('  (wire (pts (xy %.4f %.4f) (xy %.4f %.4f)) '
                   '(stroke (width 0) (type default)) (uuid %s))'
                   % (sx, sy, ex, ey, U()))
        out.append('  (label %s (at %.4f %.4f %d) (effects (font (size 1.27 1.27)) '
                   '(justify %s bottom)) (uuid %s))'
                   % (q(net), ex, ey, rot, just, U()))
    return out


# ---------------------------------------------------------------------------
# Layout
# ---------------------------------------------------------------------------

def layout():
    placements = {}
    blocks = {}
    for ci, names in enumerate(D.COLUMNS):
        y = 25.0
        for bname in names:
            items = [p for p in D.PARTS if p["block"] == bname]
            x = 0.0
            ry = 0.0
            row_h = 0.0
            rows = []
            for p in items:
                w, h = bbox(p)
                if x + w > CW and x > 0:
                    ry += row_h + GAP
                    x = 0.0
                    row_h = 0.0
                rows.append((p, x, ry, w, h))
                x += w + GAP
                row_h = max(row_h, h)
            bh = ry + row_h
            for p, px, py, w, h in rows:
                placements[p["ref"]] = (COL_X0[ci] + px + w / 2,
                                        y + 8 + py + h / 2)
            blocks[bname] = (COL_X0[ci], y, CW, 8 + bh + 8)
            y += 8 + bh + 12
    return placements, blocks


# ---------------------------------------------------------------------------
# Reports
# ---------------------------------------------------------------------------

def write_reports(placements, blocks):
    bom_path = os.path.join(HERE, "cch01-bom.csv")
    with open(bom_path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["Ref", "Value", "Footprint", "Block", "DNP",
                    "Source", "Description"])
        for p in D.PARTS:
            w.writerow([p["ref"], p["value"], p["footprint"], p["block"],
                        "DNP" if p["dnp"] else "", p["source"], p["desc"]])

    groups = OrderedDict()
    for p in D.PARTS:
        key = (p["value"], p["footprint"], p["dnp"])
        groups.setdefault(key, []).append(p["ref"])
    with open(os.path.join(HERE, "cch01-bom-summary.csv"), "w", newline="",
              encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["Value", "Footprint", "Qty", "DNP", "Refs"])
        for (val, fp, dnp), refs in groups.items():
            w.writerow([val, fp, len(refs), "DNP" if dnp else "",
                        " ".join(refs)])

    lines = ["# CCH-01 pin-to-net connections", "",
             "Generated from `hardware/cch01_design.py`. One row per symbol pin.",
             "", "| Ref | Pin | Pin name | Net | DNP | Source |",
             "|---|---|---|---|---|---|"]
    for p in D.PARTS:
        for pin in D.SYMBOLS[p["lib"]]["pins"]:
            num = str(pin[0])
            net = p["pins"].get(num) or "(no connect)"
            lines.append("| %s | %s | %s | %s | %s | %s |" % (
                p["ref"], num, pin[1].replace("|", "\\|"), net,
                "DNP" if p["dnp"] else "",
                (p["source"] or "").replace("|", "\\|")))
    with open(os.path.join(HERE, "cch01-connections.md"), "w",
              encoding="utf-8", newline="\n") as f:
        f.write("\n".join(lines) + "\n")

    netpins = defaultdict(list)
    for p in D.PARTS:
        for pin in D.SYMBOLS[p["lib"]]["pins"]:
            net = p["pins"].get(str(pin[0]))
            if net:
                netpins[net].append("%s.%s" % (p["ref"], pin[0]))
    singles = {n: v for n, v in netpins.items() if len(v) < 2}

    KFP = r"D:\Program Files\KiCad\8.0\share\kicad\footprints"
    custom_fp = []
    for fp in sorted({p["footprint"] for p in D.PARTS if p["footprint"]}):
        lib, name = fp.split(":", 1)
        if not os.path.exists(os.path.join(KFP, lib + ".pretty",
                                           name + ".kicad_mod")):
            custom_fp.append(fp)

    r = ["# CCH-01 generated design report", "",
         "Generated from `hardware/cch01_design.py` by `generate_schematic.py`.",
         "", "## Summary", "",
         "- Parts: %d" % len(D.PARTS),
         "- Symbol types used: %d" % len({p["lib"] for p in D.PARTS}),
         "- Nets: %d" % len(netpins),
         "- Single-pin nets: %d" % len(singles),
         "- DNP parts: %d (%s)" % (
             sum(1 for p in D.PARTS if p["dnp"]),
             ", ".join(p["ref"] for p in D.PARTS if p["dnp"])),
         "- No-connect pins: %d" % sum(
             1 for p in D.PARTS for pin in D.SYMBOLS[p["lib"]]["pins"]
             if not p["pins"].get(str(pin[0]))),
         "", "## Parts per block", "", "| Block | Parts |", "|---|---|"]
    for bname in [b for c in D.COLUMNS for b in c]:
        r.append("| %s | %d |" % (bname, sum(1 for p in D.PARTS
                                             if p["block"] == bname)))
    r += ["", "## Footprints not in the stock KiCad 8 library", "",
          "These need a project or EasyEDA footprint before layout:", ""]
    r += ["- `%s`" % fp for fp in custom_fp] or ["- none"]
    r += ["", "## Nets", ""]
    for net in sorted(netpins):
        r.append("- `%s` (%d): %s" % (net, len(netpins[net]),
                                      ", ".join(netpins[net])))
    with open(os.path.join(HERE, "cch01-design-report.md"), "w",
              encoding="utf-8", newline="\n") as f:
        f.write("\n".join(r) + "\n")


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def main():
    placements, blocks = layout()
    missing = [p["ref"] for p in D.PARTS if p["ref"] not in placements]
    if missing:
        raise SystemExit("unplaced parts: %s" % missing)

    prefix = {}
    for p in D.PARTS:
        m = re.match(r"[A-Za-z]+", p["ref"])
        prefix.setdefault(p["lib"], m.group(0) if m else "U")

    used = sorted({p["lib"] for p in D.PARTS})

    sch = ['(kicad_sch (version 20231120) (generator eeschema)',
           '  (uuid %s)' % ROOT,
           '  (paper "A0")',
           '  (title_block',
           '    (title "CCH-01 Cold Chain Monitor - rev B")',
           '    (date "2026-12-06")',
           '    (rev "B")',
           '    (company "CCH-01 project")',
           '    (comment 1 "Generated from hardware/cch01_design.py; do not hand-edit.")',
           '    (comment 2 "Pin-to-net evidence: hardware/cch01-connections.md.")',
           '  )',
           '  (lib_symbols']
    for name in used:
        sch.append(emit_lib_symbol(name, D.SYMBOLS[name], prefix.get(name, "U")))
    sch.append('  )')

    for bname, (x, y, w, h) in blocks.items():
        sch.append('  (rectangle (start %.4f %.4f) (end %.4f %.4f) '
                   '(stroke (width 0.254) (type default)) (fill (type none)) (uuid %s))'
                   % (x, y - 4, x + w, y + h - 4, U()))
        sch.append('  (text %s (exclude_from_sim no) (at %.4f %.4f 0) '
                   '(effects (font (size 2.54 2.54) bold) (justify left bottom)) (uuid %s))'
                   % (q(D.BLOCK_TITLES.get(bname, bname)), x + 2, y, U()))

    for part in D.PARTS:
        cx, cy = placements[part["ref"]]
        cx, cy = snap(cx), snap(cy)
        g = geom(D.SYMBOLS[part["lib"]])
        sch.append(emit_placed(part, cx, cy, g))
        sch.extend(emit_net(part, cx, cy, g))

    sch.append('  (sheet_instances (path "/" (page "1")))')
    sch.append(')')
    with open(os.path.join(HERE, "cch01.kicad_sch"), "w", encoding="utf-8",
              newline="\n") as f:
        f.write("\n".join(sch) + "\n")

    lib = ['(kicad_symbol_lib (version 20231120) (generator kicad_symbol_editor)']
    for name in used:
        lib.append(emit_lib_symbol(name, D.SYMBOLS[name],
                                   prefix.get(name, "U")).replace(
            '(symbol "cch01:', '(symbol "'))
    lib.append(')')
    with open(os.path.join(HERE, "cch01.kicad_sym"), "w", encoding="utf-8",
              newline="\n") as f:
        f.write("\n".join(lib) + "\n")

    with open(os.path.join(HERE, "sym-lib-table"), "w", encoding="utf-8",
              newline="\n") as f:
        f.write('(sym_lib_table\n'
                '  (lib (name "cch01")(type "KiCad")'
                '(uri "${KIPRJMOD}/cch01.kicad_sym")(options "")'
                '(descr "CCH-01 generated symbols"))\n'
                ')\n')

    write_reports(placements, blocks)
    print("wrote cch01.kicad_sch, cch01.kicad_sym, sym-lib-table, BOM, "
          "connections, design report")


if __name__ == "__main__":
    main()

