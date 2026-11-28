"""Build the agentic lineage of a use case in one instance: use case → journeys → domains → tools → asset or entity → System of Record.
Usage: python3 tools/agentic.py uc.sparky-sales [inst.mobility] [--standalone]
Writes build/agentic/<use case>.<instance>.json and .html. Nothing in the page is typed in: every line comes from the model files."""
import json, os, re, sys, yaml
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T = yaml.safe_load(open(os.path.join(ROOT, "types.yaml")))

def load():
    objs = {}
    for t, d in T["types"].items():
        folder = os.path.join(ROOT, d["folder"])
        for f in sorted(os.listdir(folder)) if os.path.isdir(folder) else []:
            if f.endswith(".yaml"):
                o = yaml.safe_load(open(os.path.join(folder, f))); objs[o["id"]] = o
    return objs

ZONE = {"certified": "cert", "master": "master", "content": "content", "outside": "outside"}
CLASS = {"master": "Master entity", "reference": "Reference entity", "document": "Document entity", "event": "Event entity"}
slug = lambda s: re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")
short = lambda i: i.split(".", 1)[1]

def build(uc_id, inst_id=None):
    O = load(); uc = O[uc_id]; inst_id = inst_id or uc["first_instance"]; inst = O[inst_id]
    group_level = set(T.get("group_level_sor", []))
    binds = {(o["instance"], o["sor_type"]): o for o in O.values() if o["type"] == "binding"}
    ready = {o["tool"]: o for o in O.values() if o["type"] == "readiness" and o["instance"] == inst_id}
    sysname = lambda s: O[s]["name"] if s in O else s
    sorname = lambda s: O[s]["name"] if s in O else s
    SYS, NODES = {}, {}

    def add_sys(key, name, role=None, label=None, cls=None):
        x = SYS.setdefault(key, {"name": name, "roles": [], "labels": [], **({"cls": cls} if cls else {})})
        if role and role not in x["roles"]: x["roles"].append(role)
        if label and label not in x["labels"]: x["labels"].append(label)
        return key

    def systems_for(sor):
        b = binds.get(("inst.group" if sor in group_level else inst_id, sor))
        role = sorname(sor).lower()
        if not b: return [add_sys("none:" + short(sor), sorname(sor), role, "not bound")]
        c, t = b["current"], b["target"]
        s = c.get("system") or t.get("system")
        if s: return [add_sys(s, sysname(s), role, c.get("label") or "discovery")]
        cand = b.get("candidates") or []
        if len(cand) == 1: return [add_sys(cand[0], sysname(cand[0]), role, "candidate")]
        if cand: return [add_sys("cand:" + short(sor), " or ".join(sysname(x) for x in cand), role, "candidates")]
        return [add_sys("none:" + short(sor), sorname(sor), role, "no system named")]

    def node_for(t):
        tc = (t.get("touches") or [{"label": t["name"], "mode": "read"}])[0]
        if tc.get("object"):
            key = tc["object"]; o = O.get(key, {})
            ty = o.get("type")
            if ty == "entity": kind, ent = CLASS.get(o.get("class"), "Entity"), o["name"]
            elif ty == "complex-asset": kind, ent = "Complex asset · " + (O.get(o.get("asset_360"), {}).get("name") or "Core360"), ", ".join(O[x]["name"] for x in o.get("reads", []) if x in O and O[x]["type"] == "primary-asset") or "—"
            elif ty == "asset-360": kind, ent = "360 asset · Core360", "Built from its Primary Assets"
            elif ty == "primary-asset": kind, ent = "Primary asset", o["name"]
            else: kind, ent = "—", "—"
            name = o.get("name", key)
        else:
            key = "label:" + slug(tc["label"]); name = tc["label"]; kind = {"outside": "Outside · cited", "content": "Edenred content"}.get(t["zone"], "—"); ent = "—"
        if t["zone"] == "outside": kind = "Outside · " + kind if not kind.startswith("Outside") else kind
        n = NODES.setdefault(key, {"name": name, "k": kind, "ent": ent, "sor": [], "sys": []})
        for s in t.get("sor_types", []):
            if sorname(s) not in n["sor"]: n["sor"].append(sorname(s))
            for x in systems_for(s):
                if x not in n["sys"]: n["sys"].append(x)
        if not t.get("sor_types") and t.get("outside_source"):
            x = add_sys("out:" + slug(t["outside_source"]), t["outside_source"].replace(" (approved list)", ""), "outside", "approved list")
            if x not in n["sys"]: n["sys"].append(x)
        return key

    used = []
    for j in uc["journeys"]:
        for s in j["steps"] + j.get("also_uses", []):
            if s not in used: used.append(s)
    doms = []
    for s in used:
        if O[s]["domain"] not in doms: doms.append(O[s]["domain"])
    tools = []
    for s in used:
        t = O[s]; r = ready.get(s, {})
        p = [j["id"] for j in uc["journeys"] if s in j["steps"] + j.get("also_uses", [])]
        x = {"id": short(s), "d": O[t["domain"]]["name"].split()[0], "n": t["name"], "t": t["tier"], "p": p, "core": s in uc.get("core_tools", []),
             "z": ZONE[t["zone"]], "node": node_for(t), "ready": r.get("ready_from") or "B", "readiness": bool(r),
             "ask": t.get("ask", ""), "ex": t.get("example", ""), "why": t.get("definition", t["action"]), "rules": t.get("rules", []),
             "notes": r.get("notes", {}), "name_status": t["name_status"], "action": t["action"]}
        if t.get("shortcut") and r.get("shortcut_open"):
            sc = t["shortcut"]
            key = sc.get("system") or ("sc:" + slug(sc.get("label", t["name"])))
            add_sys(key, sysname(sc["system"]) if sc.get("system") else sc.get("label"), None, "shortcut in Lane A")
            x["sc"] = {"sys": key, "txt": sc["text"], "owner": r["shortcut_open"].get("owner"), "end": r["shortcut_open"].get("end_date")}
        if t.get("no_shortcut"): x["no_sc"] = t["no_shortcut"]
        tools.append(x)
    add_sys("sample", "Sample data & context pack", None, "Lane 0 only", "sample")
    for v in SYS.values():
        v["k"] = (", ".join(v.pop("roles")) + " · " if v["roles"] else "") + " / ".join(v.pop("labels"))
    q = uc["assessment"]["questions"]
    data = {
        "meta": {"id": uc_id, "name": uc["name"], "product": uc["experience_product"], "persona": uc["persona"], "intent": uc["intent"],
                 "instance": inst["name"], "instance_id": inst_id, "lane": uc.get("lane"), "core_source": uc.get("core_scope_source"),
                 "frame": uc["assessment"]["frame"], "frame_note": uc["assessment"].get("frame_note"), "runtimes": uc.get("runtimes", {}),
                 "outcome": uc.get("outcome", {}), "stop_criteria": uc.get("stop_criteria", []), "loop_three": uc.get("loop_three"), "evidence": uc.get("evidence", {}),
                 "release": uc["release"], "status": uc["status"]},
        "domains": [{"id": O[d]["name"].split()[0], "name": O[d]["name"].split(" ", 1)[1], "owner": O[O[d]["owners"]["meaning_owner"]]["name"] if O[d]["owners"].get("meaning_owner") in O else "to confirm"} for d in doms],
        "journeys": [{"id": j["id"], "name": j["name"], "sub": j.get("question", ""), "seq": [short(s) for s in j["steps"]]} for j in uc["journeys"]],
        "tools": tools, "nodes": NODES, "sys": SYS,
        "questions": [{"q": x["q"], "theme": x["theme"], "answer": x.get("answer"), "score": x["score"], "practices": x.get("practices", [])} for x in q],
        "gates": {k: {"verdict": v["verdict"], "note": v.get("note", ""), "practices": v.get("practices", [])} for k, v in uc["assessment"]["gates"].items()},
        "lane_rules": T["lane_rules"], "lane_phases": T.get("lane_phases", {}),
        "lane_gates": yaml.safe_load(open(os.path.join(ROOT, "framework", "lane-gates.yaml")))["gates"],
        "gaps": gaps(O, uc, tools, NODES, SYS, ready, inst_id),
    }
    return data

def gaps(O, uc, tools, NODES, SYS, ready, inst_id):
    g = []
    if uc["assessment"]["frame"] == "working": g.append(["The 12 Questions wording", "is not in the model (the toolkit note). The intake is a working frame; the scores are examples."])
    g.append(["Practice tags (P1–P17)", "link questions and gates to the eighteen practices (C51). Where each practice sits is a proposal, not a ruling."])
    ext = [t["n"] for t in tools if not t["core"]]
    if ext: g.append([f"{len(ext)} tools beyond the core scope", f"({uc.get('core_scope_source')}) are proposed additions: " + ", ".join(ext) + "."])
    wk = [t["n"] for t in tools if t["name_status"] == "working"]
    if wk: g.append(["Working tool names", ", ".join(wk) + " — not in the C22 catalogue yet."])
    disc = sorted({v["name"] for k, v in SYS.items() if re.search(r"discovery|candidate|not bound|no system", v["k"])})
    if disc: g.append(["Systems not confirmed", f"in {O[inst_id]['name']}: " + ", ".join(disc) + "."])
    noready = [t["n"] for t in tools if not t["readiness"]]
    if noready: g.append(["No readiness recorded", "for " + ", ".join(noready) + " — treated as ready only in Lane B."])
    bases = {r.get("basis") for r in ready.values()}
    if bases: g.append(["Readiness basis", "; ".join(sorted(b for b in bases if b)) + ". Example answers are illustrations, not data."])
    return g

if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if not args:   # every use case, in its first instance
        for f in sorted(os.listdir(os.path.join(ROOT, "objects", "use-cases"))):
            if f.endswith(".yaml"): os.system(f"{sys.executable} {os.path.abspath(__file__)} {f[:-5]} " + " ".join(a for a in sys.argv[1:] if a.startswith("--")))
        sys.exit(0)
    uc_id = args[0]; inst = args[1] if len(args) > 1 else None
    data = build(uc_id, inst); inst = data["meta"]["instance_id"]
    out = os.path.join(ROOT, "build", "agentic"); os.makedirs(out, exist_ok=True)
    base = os.path.join(out, f"{uc_id}.{inst}")
    json.dump(data, open(base + ".json", "w"), ensure_ascii=False, indent=1)
    tpl = open(os.path.join(ROOT, "tools", "templates", "agentic-lineage.html")).read()
    html = tpl.replace("__TITLE__", data["meta"]["name"] + " Agentic Lineage").replace("/*DATA*/null", json.dumps(data, ensure_ascii=False).replace("</", "<\\/"))
    if "--standalone" in sys.argv: html = '<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover"></head><body>' + html + "</body></html>"
    open(base + ".html", "w").write(html)
    print(f"{base}.html · {len(data['tools'])} tools · {len(data['nodes'])} sources · {len(data['sys'])} systems")
