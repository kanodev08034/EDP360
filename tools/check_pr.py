"""Merge gate for a change to the model. Run in CI on every pull request.
Usage: python3 tools/check_pr.py --changed <files...> --body <pull-request text file>
Blocks when:
  1. a file of a type marked 'master: catalogue' in types.yaml is edited without 'Synced-from: catalogue' (none today: every type is mastered here);
  2. an object enters status baseline or canonical without 'Ruling: rul.<id>' naming an existing ruling;
  3. the model does not validate.
Prints the meaning owners whose review the change needs."""
import os, re, subprocess, sys, yaml
from validate import load_all, ROOT, T
args = sys.argv[1:]
changed = args[args.index("--changed") + 1: args.index("--body")] if "--body" in args else args[args.index("--changed") + 1:]
body = open(args[args.index("--body") + 1]).read() if "--body" in args else ""
O = load_all(); fail = []
cat = [d["folder"] for d in T["types"].values() if d["master"] == "catalogue"]
for f in changed:
    if any(f.startswith(c) for c in cat) and "Synced-from: catalogue" not in body:
        fail.append(f"{f}: mastered in the catalogue (B5a) — change it there; this copy is synced")
rulings = set(re.findall(r"Ruling:\s*(rul\.[\w.\-]+)", body))
for f in changed:
    if f.startswith("objects/") and os.path.exists(os.path.join(ROOT, f)):
        ow = (yaml.safe_load(open(os.path.join(ROOT, f))) or {}).get("owners", {})
        for r in [ow.get("meaning_owner"), ow.get("steward"), *ow.get("consulted", [])]:
            if r and r not in O: fail.append(f"{f}: owner {r} is not in the role list")
for f in changed:
    p = os.path.join(ROOT, f)
    if f.startswith("objects/") and os.path.exists(p):
        o = yaml.safe_load(open(p))
        if o.get("status") in ("baseline", "canonical") and not any(r in O for r in rulings):
            old = subprocess.run(["git", "show", f"HEAD~1:{f}"], cwd=ROOT, capture_output=True, text=True)
            was = yaml.safe_load(old.stdout).get("status") if old.returncode == 0 and old.stdout else None
            if was != o["status"]:
                fail.append(f"{f}: status set to {o['status']} without a ruling — only GC or the Design Authority sets it")
# RD2 — a code is never deleted or reused: a retired value keeps its line and gets a valid_to date.
# A proposed value was never valid, so withdrawing it before a ruling accepts it is not a deletion.
# A renamed dimension is not a deletion either: one that disappears while a new dimension holds all its codes.
for f in changed:
    if f.startswith("objects/value-sets/") and os.path.exists(os.path.join(ROOT, f)):
        old = subprocess.run(["git", "show", f"HEAD~1:{f}"], cwd=ROOT, capture_output=True, text=True)
        if old.returncode or not old.stdout: continue
        dims = lambda o, all=True: {d["name"]: {v["code"] for v in d["values"] if all or not v.get("proposed")} for d in o.get("dimensions", [])}
        was, now = dims(yaml.safe_load(old.stdout), all=False), dims(yaml.safe_load(open(os.path.join(ROOT, f))))
        for dname, cs in sorted(was.items()):
            if dname not in now:
                new = [n for n in now if n not in was and cs <= now[n]]
                if len(new) == 1: print(f"{f}: dimension '{dname}' renamed '{new[0]}', every code kept"); continue
            for c in sorted(cs - now.get(dname, set())): fail.append(f"{f}: code {c} removed from '{dname}' — RD2: set valid_to instead")

def who(f):
    ow = (yaml.safe_load(open(os.path.join(ROOT, f))) or {}).get("owners", {})
    r = ow.get("meaning_owner")
    if not r: return "— no meaning owner —"
    return O[r][2]["name"] + (f" ({ow['business_line']})" if ow.get("business_line") else "") if r in O else r
owners = sorted({who(f) for f in changed if f.startswith("objects/") and os.path.exists(os.path.join(ROOT, f))})
print("review needed from:", "; ".join(owners) or "—")
v = subprocess.run([sys.executable, os.path.join(ROOT, "tools/validate.py")], capture_output=True, text=True)
print(v.stdout.strip())
if v.returncode: fail.append("the model does not validate")
for x in fail: print("BLOCK", x)
sys.exit(1 if fail else 0)
