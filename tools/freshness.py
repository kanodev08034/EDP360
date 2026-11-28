"""What freshness each System of Record must deliver, pulled by the strictest question it feeds (F1 A, rul.v1-baseline).
Usage: python3 tools/freshness.py            prints one line per System-of-Record type and business line."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import validate as V
objs = V.load_all(); by = {}
for i, (t, d, o, p) in objs.items(): by.setdefault(t, {})[i] = (o, p)
pats = {i: o for i, (o, p) in by.get("integration-pattern", {}).items()}
need = {}
for i, (q, p) in by.get("question", {}).items():
    f = q.get("freshness")
    if not f: continue
    bl = objs[q["asset_360"]][2].get("business_line") if q.get("asset_360") in objs else None
    for s in V.question_sources(objs, q):
        c = f["class"] if (f["class"] == "batch" or s in f.get("pace", [])) else "batch"
        cur = need.get((s, bl))
        if not cur or V.CLASS_ORDER[c] < V.CLASS_ORDER[cur[0]]: need[(s, bl)] = (c, i, f["cadence"] if c == f["class"] else "once a day")
for (s, bl), (c, q, cad) in sorted(need.items(), key=lambda kv: (V.CLASS_ORDER[kv[1][0]], kv[0][0])):
    gl = set(V.T.get("group_level_sor", []))
    can = [o["name"] for k, o in pats.items() if c in o["freshness_classes"] and o["target_allowed"] is not False and (k != "pat.internal" or s in gl)]
    print(f"{s:<42} {str(bl):<24} {c:<15} ({cad}; set by {q})  can be met by: {', '.join(can)}")
