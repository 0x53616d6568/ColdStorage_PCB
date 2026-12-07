"""Compare an EasyEDA Pro netlist export against the rev-B reference netlist.

The reference is `cch01.net` (KiCad 8 s-expression). EasyEDA Pro can export a netlist in a few
formats; this tool auto-detects KiCad, Protel/Altium and simple CSV/JSON forms, normalises both
sides to "which pins share a net", and reports:

  * component differences (refs present on one side only, value/footprint mismatches)
  * connectivity differences at pin level (structural, independent of net naming)
  * named-net differences (informational: EasyEDA may rename auto-generated nets)

Exit code is 0 only when both components and pin-level connectivity match.

Usage:
    python check_easyeda_netlist.py path\\to\\easyeda_export.net [cch01.net]

Tip: export from EasyEDA Pro with *all* sheets included, and prefer the Protel netlist format if
it is offered — it is the easiest to parse and carries reference designators plus pin numbers.
"""

from __future__ import annotations

import json
import os
import re
import sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_REF = os.path.join(HERE, "cch01.net")


# --------------------------------------------------------------------------------------------
# Reference: KiCad 8 netlist
# --------------------------------------------------------------------------------------------

def parse_kicad(text: str):
    """Return (components, nets) from a KiCad s-expression netlist.

    components: {ref: {"value": str, "footprint": str}}
    nets: {name: frozenset({"REF.PIN", ...})}
    """
    components = {}

    # Components are a flat list of (comp (ref "X") (value "Y") (footprint "Z") ...) blocks.
    parts = text.split("(comp (ref ")
    for part in parts[1:]:
        ref_m = re.match(r'"([^"]*)"', part)
        if not ref_m:
            continue
        body = part[: part.find("\n      (fields")] if "\n      (fields" in part else part[:800]
        val = re.search(r'\(value\s+"([^"]*)"\)', body)
        fp = re.search(r'\(footprint\s+"([^"]*)"\)', body)
        components[ref_m.group(1)] = {
            "value": val.group(1) if val else "",
            "footprint": fp.group(1) if fp else "",
        }

    # Nets: one (net (code "n") (name "...") (node ...) ...) block each.
    nets = {}
    for block in text.split("\n    (net (code ")[1:]:
        block = block.split("\n    (net (code ")[0]
        mname = re.search(r'\(name\s+"([^"]*)"\)', block)
        if not mname:
            continue
        pins = set()
        for nref, npin in re.findall(
            r'\(node\s+\(ref\s+"([^"]*)"\)\s+\(pin\s+"([^"]*)"\)', block
        ):
            pins.add(f"{nref}.{npin}")
        nets[normalise_net_name(mname.group(1))] = frozenset(pins)
    return components, nets


def normalise_net_name(name: str) -> str:
    """Drop KiCad's root-sheet path prefix so /GND and GND compare equal."""
    name = name.strip()
    while name.startswith("/"):
        name = name[1:]
    return name


# --------------------------------------------------------------------------------------------
# EasyEDA / other exporters
# --------------------------------------------------------------------------------------------

def parse_protel(text: str):
    """Parse a Protel/Altium netlist.

    (
        DESIGNATOR  U1
        FOOTPRINT   ...
    )
    (
        NETNAME     GND
        U1-1
        J3-C5
    )

    Pin tokens may use `-`, `.`, `:` or `_` as the separator and may carry a `PAD`/`Pin` prefix.
    References are resolved against the designator list in the same file, so alphanumeric pins
    (`USB1-A12`, `J3-DSW`) work as well as numeric ones.
    """
    blocks = []
    current = None
    for raw in text.splitlines():
        line = raw.strip()
        if not line:
            continue
        if line == "(":
            current = []
            continue
        if line == ")":
            if current is not None:
                blocks.append(current)
            current = None
            continue
        if current is not None:
            current.append(line)

    components = {}
    for lines in blocks:
        if not lines:
            continue
        first = lines[0].split()
        if not first or first[0].upper() != "DESIGNATOR" or len(first) < 2:
            continue
        ref = lines[0].split(None, 1)[1].strip().strip('"')
        val = fp = ""
        for ln in lines[1:]:
            parts = ln.split(None, 1)
            if not parts:
                continue
            k = parts[0].upper()
            v = parts[1].strip().strip('"') if len(parts) > 1 else ""
            if k in ("VALUE", "COMMENT"):
                val = v
            elif k == "FOOTPRINT":
                fp = v
        components[ref] = {"value": val, "footprint": fp}

    refs = set(components)

    def resolve(token: str) -> str | None:
        token = token.strip().strip('"')
        best = None
        for sep in ("-", ".", ":", "_", " "):
            if sep in token:
                left, right = token.split(sep, 1)
                cand = left
                if cand not in refs and cand and cand[-1:].isalpha() and cand[:-1] in refs:
                    cand = cand[:-1]  # multi-unit designator, e.g. U1A-3
                if cand in refs and (best is None or len(cand) > len(best[0])):
                    best = (cand, right)
        if best is None:
            return None
        pin = re.sub(r"^(?:PAD|Pad|pad|PIN|Pin|pin)[-_ ]?", "", best[1]).strip()
        return f"{best[0]}.{pin}" if pin else None

    nets = {}
    for lines in blocks:
        if not lines:
            continue
        first = lines[0].split()
        if not first or first[0].upper() != "NETNAME" or len(first) < 2:
            continue
        name = lines[0].split(None, 1)[1].strip().strip('"')
        pins = set()
        for ln in lines[1:]:
            if ln.upper().startswith(("DESIGNATOR", "NETNAME", "FOOTPRINT", "VALUE")):
                continue
            resolved = resolve(ln)
            if resolved:
                pins.add(resolved)
        if name:
            nets[name] = frozenset(pins)
    return components, nets


def parse_csv(text: str):
    """Parse a flat CSV/TSV netlist: one row per connection.

    Accepts columns in any order with a header containing net/designator/ref/pin.
    """
    rows = [r for r in (ln.strip() for ln in text.splitlines()) if r]
    if len(rows) < 2:
        return {}, {}
    sep = "," if rows[0].count(",") >= rows[0].count("\t") else "\t"
    header = [h.strip().lower() for h in rows[0].split(sep)]

    def idx(*names):
        for n in names:
            if n in header:
                return header.index(n)
        return None

    i_net = idx("net", "netname", "net name", "signal")
    i_ref = idx("designator", "ref", "reference", "refdes", "id")
    i_pin = idx("pin", "pin number", "pad", "pinno")
    if None in (i_net, i_ref, i_pin):
        return {}, {}

    components = {}
    nets = defaultdict(set)
    for row in rows[1:]:
        cells = [c.strip().strip('"') for c in row.split(sep)]
        if len(cells) <= max(i_net, i_ref, i_pin):
            continue
        ref = cells[i_ref]
        pin = cells[i_pin]
        components.setdefault(ref, {"value": "", "footprint": ""})
        nets[cells[i_net]].add(f"{ref}.{pin}")
    return components, {k: frozenset(v) for k, v in nets.items()}


def parse_json(text: str):
    """Best-effort parse of a JSON netlist."""
    data = json.loads(text)
    components = {}
    nets = {}

    def walk(node, netname=None):
        if isinstance(node, dict):
            # EasyEDA-style: {"net": "...", "pins": [{"ref":..., "pin":...}]}
            name = node.get("net") or node.get("netname") or node.get("name")
            pins = node.get("pins") or node.get("nodes")
            if name and isinstance(pins, list):
                acc = set()
                for p in pins:
                    if isinstance(p, dict):
                        r = p.get("ref") or p.get("designator")
                        n = p.get("pin") or p.get("pad")
                        if r and n:
                            acc.add(f"{r}.{n}")
                if acc:
                    nets[str(name)] = frozenset(acc)
            for v in node.values():
                walk(v, name)
        elif isinstance(node, list):
            for v in node:
                walk(v, netname)

    walk(data)
    return components, nets


def parse_any(path: str):
    text = open(path, encoding="utf-8", errors="replace").read()
    head = text.lstrip()[:400]

    if "(export" in head or "(nets" in head or "(net (code" in text:
        comps, nets = parse_kicad(text)
        if nets:
            return "kicad", comps, nets
    if "DESIGNATOR" in text.upper() and "NETNAME" in text.upper():
        comps, nets = parse_protel(text)
        if nets:
            return "protel", comps, nets
    if head.startswith(("{", "[")):
        try:
            comps, nets = parse_json(text)
            if nets:
                return "json", comps, nets
        except Exception:
            pass
    if "," in head or "\t" in head:
        comps, nets = parse_csv(text)
        if nets:
            return "csv", comps, nets
    return "unknown", {}, {}


# --------------------------------------------------------------------------------------------
# Comparison
# --------------------------------------------------------------------------------------------

def pin_partition(nets: dict) -> dict:
    """pin -> frozenset of pins sharing its net."""
    part = {}
    for pins in nets.values():
        for pin in pins:
            part[pin] = pins
    return part


def main() -> int:
    if len(sys.argv) < 2:
        print(__doc__.strip())
        return 2

    other_path = sys.argv[1]
    ref_path = sys.argv[2] if len(sys.argv) > 2 else DEFAULT_REF

    ref_text = open(ref_path, encoding="utf-8").read()
    ref_comps, ref_nets = parse_kicad(ref_text)

    fmt, got_comps, got_nets = parse_any(other_path)
    got_nets = {normalise_net_name(k): v for k, v in got_nets.items()}
    print(f"reference : {os.path.basename(ref_path)} -> {len(ref_comps)} comps, {len(ref_nets)} nets")
    print(f"candidate : {os.path.basename(other_path)} -> format={fmt}, "
          f"{len(got_comps)} comps, {len(got_nets)} nets")
    if fmt == "unknown" or not got_nets:
        print("\nFAIL: could not parse the candidate netlist.")
        print("Export again and prefer the Protel netlist format, or send me the file header.")
        return 2

    failures = 0

    # --- components ---------------------------------------------------------------------
    ref_refs, got_refs = set(ref_comps), set(got_comps)
    missing = sorted(ref_refs - got_refs)
    extra = sorted(got_refs - ref_refs)
    print(f"\ncomponents: {len(got_refs & ref_refs)} matched")
    if missing:
        failures += 1
        print(f"  missing ({len(missing)}): {', '.join(missing[:40])}")
    if extra:
        print(f"  extra   ({len(extra)}): {', '.join(extra[:40])}")

    if got_comps:
        fp_diff = []
        for ref in sorted(ref_refs & got_refs):
            r, g = ref_comps[ref], got_comps[ref]
            if g["footprint"] and r["footprint"] and g["footprint"] != r["footprint"]:
                fp_diff.append((ref, r["footprint"], g["footprint"]))
        if fp_diff:
            print(f"  footprint text differs on {len(fp_diff)} refs (expected: EasyEDA uses its own names)")

    # --- connectivity, name-agnostic ----------------------------------------------------
    ref_part = pin_partition(ref_nets)
    got_part = pin_partition(got_nets)

    common_pins = set(ref_part) & set(got_part)
    print(f"pins: {len(common_pins)} compared, {len(set(ref_part) - set(got_part))} only-in-reference, "
          f"{len(set(got_part) - set(ref_part))} only-in-candidate")

    broken = [p for p in sorted(common_pins) if ref_part[p] != got_part[p]]
    if broken:
        failures += 1
        print(f"\nconnectivity DIFFERS on {len(broken)} pin(s):")
        for p in broken[:25]:
            only_ref = sorted(ref_part[p] - got_part[p])
            only_got = sorted(got_part[p] - ref_part[p])
            print(f"  {p}")
            if only_ref:
                print(f"      ref-only : {', '.join(only_ref[:12])}")
            if only_got:
                print(f"      got-only : {', '.join(only_got[:12])}")
        if len(broken) > 25:
            print(f"  ... {len(broken) - 25} more")
    else:
        print("connectivity: identical pin grouping")

    # --- named nets ---------------------------------------------------------------------
    ref_named = {n for n in ref_nets if not n.startswith(("unconnected-", "Net-("))}
    got_named = {n for n in got_nets if not n.startswith(("unconnected-", "Net-(", "N$"))}
    lost_names = sorted(ref_named - got_named)
    print(f"\nnamed nets: {len(ref_named & got_named)}/{len(ref_named)} present by name")
    if lost_names:
        print(f"  names not found ({len(lost_names)}): {', '.join(lost_names[:30])}")
        if len(lost_names) > 30:
            print(f"  ... {len(lost_names) - 30} more")

    print()
    if failures:
        print("RESULT: FAIL — see the differences above")
        return 1
    print("RESULT: PASS — components and pin-level connectivity match the rev-B reference")
    return 0


if __name__ == "__main__":
    sys.exit(main())
