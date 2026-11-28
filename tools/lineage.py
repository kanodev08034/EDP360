"""Trace an object up to the questions it serves and down to the Systems of Record it comes from.
Usage: python3 tools/lineage.py q.qv_top10      python3 tools/lineage.py ent.evse
Lineage is never typed in: it is read from what each object says it reads, builds on or points to."""
import sys
from validate import load_all, refs
O = load_all()
DOWN = {"question": ("complex-asset",), "complex-asset": ("complex-asset", "primary-asset", "bridge", "value-set"),
        "primary-asset": ("entity",), "bridge": ("entity",), "entity": ("sor-type", "domain"), "sor-type": (), "value-set": (), "domain": ()}
def down_of(i):
    t, _, o, _ = O[i]
    if t == "primary-asset": return [x for x in [o.get("entity")] + o.get("built_from", []) if x]
    if t == "entity": return [o["generic_sor"], o["domain"]]
    return [r for r in dict.fromkeys(o.get("reads", []) or refs(o)) if r in O and O[r][0] in DOWN.get(t, ())]
UP = {}
for i in O:
    if O[i][0] in DOWN:
        for r in down_of(i): UP.setdefault(r, []).append(i)
def show(i, nxt, depth=0, seen=None):
    seen = seen or set()
    print("  " * depth + f"{i}  {O[i][2]['name']}")
    if i in seen: return
    seen.add(i)
    for r in nxt(i): show(r, nxt, depth + 1, seen)
i = sys.argv[1]
if i not in O: sys.exit(f"no object {i}")
print("— serves (up) —"); show(i, lambda x: UP.get(x, []))
print("— comes from (down) —"); show(i, down_of)
if O[i][0] == "entity":
    rows = [o for t, d, o, p in O.values() if t == "binding" and i in o.get("entities", [])]
    if rows: print("— played by, per instance —")
    for b in sorted(rows, key=lambda b: b["instance"]):
        c, t = b["current"], b["target"]
        nm = lambda x: O[x][2]["name"] if x in O else "?"
        print(f"  {O[b['instance']][2]['name']}: now {nm(c['system']) if c['system'] else '—'} ({c['label']}"
              f"{', ' + nm(c['pattern']) if c['pattern'] else ''}) → target {nm(t['system']) if t['system'] else '—'}{' via ' + nm(t['pattern']) if t['pattern'] else ''}")
