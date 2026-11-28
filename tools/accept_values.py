"""Apply a ruling to proposed values: they lose the 'proposed' flag and become valid from the ruling's date.
Usage: python3 tools/accept_values.py rul.<id> vs.opportunity-stage [vs.…]      (or 'all' for every list)
Only values still marked proposed are touched; values a ruling declined should be deleted from the file before this runs."""
import os, sys, yaml
from validate import load_all, ROOT
O = load_all(); rul = sys.argv[1]
if rul not in O or O[rul][0] != "ruling": raise SystemExit(f"{rul} is not a ruling")
date = O[rul][2]["decided_on"]
targets = [i for i, (t, d, o, p) in O.items() if t == "value-set"] if sys.argv[2:] == ["all"] else sys.argv[2:]
n = 0
for i in targets:
    t, d, o, p = O[i]
    for dim in o["dimensions"]:
        for v in dim["values"]:
            if v.pop("proposed", None):
                v["valid_from"] = date; n += 1
    yaml.safe_dump(o, open(os.path.join(ROOT, p), "w"), sort_keys=False, allow_unicode=True, width=120)
print(f"{n} values accepted under {rul}, valid from {date}")
