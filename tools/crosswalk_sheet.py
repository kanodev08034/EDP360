"""Write a crosswalk sheet for one reference list and one source, for a steward to fill.
Usage: python3 tools/crosswalk_sheet.py vs.evse-status bind.mobility.ev-charging  → build/crosswalks/<list>.<source>.csv
Columns: source_code, source_label, target (a code of the list), valid_from, valid_to. The list's codes are listed below the header as a reminder."""
import csv, os, sys, yaml
from validate import load_all, ROOT
O = load_all(); vs, src = sys.argv[1], sys.argv[2]
o = O[vs][2]
os.makedirs(os.path.join(ROOT, "build/crosswalks"), exist_ok=True)
path = os.path.join(ROOT, f"build/crosswalks/{vs.split('.',1)[1]}.{src.split('.',1)[-1]}.csv")
with open(path, "w", newline="") as fh:
    w = csv.writer(fh); w.writerow(["source_code", "source_label", "target", "valid_from", "valid_to"])
    for d in o["dimensions"]:
        for v in d["values"]: w.writerow(["", "", v["code"], "", f"# {d['name']}: {v['label']['en']}"])
print(path)
