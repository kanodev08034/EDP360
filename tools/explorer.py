"""Build the EDP 360 Explorer (build/explorer.html) from the model.
Usage: python3 tools/explorer.py          (tools/export.py runs it after it writes build/canonical-model.yaml)

The page is tools/templates/explorer.html with one data object in it. Every fact in that object is read from the model:
build/canonical-model.yaml and the object files. Only presentation copy the model does not hold comes from
tools/templates/explorer-copy.json (personas, plain-English descriptions, walk-through narration), and only where its
IDs still exist. In CI the page is stamped with the commit (GITHUB_SHA); locally it is not, so build/ stays reproducible."""
import json, os, re, sys
import yaml
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import validate as V
from business_lines import business_lines

ROOT = V.ROOT
OBJ = V.load_all()
BY = {}
for i, (t, d, o, p) in OBJ.items(): BY.setdefault(t, {})[i] = o
M = yaml.safe_load(open(os.path.join(ROOT, "build/canonical-model.yaml")))
COPY = json.load(open(os.path.join(ROOT, "tools/templates/explorer-copy.json")))
CADENCE = {"real-time": "as it happens", "near-real-time": "within minutes", "batch": "once a day"}
ORDER = V.CLASS_ORDER
BL_SHORT = {"Benefits & Engagement": "B&E", "Mobility": "Mobility"}
KIND = {"Resolved master": "master", "Resolved event": "event", "Resolved document": "document", "Bridge": "bridge",
        "Shared reference list": "reference"}
BRIDGE_KIND = {"source-key": "key", "relationship": "relation", "reference": "reference", "attribute": "attribute"}
BLT = business_lines(OBJ)   # the business lines each object applies to, read from the model
dropped = []          # copy whose IDs no longer exist, reported at the end

def key(i): return i.split(".", 1)[1].replace("-", "_")              # sor.ev-charging -> ev_charging
def name(i): return (OBJ.get(i, (None, None, {}))[2] or {}).get("name", i)
def role_name(r): return name(r) if r else ""
def bl_of(o): return BL_SHORT.get((o.get("owners") or {}).get("business_line"), (o.get("owners") or {}).get("business_line"))
SOR_NAME = {k: t["name"] for k, t in M["generic_systems_of_record"]["types"].items()}

# ---------- meta and release ----------
meta = {k: M["meta"][k] for k in ("version", "date", "status", "owner", "definition", "counts") if k in M["meta"]}
if os.environ.get("GITHUB_SHA"): meta["build"] = "commit " + os.environ["GITHUB_SHA"][:7]
rel = next((o for o in BY.get("release", {}).values() if o.get("name") == meta["version"]), None)
release = {"name": rel["name"], "date": rel["date"], "summary": rel.get("summary", ""), "changes": rel.get("changes", [])} if rel else None

# ---------- entities, roles, bundles, rules ----------
ENT_ID = {o["name"]: i for i, o in BY.get("entity", {}).items()}
rules_by_ent = {}
for i, r in BY.get("rule", {}).items():
    if r.get("rule_family") not in ("domain", "bundle"): continue
    for e in r.get("entities", []):
        rules_by_ent.setdefault(e, []).append({"id": r["name"], "rule": r["rule"], "severity": r.get("severity"), "kind": r.get("kind")})
bundle_of = {e: b for b, o in M["bundles"].items() for e in o.get("entities", [])}
entities = {}
for n, e in M["entities"].items():
    eid = ENT_ID.get(n)
    entities[n] = {"name": n, "bl": BLT.get(eid, []), **{k: e.get(k) for k in ("class", "domain", "generic_sor", "declared_sor", "assets", "business_line", "group", "definition")},
                   "bundle": bundle_of.get(n), "rules": sorted(rules_by_ent.get(eid, []), key=lambda x: x["id"]),
                   "fields": [{"field": f["field"], "desc": f.get("holds", ""), "type": f.get("type", ""), "pii": f.get("pii") or "",
                               "value_sets": f.get("value_sets") or [], "renamed": False, "coded": bool(f.get("value_sets"))} for f in e.get("key_fields", [])],
                   "relations": e.get("relations", [])}
    for k in ("standard", "conformance"):
        if e.get(k): entities[n][k] = e[k]

# products behind each System-of-Record role: framework/products.yaml says who plays what; the bindings say where
def split_product(label):
    p, _, about = label.partition(" — ")
    return p.strip(), about.strip()
bound = {}
for b in BY.get("binding", {}).values():
    inst = OBJ.get(b["instance"], (None, None, {}))[2] or {}
    for side in ("current", "target"):
        s = (b.get(side) or {}).get("system")
        if s: bound.setdefault((key(b["sor_type"]), name(s)), set()).add(BL_SHORT.get(inst.get("business_line"), inst.get("business_line") or "Group"))
roles = {}
for k, t in M["generic_systems_of_record"]["types"].items():
    prods = []
    for label, plays in M["products"]["plays"].items():
        for part in re.split(r"\s+·\s+", str(plays)):
            m = re.match(r"([a-z_]+)\s*(?:\((.*)\))?", part.strip())
            if m and m.group(1) == k:
                p, about = split_product(label)
                bls = bound.get((k, p), set())
                prods.append({"product": p, "about": about, "note": m.group(2) or "",
                              "bl": "Both" if {"B&E", "Mobility"} <= bls else (next(iter(bls)) if len(bls) == 1 else "")})
    roles[k] = {"key": k, "bl": BLT.get("sor." + k.replace("_", "-"), []), "name": t["name"], "group": t.get("group"), "masters": t.get("masters", []), "domains": t.get("domains"), "products": prods}

bundles = {b: {"name": b, "sor_role": o.get("sor_role"), "entities": o.get("entities", []), "why": o.get("why"),
               "rules": [{"id": r["name"], "rule": r["rule"]} for r in BY.get("rule", {}).values() if r["name"] in (o.get("bundle_rules") or [])]}
           for b, o in M["bundles"].items()}
domain_rules = {d: {"entities": o.get("entities", []), "delivered_by": o.get("delivered_by")} for d, o in M["domain_rules"].items()}
DOM_ID = {o["name"]: i for i, o in BY.get("domain", {}).items()}
domains = {d: {**o, "bl": BLT.get(DOM_ID.get(d), [])} for d, o in M["domains"].items()}
mcp = {d: o.get("mcp_server") or {"groups": []} for d, o in domains.items()}

# ---------- reference lists ----------
value_sets, tiers = [], {}
VS_BY_NAME = {o["name"]: o for o in BY.get("value-set", {}).values()}
for r in M["reference_framework"]:
    o = VS_BY_NAME.get(r["value_set"], {})
    codes = [{"d": d["name"], "c": v["code"], "l": (v.get("label") or {}).get("en") or v["code"]} for d in o.get("dimensions", []) for v in d["values"]]
    np_ = sum(1 for d in o.get("dimensions", []) for v in d["values"] if v.get("proposed"))
    value_sets.append({**r, "bl": BLT.get(o.get("id"), []), "nc": len(codes), "np": np_, "codes": codes})
    tiers[str(r.get("tier"))] = tiers.get(str(r.get("tier")), 0) + 1

# ---------- freshness: what each question needs, what each System of Record must deliver ----------
BIND = {}
for i, b in BY.get("binding", {}).items():
    inst = OBJ.get(b["instance"], (None, None, {}))[2] or {}
    BIND.setdefault(key(b["sor_type"]), []).append((i, b, BL_SHORT.get(inst.get("business_line"), inst.get("business_line"))))
def delivered(sor, bl):
    """The binding that serves a business line, and the freshness class its target delivers."""
    for i, b, ibl in sorted(BIND.get(sor, []), key=lambda x: (x[2] != bl, x[0])):
        if ibl in (bl, None) or bl is None: return i, b
    return (None, None)
QL = {}                                       # local question id -> (object id, object, view key)
for i, q in BY.get("question", {}).items(): QL[i.split(".", 1)[1]] = (i, q, (q.get("asset_360") or "").split(".", 1)[-1])
def q_bl(q):
    a = OBJ.get(q.get("asset_360"), (None, None, {}))[2] or {}
    return BL_SHORT.get((a.get("owners") or {}).get("business_line"), (a.get("owners") or {}).get("business_line"))
fresh, need = {}, {}
for ql, (qi, q, v) in QL.items():
    f = q.get("freshness") or {}
    if not f: continue
    bl, sors = q_bl(q), sorted(key(s) for s in V.question_sources(OBJ, q))
    late, slow = [], None
    for s in sors:
        c = f["class"] if (f["class"] == "batch" or s in [key(p) if "." in p else p for p in f.get("pace", [])]) else "batch"
        k = (s, bl)
        if k not in need or ORDER[c] < ORDER[need[k][0]]: need[k] = (c, ql, q["name"])
        need.setdefault(("_count",) + k, set()).add(ql)
        bi, b = delivered(s, bl)
        dc = ((b or {}).get("target") or {}).get("freshness")
        if dc and ORDER[dc] > ORDER[c]: late.append(SOR_NAME.get(s, s))
        if dc and (slow is None or ORDER[dc] > ORDER[slow[1]]): slow = (s, dc)
    fresh[ql] = {"bl": bl, "cadence": f.get("cadence"), "class": f.get("class"), "when": f.get("when"), "basis": f.get("basis"),
                 "pace": [key(p) if "." in p else p for p in f.get("pace", [])], "sources": len(sors),
                 "outside": [[name(x["entity"]), x.get("why", ""), x.get("cadence", "")] for x in f.get("outside", [])],
                 "slowest": [SOR_NAME.get(slow[0], slow[0]), CADENCE[slow[1]]] if slow else [],
                 "late": late, "gap": f.get("gap")}
sorfresh = {}
group_level = {key(s) for s in V.T.get("group_level_sor", [])}
for (s, bl), (c, ql, label) in [(k, v) for k, v in need.items() if k[0] != "_count"]:
    bi, b = delivered(s, bl)
    t = (b or {}).get("target") or {}
    dc = t.get("freshness")
    e = sorfresh.setdefault(s, {"name": SOR_NAME.get(s, s), "group": s in group_level, "by_bl": {}})
    e["by_bl"][bl] = {"need": CADENCE[c], "set_by": ql, "set_by_label": label, "pattern": t.get("pattern"), "class": dc,
                      "delivers": CADENCE.get(dc) if dc else None, "source": "binding" if dc else "proposed", "binding": bi,
                      "basis": re.sub(r"\s*\(rul\.[\w.-]+\)", "", t.get("basis") or ""), "confirmed": bool(t.get("confirmed")),
                      "ok": bool(dc) and ORDER[dc] <= ORDER[c], "faster": bool(dc) and ORDER[dc] < ORDER[c],
                      "questions": len(need.get(("_count", s, bl), ()))}

# ---------- the 360s ----------
def local(i): return (OBJ.get(i, (None, None, {}))[2] or {}).get("local_id") or i.split(".", 1)[-1]
views = []
order = list(COPY["views"]) + [k for k in M["assets_360"] if k not in COPY["views"]]
BRIDGES = {o.get("id").split(".", 1)[1]: o for o in BY.get("bridge", {}).values()}
for vk in [k for k in order if k in M["assets_360"]]:
    A, ao, cv = M["assets_360"][vk], BY.get("asset-360", {}).get("a360." + vk, {}), COPY["views"].get(vk, {})
    qs = [(ql, q) for ql, (qi, q, v) in QL.items() if v == vk]
    rank = {x: n for n, x in enumerate(cv.get("order", []))}
    qs.sort(key=lambda x: (rank.get(x[0], 999), x[0]))
    if not qs: dropped.append(f"{A['name']} (no question yet, so not shown)"); continue
    questions = [{"id": ql, "layer": "q", "label": q["name"], "who": q.get("asked_by", ""), "decision": q.get("decision", ""),
                  "answer": q.get("example_answer", ""), "reads": [local(r) for r in q.get("reads", [])], "bl": BLT.get(QL[ql][0], [])} for ql, q in qs]
    CA_ID = {o.get("local_id"): i for i, o in BY.get("complex-asset", {}).items() if o.get("asset_360") == "a360." + vk}
    PA_ID = {p.get("local_id"): p.get("primary_asset") for p in ao.get("primary_assets", [])}
    # a shared reference entry has no primary asset of its own: it takes the business lines of the lists it holds
    PA_VS = {p.get("local_id"): sorted({b for v in p.get("value_sets") or [] for b in BLT.get(v, [])}, key=["Benefits & Engagement", "Mobility", "Group"].index)
             for p in ao.get("primary_assets", [])}
    features = [{"id": c["id"], "layer": "f", "label": c["name"], "status": "defined", "tag": "", "rule": c.get("business_rule", ""),
                 "grain": c.get("counted_per", ""), "owner": c.get("owner", ""), "coverage": c.get("coverage", ""), "example": c.get("example", ""),
                 "reads": c.get("reads_ids", []), "bl": BLT.get(CA_ID.get(c["id"]), []), **({"why": c["why"]} if c.get("why") else {})} for c in A.get("complex_assets", [])]
    pdesc = COPY["primary_desc"].get(vk, {})
    primary = []
    for p in A.get("primary_assets", []):
        x = {"id": p["id"], "layer": "p", "label": p["name"], "kind": KIND.get(p["kind"], "master"), "sub": p.get("summary", ""),
             **{k: p.get(k, "") for k in ("identity", "history", "resolution", "coverage", "example", "owners")},
             "entities": p.get("entities", []), "sor": p.get("systems_of_record", []), "status": "defined",
             "bl": BLT.get(PA_ID.get(p["id"]) or "brg." + p["id"]) or PA_VS.get(p["id"], [])}
        if x["kind"] == "bridge":
            b = BRIDGES.get(p["id"], {})
            m_ = re.match(r"b(\d+)$", p["id"])
            if m_: x["num"] = "Bridge " + m_.group(1)
            if b.get("decides"): x["decides"] = b["decides"]
        if pdesc.get(p["id"]): x["desc"] = pdesc[p["id"]]
        primary.append(x)
    pids = {p["id"] for p in primary}
    anchors = [a for a in cv.get("anchors", []) if a in pids] or [p["id"] for p in primary if (A.get("anchor") or {}).get("entity") in p["entities"]][:1]
    default = cv.get("default") if cv.get("default") in {q["id"] for q in questions} else (questions[0]["id"] if questions else None)
    if cv.get("default") and cv["default"] != default: dropped.append(f"default question {cv['default']} of {vk}")
    views.append({"id": vk, "title": A["name"], "tagline": A.get("purpose", ""), "persona": cv.get("persona", ""),
                  "instance": (ao.get("owners") or {}).get("business_line") or A.get("business_line", ""), "anchors": anchors,
                  "default": default, "questions": questions, "features": features, "primary": primary,
                  "anchor": A.get("anchor") or {}, "identity": A.get("identity") or {}})
VBY = {v["id"]: v for v in views}

bmeta = {"anchor": {k: [(a.get("anchor") or {}).get("entity", "The entity"), (a.get("anchor") or {}).get("unique_id", "")] for k, a in M["assets_360"].items()},
         "kinds": COPY["bridge_kinds"], "left": {k: v for k, v in COPY["bridge_left"].items() if k in BRIDGES},
         "bridges": {k: {"kind": BRIDGE_KIND.get(b.get("bridge_kind"), "key"), "end": (b.get("ends") or {}).get("to", ""), "note": b.get("note"),
                         "personal": bool(b.get("personal"))} for k, b in BRIDGES.items()}}

# ---------- walk-throughs: the structure from the model, the narration from the copy file ----------
FEAT = {(v["id"], f["id"]): f for v in views for f in v["features"]}
PRIM = {(v["id"], p["id"]): p for v in views for p in v["primary"]}
CA_BY_LOCAL = {(o.get("asset_360", "").split(".", 1)[-1], o.get("local_id")): o for o in BY.get("complex-asset", {}).values()}
def ent_sors(names): return [SOR_NAME.get(M["entities"][n]["generic_sor"], M["entities"][n]["generic_sor"]) for n in names if n in M["entities"] and M["entities"][n].get("generic_sor")]
def uniq(xs): return list(dict.fromkeys(xs))
stories = {}
for ql, sc in COPY["stories"].items():
    if ql not in QL: dropped.append(f"walk-through {ql}"); continue
    qi, q, vk = QL[ql]
    v, fr, bl = VBY[vk], fresh.get(ql, {}), q_bl(q)
    comp, prim_ids = [], []
    for f in [local(r) for r in q.get("reads", [])]:
        F, ca = FEAT.get((vk, f)), CA_BY_LOCAL.get((vk, f), {})
        if not F: continue
        ps = [r for r in F["reads"] if (vk, r) in PRIM]
        prim_ids += ps
        ents = uniq(e for r in ps for e in PRIM[(vk, r)]["entities"])
        sors = uniq(ent_sors(ents))
        refs = uniq(name(r) for r in ca.get("reads", []) if r.startswith("vs."))
        # the slowest System of Record behind this answer; on a tie, the first by name, so every build is the same
        cands = [(k, sorfresh[k]["by_bl"][bl]) for k in sorted({M["entities"][e]["generic_sor"] for e in ents if e in M["entities"]} - {None})
                 if bl in sorfresh.get(k, {}).get("by_bl", {}) and sorfresh[k]["by_bl"][bl].get("class")]
        slk, sl = max(cands, key=lambda x: (ORDER[x[1]["class"]], [-ord(ch) for ch in SOR_NAME.get(x[0], x[0])]), default=(None, None))
        comp.append({"label": F["label"], "owner": role_name((ca.get("owners") or {}).get("meaning_owner")) or F["owner"],
                     "how": sc["how"].get(f) or (ca.get("business_rules") or [{}])[0].get("text", ""),
                     "prim": [PRIM[(vk, r)]["label"] for r in ps], "cert": ents, "sor": sors, "refs": refs,
                     "slow": sl["delivers"] if sl else "", "slow_src": SOR_NAME.get(slk, slk) if sl else ""})
    prim_ids = uniq(prim_ids)
    primary = [{"label": PRIM[(vk, r)]["label"], "kind": PRIM[(vk, r)]["kind"], "desc": PRIM[(vk, r)].get("desc", []), "gloss": sc["gloss"].get(r, ""),
                "from": uniq(ent_sors(PRIM[(vk, r)]["entities"]))} for r in prim_ids]
    cert = uniq(e for c in comp for e in c["cert"])
    sor_keys = uniq(M["entities"][e]["generic_sor"] for e in cert if e in M["entities"] and M["entities"][e].get("generic_sor"))
    def usually(s):
        bi, b = delivered(s, bl)
        sy = [name(x) for x in ((b or {}).get("target", {}).get("system"), (b or {}).get("current", {}).get("system")) if x]
        return uniq(sy) or [p["product"] for p in roles.get(s, {}).get("products", [])][:2]
    integ = []
    for s in sor_keys:
        x = sorfresh.get(s, {}).get("by_bl", {}).get(bl) or {}
        integ.append({"label": SOR_NAME.get(s, s), "when": (x.get("delivers") or "not set yet").capitalize(),
                      "how": name(x["pattern"]).lower() if x.get("pattern") else "to choose at SCOPE",
                      "prim": [p["label"] for p in primary if SOR_NAME.get(s, s) in p["from"]]})
    VS_SCOPE = {r["value_set"]: r.get("scope") for r in M["reference_framework"]}
    stories[ql] = {"id": ql, "label": q["name"], "who": q.get("asked_by", ""), "decision": q.get("decision", ""), "answer": sc["answer"], "skip": sc["skip"],
                   "graded": sc["graded"], "graded_label": sc["graded_label"], "complex": comp, "primary": primary,
                   "certified": [{"label": e, "gloss": "from " + ", ".join(ent_sors([e]))} for e in cert],
                   "sor": [{"label": SOR_NAME.get(s, s), "usually": usually(s)} for s in sor_keys], "integ": integ,
                   "time": {"need": fr.get("when", ""), "target": fr.get("slowest", ["", ""])[1] if fr.get("slowest") else "",
                            "target_src": fr.get("slowest", [""])[0] if fr.get("slowest") else "", "target_ok": not fr.get("late"),
                            "today": sc["today"], "today_state": sc["today_state"], "quality": sc["quality"]},
                   "refs": [{"label": r, "level": {"global": "group list", "group frame": "group frame"}.get(VS_SCOPE.get(r), VS_SCOPE.get(r) or "group list")}
                            for r in uniq(x for c in comp for x in c["refs"])]}

def shared(vk):
    """The 360 this one shares the most primary assets with."""
    mine = {p["label"] for p in VBY[vk]["primary"]}
    best = max(((len(mine & {p["label"] for p in w["primary"]}), w["title"]) for w in views if w["id"] != vk), default=(0, ""))
    return f"Shares {best[0]} kinds of data with {best[1]}: built once, used by both." if best[0] else ""
bviews = {vk: {"subject": c["subject"], "integ": c["integ"], "reuse": shared(vk), "total": len(VBY[vk]["questions"]),
               "qids": [q for q in stories if QL[q][2] == vk]} for vk, c in COPY["bviews"].items() if vk in VBY}

# ---------- agent tools: every action of each domain's MCP server, with the tool object where there is one ----------
TOOL = {i.split(".", 1)[1]: o for i, o in BY.get("tool", {}).items()}
tools = []
for d, srv in mcp.items():
    for g in srv.get("groups", []):
        for a in g.get("actions", []):
            t = TOOL.get(a["tool"], {})
            touches = []
            for x in t.get("touches", []):
                ob = x.get("object", ""); tt = {"ent": "e", "pa": "p", "ca": "f", "vs": "r"}.get(ob.split(".", 1)[0], "e")
                touches.append({"t": tt, "id": name(ob), "label": name(ob), "mode": x.get("mode")})
            tools.append({"id": a["tool"], "bl": BLT.get("tool." + a["tool"]) or BLT.get(DOM_ID.get(d), []), "name": a.get("name"), "tier": a.get("tier"), "dom": d, "action": a.get("action"),
                          "def": t.get("definition", ""), "example": t.get("example", ""), "zone": a.get("zone"), "touches": touches,
                          "sor": a.get("systems_of_record", []), "shortcut": t.get("shortcut"), "no_shortcut": t.get("no_shortcut"),
                          "group": g.get("name"), "target": a.get("target"), "transitional": a.get("transitional", []),
                          "impl": (a.get("target") or {}).get("products", [])})

D = {"meta": meta, "views": views, "pkind": COPY["pkind"], "entities": entities, "roles": roles, "bundles": bundles,
     "glossary": M["glossary"], "domains": domains, "domain_rules": domain_rules, "value_sets": value_sets,
     "register_rules": M["register_rules"], "severities": M["severities"], "to_confirm": [], "stories": stories, "bviews": bviews,
     "tiers": tiers, "gallery": COPY["gallery"], "fresh": fresh, "sorfresh": sorfresh, "bmeta": bmeta, "release": release,
     "mcp": mcp, "tools": tools, "certification": M.get("certification_score")}

tpl = open(os.path.join(ROOT, "tools/templates/explorer.html")).read()
data = json.dumps(D, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
out = tpl.replace("__EXPLORER_DATA__", data).replace("__EXPLORER_VERSION__", meta["version"])
open(os.path.join(ROOT, "build/explorer.html"), "w").write(out)
print(f"build/explorer.html · {meta['version']} · {len(views)} 360s · {sum(len(v['questions']) for v in views)} questions · "
      f"{len(entities)} entities · {len(value_sets)} lists · {len(tools)} agent actions · {len(stories)} walk-throughs"
      + (f" · left out: {', '.join(dropped)}" if dropped else ""))
