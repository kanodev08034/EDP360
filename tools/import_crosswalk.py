"""Bring a filled crosswalk sheet back as a crosswalk file (RD6: one target per source code, per version).
Usage: python3 tools/import_crosswalk.py <sheet.csv> vs.evse-status bind.mobility.ev-charging <version>"""
import csv, os, sys, yaml
from validate import ROOT
sheet, vs, src, ver = sys.argv[1:5]
entries = [{"source_code": r["source_code"].strip(), "source_label": r["source_label"].strip() or None, "target": r["target"].strip(),
            "valid_from": r["valid_from"].strip() or None, "valid_to": None if r["valid_to"].startswith("#") else (r["valid_to"].strip() or None)}
           for r in csv.DictReader(open(sheet, encoding="utf-8-sig")) if r["source_code"].strip()]
os.makedirs(os.path.join(ROOT, "objects/crosswalks"), exist_ok=True)
xid = f"xw.{vs.split('.',1)[1]}.{src.split('.',1)[-1]}"
yaml.safe_dump({"id": xid, "type": "crosswalk", "name": f"{vs} ← {src}", "status": "draft", "release": "next",
                "owners": {"meaning_owner": None, "steward": "role.register-steward"}, "value_set": vs, "source": src, "version": ver, "entries": entries},
               open(os.path.join(ROOT, f"objects/crosswalks/{xid}.yaml"), "w"), sort_keys=False, allow_unicode=True)
print(f"{xid}: {len(entries)} entries — run tools/validate.py")
