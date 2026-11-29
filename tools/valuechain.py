"""Build the value chain page (build/value-chain.html) from the model: the six steps for newcomers, the canonical model,
reference lists, global and local, and metadata for people and agents.
Usage: python3 tools/valuechain.py          (tools/export.py runs it)

Every model fact on the page is read here: questions, decisions, Systems of Record, entities and their field names,
identity rules, bridges, business rules, owners, freshness, list codes, standards, programs, software and counts.
tools/templates/value-chain-copy.yaml keeps only the people, the invented records and numbers, and the narration;
copy that points to something the model does not hold is left out and named in the build output.
In CI the page is stamped with the commit (GITHUB_SHA); locally it is not, so build/ stays the same on every run."""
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
COPY = yaml.safe_load(open(os.path.join(ROOT, "tools/templates/value-chain-copy.yaml")))
BL = business_lines(OBJ)
left_out = []

def o(i):
    if i not in OBJ: left_out.append(i); return {}
    return OBJ[i][2]
def name(i): return o(i).get("name", i) if i else ""
def owner_text(x):
    w = x.get("owners") or {}
    bl = w.get("business_line")
    return name(w.get("meaning_owner")) + (f", {bl}" if bl and bl not in ("each", "Both") else "")
def short(s, n=34):
    s = re.split(r"[;,(—]", s or "")[0].strip()
    return s if len(s) <= n else s[: n - 1].rstrip() + "…"
def codes(vs):
    return [(v["code"], (v.get("label") or {}).get("en") or v["code"], v.get("parent"), v.get("valid_from"))
            for d in o(vs).get("dimensions", []) for v in d.get("values", [])]
def SOR_NAME(x): return name(x) if "." in x else name("sor." + x.replace("_", "-"))
PACE = {"near-real-time": ["every change", "within minutes"], "real-time": ["every event", "as it happens"], "batch": ["once a day", "daily sync"]}

# ---------- the two stories ----------
def instance_of(a360):
    bl = (o(a360).get("owners") or {}).get("business_line")
    return next((i for i, x in BY.get("instance", {}).items() if x.get("business_line") == bl and not i.endswith("-ev")), None)
stories = {}
for key, s in COPY["stories"].items():
    q, ca, a = o(s["question"]), o(s["complex_asset"]), o(s["asset_360"])
    if not q or not ca or not a: continue
    inst = instance_of(s["asset_360"])
    srcs = V.question_sources(OBJ, q)
    sys_, pipes, cert = [], [], []
    for x in s["systems"]:
        if x["sor"] not in srcs: left_out.append(f'{x["sor"]} (not a source of {s["question"]})')
        fields = {f["field"] for f in o(x["entity"]).get("key_fields", [])}
        ok = [f for f in x["fields"] if f[1] in fields]
        left_out += [f'{x["entity"]}#{f[1]}' for f in x["fields"] if f[1] not in fields]
        b = next((b for b in BY.get("binding", {}).values() if b["sor_type"] == x["sor"] and b["instance"] == inst), {})
        fr = (b.get("target") or {}).get("freshness")
        sys_.append({"n": name(x["sor"]), "rec": x["record"]})
        pipes.append(PACE.get(fr, ["its own pace", "to set at SCOPE"]))
        cert.append({"e": name(x["entity"]), "f": ok})
    anchor = M["assets_360"].get(s["asset_360"].split(".", 1)[1], {}).get("anchor") or {}
    grades = (M["assets_360"].get(s["asset_360"].split(".", 1)[1], {}).get("identity") or {}).get("grades") or {}
    f = q.get("freshness") or {}
    stories[key] = {
        "label": a.get("name"), "who": s["who"], "sys": sys_, "pipes": pipes, "cert": cert,
        "prim": {"id": s["unique_id"], "anchor": "Anchored on: " + (anchor.get("key") or "its key"),
                 "grade": s["grade"], "gradeWhy": (grades.get(s["grade"]) or {}).get("rule", ""), "bridges": [name(b) for b in s["bridges"] if o(b)]},
        "cx": {"name": ca.get("name"), "rule": [r["text"] for r in ca.get("business_rules", [])][:3], "owner": owner_text(ca), "kind": s["kind"]},
        "q": {"initials": s["initials"], "who": q.get("asked_by", ""), "ask": q.get("name"), "answer": s["answer"], "decision": q.get("decision", ""),
              "fresh": "Needed " + (f.get("cadence") or "")},
        "ex": s["examples"], "calc": s["calc"]}

# ---------- planning from the question: what each step must provide, read backwards ----------
def reads_closure(q):
    """Complex assets a question reads, then everything they read, in order."""
    cas, prims, lists_, seen = [], [], [], set()
    todo = list(q.get("reads", []))
    while todo:
        x = todo.pop(0)
        if x in seen: continue
        seen.add(x)
        if x.startswith("ca."): cas.append(x); todo += o(x).get("reads", [])
        elif x.startswith(("pa.", "brg.")): prims.append(x)
        elif x.startswith("vs."): lists_.append(x)
    return cas, prims, lists_
for key, s in COPY["stories"].items():
    q = o(s["question"])
    if not q or key not in stories: continue
    cas, prims, lists_ = reads_closure(q)
    ents = []
    for p_ in prims:
        po = o(p_)
        for e in [po.get("entity")] + (po.get("entities") or []) + (po.get("built_from") or []):
            if e and e in OBJ and e not in ents: ents.append(e)
    f = q.get("freshness") or {}
    stories[key]["plan"] = {
        "q": [q.get("name"), q.get("asked_by", ""), q.get("decision", ""), f.get("when", "")],
        "cx": [[name(c), owner_text(o(c))] for c in cas],
        "prim": [name(p_) for p_ in prims if p_.startswith("pa.")], "bridges": [name(p_) for p_ in prims if p_.startswith("brg.")],
        "cert": [name(e) for e in ents], "lists": [name(v) for v in lists_],
        "int": {"when": f.get("when", ""), "pace": [SOR_NAME(p_) for p_ in f.get("pace", [])],
                "outside": [[name(x["entity"]), x.get("why", ""), x.get("cadence", "")] for x in f.get("outside", [])]},
        "sor": [name(x) for x in sorted(V.question_sources(OBJ, q))]}

# ---------- complex assets: one question, its answers in layers ----------
cq = o(COPY["complex_question"])
def ca_card(c):
    x = o(c)
    return {"id": c, "name": x.get("name"), "rules": [[r["text"], r.get("kind")] for r in x.get("business_rules", [])][:3],
            "per": x.get("counted_per", ""), "coverage": x.get("coverage", ""), "example": x.get("example", ""), "owner": owner_text(x),
            "reads_ca": [name(r) for r in x.get("reads", []) if r.startswith("ca.")],
            "reads_pa": [name(r) for r in x.get("reads", []) if r.startswith("pa.")],
            "reads_vs": [name(r) for r in x.get("reads", []) if r.startswith("vs.")]}
complex_ = {"question": [cq.get("name"), cq.get("asked_by", ""), (cq.get("freshness") or {}).get("when", "")],
            "top": [ca_card(c) for c in cq.get("reads", []) if c.startswith("ca.")],
            "applies_to": (M.get("certification_score") or {}).get("applies_to", "")}
nested = {r for c in cq.get("reads", []) for r in o(c).get("reads", []) if r.startswith("ca.")}
complex_["nested"] = {name(c): ca_card(c) for c in sorted(nested)}

# ---------- the agent ----------
t = o(COPY["agent_tool"])
agent = {"tool": t.get("name"), "tier": t.get("tier"), "zone": t.get("zone"), "domain": name(t.get("domain")), "action": t.get("action", ""),
         "definition": t.get("definition", ""), "no_shortcut": re.sub(r"\s*\(§[^)]*\)", "", t.get("no_shortcut", "")), "ask": t.get("ask", ""),
         "sors": [name(x) for x in t.get("sor_types", [])]}

# ---------- canonical model ----------
ce = o(COPY["canonical_entity"])
canon = {"entity": ce.get("name"), "fields": [[f["field"], short(f.get("holds"), 24)] for f in ce.get("key_fields", [])[:7]],
         "sources": COPY["source_shapes"]}
ents = list(BY.get("entity", {}).values())
counts = {"entities": len(ents), "group_references": sum(1 for e in ents if e.get("group") == "F"), "lists": len(BY.get("value-set", {})),
          "systems_of_record": len(BY.get("sor-type", {})), "questions": len(BY.get("question", {}))}
counts["canonical_entities"] = counts["entities"] - counts["group_references"]

# ---------- inspiration: only what the model holds ----------
cited = [x.get("standard") for t in ("entity", "value-set") for x in BY.get(t, {}).values() if x.get("standard")]
portal = {c: l for c, l, p, v in codes("vs.portal-and-app")}
systems = {x["name"] for x in BY.get("system", {}).values()}
inspire = {"standards": [s for s in COPY["inspiration"]["standards"] if any(s in c for c in cited)],
           "programs": [portal[c] for c in COPY["inspiration"]["programs"] if c in portal],
           "software": [s.split(" (")[0] for s in COPY["inspiration"]["software"] if s in systems]}
left_out += [s for s in COPY["inspiration"]["standards"] if s not in inspire["standards"]]
left_out += [s for s in COPY["inspiration"]["software"] if s not in systems]

# ---------- reference lists ----------
L = COPY["lists"]
mp = codes(L["mapping"]["list"])
m_code = next((c for c in mp if c[0] == L["mapping"]["code"]), None)
fr_codes = codes(L["group_frame"]["list"])
parent = next((c for c in fr_codes if c[0] == L["group_frame"]["parent"]), None)
loc = codes(L["local_list"])
def whole(vs):
    x = o(vs); ext = x.get("external") or {}
    return [ext.get("standard") or x.get("standard") or "", sum(len(d["values"]) for d in x.get("dimensions", [])), x.get("name", "")]
lists = {
    "mapping": {"list": name(L["mapping"]["list"]), "code": m_code[0] if m_code else "", "label": m_code[1] if m_code else "",
                "others": [c[0] for c in mp if c[0] != (m_code or [None])[0]], "valid_from": m_code[3] if m_code else "", "raw": L["mapping"]["raw"]},
    "group_list": {"name": name(L["group_list"]), "codes": [c[0] for c in codes(L["group_list"])]},
    "group_frame": {"name": name(L["group_frame"]["list"]), "parent": parent[0] if parent else "", "parent_label": parent[1] if parent else "",
                    "children": [[c[0], c[1]] for c in fr_codes if c[2] == L["group_frame"]["parent"]][:4], "standard": o(L["group_frame"]["list"]).get("standard")},
    "local_list": {"name": name(L["local_list"]), "standard": o(L["local_list"]).get("standard"), "codes": list(dict.fromkeys(c[0] for c in loc))[:4]},
    "whole": [whole(v) for v in L["standards_held_whole"] if o(v)],
    "retired_example": L["retired_example"]}

# ---------- global and local ----------
tz = codes(COPY["zoom"]["frame_list"])
zoom = {"frame_list": name(COPY["zoom"]["frame_list"]), "group": [c[0] for c in tz if not c[2]],
        "national": [c[1] for c in tz if c[2]][:6], "reasons": [c[0] for c in codes(COPY["zoom"]["reasons_list"])][:4]}

# ---------- Sofia and the agent ----------
cs = COPY["stories"]["client"]; q0, ca0 = o(cs["question"]), o(cs["complex_asset"])
sofia = {"answer": ca0.get("name"), "question": q0.get("name"), "meaning": COPY["sofia"]["meaning"], "not": COPY["sofia"]["not_the_same_as"],
         "owner": owner_text(ca0), "fresh": (q0.get("freshness") or {}).get("when", ""),
         "sources": [name(s) for s in sorted(V.question_sources(OBJ, q0))], "bl": " · ".join(BL.get(cs["question"], [])),
         "label": COPY["sofia"]["example_label"]}

meta = {"version": M["meta"].get("version"), "date": M["meta"].get("date")}
if os.environ.get("GITHUB_SHA"): meta["build"] = "commit " + os.environ["GITHUB_SHA"][:7]
VC = {"meta": meta, "counts": counts, "stories": stories, "complex": complex_, "agent": agent, "canon": canon, "inspire": inspire, "lists": lists, "zoom": zoom, "sofia": sofia}

tpl = open(os.path.join(ROOT, "tools/templates/value-chain.html")).read()
data = json.dumps(VC, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
open(os.path.join(ROOT, "build/value-chain.html"), "w").write(tpl.replace("__VC_DATA__", data))
print(f"build/value-chain.html · {meta['version']} · {len(stories)} stories · {counts['entities']} entities · {counts['lists']} lists"
      + (f" · left out: {', '.join(dict.fromkeys(left_out))}" if left_out else ""))
