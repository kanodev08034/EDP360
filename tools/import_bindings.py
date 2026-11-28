"""Bring a filled mapping sheet (build/bindings/<instance>.csv) back into the binding files.
Usage: python3 tools/import_bindings.py build/bindings/inst.mobility.csv
Names are matched to IDs (systems, patterns); an unknown name is reported, never guessed."""
import csv, os, sys, yaml
from validate import load_all, ROOT
O = load_all()
byname = {}
for i, (t, d, o, p) in O.items():
    if t in ("system", "integration-pattern"): byname[(t, o["name"].lower())] = i
def idof(t, name):
    if not name.strip(): return None
    i = byname.get((t, name.strip().lower()))
    if not i: raise SystemExit(f"unknown {t}: '{name}' — add it to objects/ first, or fix the sheet")
    return i
n = 0
for r in csv.DictReader(open(sys.argv[1], encoding="utf-8-sig")):
    t, d, o, p = O[r["binding"]]
    o["current"].update({"system": idof("system", r["current_system"]), "platform_instance": r["current_platform_instance"] or None,
                         "pattern": idof("integration-pattern", r["current_pattern"]), "freshness": r["current_freshness"] or None,
                         "label": r["current_label"] or "discovery", "end_date": r["current_end_date"] or None, "migration_trigger": r["current_migration_trigger"] or None})
    o["target"].update({"system": idof("system", r["target_system"]), "pattern": idof("integration-pattern", r["target_pattern"]),
                        "freshness": r["target_freshness"] or None, "by": r["target_by"] or None, "basis": r["target_basis"] or None})
    o["source"] = "mapping sheet"
    yaml.safe_dump(o, open(os.path.join(ROOT, p), "w"), sort_keys=False, allow_unicode=True, width=120); n += 1
print(f"{n} bindings updated — run tools/validate.py")
