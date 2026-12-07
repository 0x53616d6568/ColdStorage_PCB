"""Build cch01-kicad-import.zip — the EasyEDA Pro import package.

EasyEDA Pro imports KiCad projects from a *zip archive* (not a folder). This script packs the
generated KiCad 8 project into the `cch01/...` layout the importer expects, then verifies the
archive is self-contained by extracting it into a clean directory and re-exporting the netlist
with `kicad-cli`.

Usage:
    python make_import_zip.py            # build, then verify if kicad-cli is available

Expect the verification to report 184 components and 105 named nets.
"""

from __future__ import annotations

import os
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
PROJECT = "cch01"
ZIP_OUT = os.path.join(HERE, "cch01-kicad-import.zip")

# Everything the importer needs. Paths inside the project use ${KIPRJMOD}, so this set is complete.
FILES = [
    "cch01.kicad_pro",
    "cch01.kicad_sch",
    "cch01.kicad_sym",
    "sym-lib-table",
]

KICAD_CLI_CANDIDATES = [
    r"D:\Program Files\KiCad\8.0\bin\kicad-cli.exe",
    r"C:\Program Files\KiCad\8.0\bin\kicad-cli.exe",
    "kicad-cli",
]

EXPECTED_COMPONENTS = 184
EXPECTED_NAMED_NETS = 105


def find_kicad_cli() -> str | None:
    for cand in KICAD_CLI_CANDIDATES:
        if os.path.isabs(cand):
            if os.path.exists(cand):
                return cand
        else:
            found = shutil.which(cand)
            if found:
                return found
    return None


def build() -> None:
    missing = [f for f in FILES if not os.path.exists(os.path.join(HERE, f))]
    if missing:
        raise SystemExit(
            "missing generated file(s): "
            + ", ".join(missing)
            + "\nRun `python generate_schematic.py` first."
        )

    if os.path.exists(ZIP_OUT):
        os.remove(ZIP_OUT)

    with zipfile.ZipFile(ZIP_OUT, "w", zipfile.ZIP_DEFLATED) as z:
        for name in FILES:
            z.write(os.path.join(HERE, name), arcname=f"{PROJECT}/{name}")

    print(f"wrote {ZIP_OUT} ({os.path.getsize(ZIP_OUT)} bytes)")
    for name in FILES:
        print(f"  {PROJECT}/{name}")


def verify() -> bool:
    kicad = find_kicad_cli()
    if kicad is None:
        print("kicad-cli not found; skipping self-containment check")
        return True

    with tempfile.TemporaryDirectory(prefix="cch01_import_") as tmp:
        with zipfile.ZipFile(ZIP_OUT) as z:
            z.extractall(tmp)

        sch = os.path.join(tmp, PROJECT, "cch01.kicad_sch")
        net = os.path.join(tmp, "check.net")
        result = subprocess.run(
            [kicad, "sch", "export", "netlist", "--format", "kicadsexpr", "-o", net, sch],
            capture_output=True,
            text=True,
        )
        if result.returncode != 0:
            print("netlist export FAILED")
            print((result.stderr or result.stdout).strip()[:2000])
            return False

        text = open(net, encoding="utf-8").read()

    components = len(re.findall(r'\(comp \(ref "([^"]+)"\)', text))
    nets = re.findall(r'\(net \(code "\d+"\) \(name "([^"]+)"\)', text)
    named = [n for n in nets if not n.startswith("unconnected-")]

    ok = components == EXPECTED_COMPONENTS and len(named) == EXPECTED_NAMED_NETS
    print(
        f"verify: components={components} (expect {EXPECTED_COMPONENTS}), "
        f"named nets={len(named)} (expect {EXPECTED_NAMED_NETS}) "
        f"-> {'OK' if ok else 'MISMATCH'}"
    )
    return ok


def main() -> int:
    build()
    return 0 if verify() else 1


if __name__ == "__main__":
    sys.exit(main())
