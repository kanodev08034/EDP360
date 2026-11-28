"""Which quality checks guard an entity, a field or a reference list — written in rules or derived from the model.
Usage: python3 tools/checks.py ent.evse#status      python3 tools/checks.py ent.charging-session      (run tools/export.py first)"""
import json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
Q = json.load(open(os.path.join(ROOT, "build/quality-checks.json")))["checks"]
want = sys.argv[1]; ent, _, fld = want.partition("#")
def hits(t):
    e, _, f = t.partition("#")
    if e != ent: return False
    if not fld: return True
    return bool(f) and (fld in re.split(r"\s*[/+]\s*", f) or f == fld)
rows = [c for c in Q if any(hits(t) for t in c["targets"])]
order = {"block": 0, "quarantine": 1, "warn": 2}
for c in sorted(rows, key=lambda c: (order.get(c["severity"], 3), c["kind"])):
    tag = "" if c["origin"] == "written" else f"  [{c['origin']}]"
    print(f"{c['severity']:<10} {c['kind']:<14} {c['id']:<52} {c['text']}{tag}")
print(f"{len(rows)} checks")
if fld:
    whole = sum(1 for c in Q if any(t == ent for t in c["targets"]))
    if whole: print(f"and {whole} more on {ent} as a whole: python3 tools/checks.py {ent}")
