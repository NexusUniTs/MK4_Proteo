#!/usr/bin/env python3

import re
import sys
from pathlib import Path

source = Path(sys.argv[1])
destination = Path(sys.argv[2])

text = source.read_text(encoding="utf-8-sig")

text, count = re.subn(
    r'filename="\.\./meshes/([^"]+)"',
    r'filename="package://proteo_description/meshes/\1"',
    text
)

if count == 0:
    raise RuntimeError("Nessun percorso mesh originale trovato nell'URDF.")

if "../meshes/" in text:
    raise RuntimeError("Sono rimasti percorsi mesh relativi non convertiti.")

destination.parent.mkdir(parents=True, exist_ok=True)
destination.write_text(text, encoding="utf-8")

print(f"URDF ROS generato: {destination}")
print(f"Percorsi mesh convertiti: {count}")
