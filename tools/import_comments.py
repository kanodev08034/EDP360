"""Turn the CSV exported from the lineage assistant's Comments page into comment files.
Usage: python3 tools/import_comments.py comments.csv
Each row becomes governance/comments/cmt.<date>-<n>.yaml, pinned to an object ID. Rows whose object
cannot be found are listed and skipped — the steward fixes the name, then imports again."""
import csv, os, re, sys, yaml
from validate import load_all, ROOT
O = load_all()
TYPES = {"Entity": "entity", "Reference list": "value-set", "Domain": "domain", "System of Record": "sor-type", "Question": "question",
         "Complex asset": "complex-asset", "Primary asset": "primary-asset", "Bridge": "bridge"}
KIND = {"Question": "question", "Correction": "correction", "Proposal": "proposal", "Data quality in a source": "data-quality"}
idx = {}
for i, (t, d, o, p) in O.items(): idx.setdefault((t, o["name"].lower()), []).append(i)

def target(otype, name):
    if otype == "Field":
        ent, _, field = name.partition(".")
        hit = idx.get(("entity", ent.lower()))
        return f"{hit[0]}#{field}" if hit else None
    hit = idx.get((TYPES.get(otype, ""), name.lower()))
    if not hit and otype == "Primary asset": hit = idx.get(("bridge", name.lower()))
    return hit[0] if hit and len(hit) == 1 else None

def main(path):
    folder = os.path.join(ROOT, "governance/comments"); os.makedirs(folder, exist_ok=True)
    have = {f for f in os.listdir(folder)}; made = skipped = 0
    for row in csv.DictReader(open(path, encoding="utf-8-sig")):
        t = target(row["Object type"], row["Object"])
        if not t: print(f"skipped — no object '{row['Object']}' of type {row['Object type']}"); skipped += 1; continue
        n = 1; day = row["Date"][:10]
        while f"cmt.{day}-{n}.yaml" in have: n += 1
        cid = f"cmt.{day}-{n}"; have.add(cid + ".yaml")
        yaml.safe_dump({"id": cid, "type": "comment", "target": t, "release": row.get("Baseline") or "V1 Baseline", "kind": KIND.get(row["Type of comment"], "question"),
                        "status": re.sub(r"\s+", "-", (row.get("Status") or "new").strip().lower()), "from_role": row.get("From") or "",
                        "created": row["Date"], "page": row.get("Page", ""), "text": row["Comment"]},
                       open(os.path.join(folder, cid + ".yaml"), "w"), sort_keys=False, allow_unicode=True)
        made += 1
    print(f"{made} comments imported · {skipped} skipped")

if __name__ == "__main__": main(sys.argv[1])
