"""Simple script to convert a Tanzil-style XML into a JSON list for MVP.
Place the Tanzil XML file as data/tanzil.xml then run this script.

This script is illustrative and may require adjustments depending on the XML schema.
"""
import xml.etree.ElementTree as ET
from pathlib import Path
import json

INPUT = Path('./data/tanzil.xml')
OUT = Path('./app/data/tanzil.json')

def parse():
    if not INPUT.exists():
        print("Input Tanzil XML not found at data/tanzil.xml. Skipping.")
        return
    tree = ET.parse(INPUT)
    root = tree.getroot()
    out = []
    # Generic parsing: look for sura/aya elements (may need adjusting)
    for sura in root.findall('.//sura'):
        s_num = sura.get('index') or sura.get('number') or sura.get('id')
        try:
            s_num = int(s_num)
        except:
            continue
        for aya in sura.findall('.//aya'):
            a_num = aya.get('index') or aya.get('number') or aya.get('id')
            try:
                a_num = int(a_num)
            except:
                continue
            text = aya.text or ''
            out.append({'surah': s_num, 'ayah': a_num, 'text': text.strip()})
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(out, ensure_ascii=False, indent=2), encoding='utf8')
    print(f"Wrote {len(out)} verses to {OUT}")

if __name__ == '__main__':
    parse()
