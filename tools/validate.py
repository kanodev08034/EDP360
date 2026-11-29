"""Validate the model: shape of every object, IDs, references, and the governance rules.
Usage: python3 tools/validate.py            (exit code 1 if any error)
Errors block a merge. Warnings are published with the release (RD1: owner and steward before publishing)."""
import os, re, sys, yaml, json
from jsonschema import Draft202012Validator
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T = yaml.safe_load(open(os.path.join(ROOT, "types.yaml")))
SCHEMAS = {f[:-12]: json.load(open(os.path.join(ROOT, "schemas", f))) for f in os.listdir(os.path.join(ROOT, "schemas"))}

def load_all():
    objs = {}
    for kind in ("types", "governance"):
        for t, d in T[kind].items():
            folder = os.path.join(ROOT, d["folder"])
            for f in sorted(os.listdir(folder)) if os.path.isdir(folder) else []:
                if f.endswith(".yaml"):
                    o = yaml.safe_load(open(os.path.join(folder, f)))
                    objs[o["id"]] = (t, d, o, os.path.join(d["folder"], f))
    return objs

def refs(o):
    """Every string in the object that looks like an ID of another object."""
    out = []
    def walk(x):
        if isinstance(x, dict):
            for k, v in x.items():
                if k in ("id", "local_id"): continue
                walk(k); walk(v)
        elif isinstance(x, list):
            for v in x: walk(v)
        elif isinstance(x, str) and re.fullmatch(r"(dom|sor|ent|vs|rule|chk|bnd|pa|brg|ca|q|a360|term|role|cmt|prop|rul|rel|tool|uc|rdy)\.[A-Za-z0-9_.\-]+(#\w+)?", x):
            out.append(x.split("#")[0])
    walk(o); return out

STEWARDED = {"tool", "use-case", "domain", "sor-type", "entity", "value-set", "rule", "check", "bundle", "primary-asset", "bridge", "complex-asset", "question", "asset-360", "term", "event-type"}

def field_parts(e):
    return {p.strip() for f in e.get("key_fields", []) for p in re.split(r"\s*[/+]\s*", f["field"])} | {f["field"] for f in e.get("key_fields", [])}

def deep_checks(objs, err, warn, info):
    by = {}
    for i, (t, d, o, p) in objs.items(): by.setdefault(t, {})[i] = (o, p)
    # --- reference lists: codes, parents, links, labels, review dates (RD1, RD2, RD4) ---
    miss_lbl = 0; no_review = 0; to_enum = []
    for i, (o, p) in by.get("value-set", {}).items():
        if o.get("review_date") in (None, ""): no_review += 1
        if not o["enumerated"] and not o.get("external"): to_enum.append(i)
        elif o.get("partial"): to_enum.append(i)
        for dim in o["dimensions"]:
            codes = [v["code"] for v in dim["values"]]
            for c in {c for c in codes if codes.count(c) > 1}: err.append(f"{p}: code {c} appears twice in '{dim['name']}'")
            for v in dim["values"]:
                if v.get("parent") and v["parent"] not in codes: err.append(f"{p}: {v['code']} has parent {v['parent']}, which is not in '{dim['name']}'")
                miss_lbl += sum(1 for l in T["languages"] if not v["label"].get(l))
                mt = v.get("maps_to")
                if mt:
                    tgt = next((x for x, _ in by["value-set"].values() if x["name"] == mt["value_set"]), None)
                    if not tgt or mt["code"] not in {w["code"] for dd in tgt["dimensions"] for w in dd["values"]}:
                        err.append(f"{p}: {v['code']} maps to {mt['value_set']}:{mt['code']}, which does not exist")
    warn.append(f"RD4 · {miss_lbl} labels missing across the group's languages ({', '.join(T['languages'][1:])})")
    warn.append(f"RD1 · {no_review} lists without a review date")
    if to_enum: warn.append(f"lists not yet fully enumerated · {len(to_enum)}: " + ", ".join(x.split('.', 1)[1] for x in to_enum))
    # --- key fields that point to a list with no codes ---
    for i, (o, p) in by.get("entity", {}).items():
        for f in o.get("key_fields", []):
            for v in f.get("value_sets", []):
                if v in by.get("value-set", {}) and not any(d["values"] for d in by["value-set"][v][0]["dimensions"]) and not by["value-set"][v][0].get("external"):
                    info.append(f"{i}#{f['field']} uses {v}, which has no codes yet")
    # --- crosswalks (RD6) ---
    for i, (o, p) in by.get("crosswalk", {}).items():
        vs = by.get("value-set", {}).get(o["value_set"], (None,))[0]
        codes = {w["code"] for d in (vs or {}).get("dimensions", []) for w in d["values"] if not o.get("dimension") or d["name"] == o["dimension"]}
        seen = {}
        for e in o["entries"]:
            if e["source_code"] in seen and seen[e["source_code"]] != e["target"]: err.append(f"{p}: RD6 — {e['source_code']} maps to two codes in version {o['version']}")
            seen[e["source_code"]] = e["target"]
            if e["target"] not in codes: err.append(f"{p}: target {e['target']} is not a code of {o['value_set']}")
    # --- quality checks: targets exist ---
    no_target = 0; ent_only = 0
    for i, (o, p) in by.get("rule", {}).items():
        for c in o.get("checks", []):
            if not c["targets"]: no_target += 1
            elif not any("#" in x for x in c["targets"]): ent_only += 1
            for x in c["targets"]:
                e, _, f = x.partition("#")
                if e not in objs: err.append(f"{p}: check {c['n']} points to {e}, which does not exist")
                elif f and f not in field_parts(objs[e][2]): err.append(f"{p}: check {c['n']} points to field {f}, which {e} does not have")
    n_checks = sum(len(o.get("checks", [])) for o, _ in by.get("rule", {}).values())
    info.append(f"quality checks written in rules · {n_checks}: {n_checks - no_target - ent_only} point to fields, {ent_only} to an entity only, {no_target} to nothing yet")
    # --- joins as of the event date (C46): every event a 360 resolves says how it is dated ---
    for i, (o, p) in by.get("asset-360", {}).items():
        for u in o["primary_assets"]:
            if u.get("kind") == "Resolved event":
                t = " ".join(str(u.get(k, "")) for k in ("identity", "history", "resolution"))
                if not re.search(r"as of|dated|at the date", t, re.I):
                    warn.append(f"C46 · {i} uses {u['local_id']} without saying the join is made as of the event date")
    # --- bindings ---
    pats = {i: o for i, (o, p) in by.get("integration-pattern", {}).items()}
    systems = {i: o for i, (o, p) in by.get("system", {}).items()}
    pairs = {}; disc = 0; no_tgt = 0
    group_level = set(T.get("group_level_sor", []))
    for i, (o, p) in by.get("binding", {}).items():
        k = (o["instance"], o["sor_type"])
        if k in pairs: err.append(f"{p}: a second binding for {k[1]} in {k[0]} — one System of Record per entity per instance")
        pairs[k] = i
        if (o["instance"] == "inst.group") != (o["sor_type"] in group_level): err.append(f"{p}: {o['sor_type']} is {'group-level' if o['sor_type'] in group_level else 'per instance'}")
        cur, tgt = o["current"], o["target"]
        if cur["label"] == "discovery": disc += 1
        if cur["label"] == "transitional" and not (cur.get("end_date") or cur.get("migration_trigger")):
            err.append(f"{p}: transitional with no end date and no migration trigger")
        if cur["label"] == "permanent" and (cur["system"], cur["pattern"]) != (tgt["system"], tgt["pattern"]):
            err.append(f"{p}: permanent, but the current system or pattern differs from the target")
        if not tgt["system"] or not tgt["pattern"]: no_tgt += 1
        if tgt["pattern"]:
            pt = pats.get(tgt["pattern"])
            if pt and pt["target_allowed"] is False: err.append(f"{p}: {tgt['pattern']} can never be a target")
            if pt and pt["target_allowed"] == "with justification" and not tgt.get("justification"): err.append(f"{p}: {tgt['pattern']} as a target needs a justification")
            if pt and tgt["freshness"] and tgt["freshness"] not in pt["freshness_classes"]: err.append(f"{p}: {tgt['pattern']} cannot meet {tgt['freshness']}")
        if cur["pattern"] and pats.get(cur["pattern"], {}).get("name") == "Manual load" and cur["label"] != "transitional":
            err.append(f"{p}: a manual load is always transitional")
        for side in (cur, tgt):
            sy = side.get("system")
            if sy and sy in systems and not any(r["sor_type"] == o["sor_type"] for r in systems[sy]["plays"]):
                warn.append(f"{i}: {sy} is not listed as able to play {o['sor_type']}")
    agentic_checks(objs, by, err, warn, info)
    freshness_checks(objs, by, err, warn, info)
    if by.get("binding"): info.append(f"bindings · {len(by['binding'])}: {disc} still in discovery, {no_tgt} without a full target (system and pattern)")
    # --- default integrations: the standard way a system is integrated, which its bindings inherit ---
    profiled = set()
    for i, (o, p) in by.get("system", {}).items():
        di = o.get("default_integration")
        if not di: continue
        plays = {r["sor_type"] for r in o["plays"]}
        for s in di.get("applies_to", []):
            if s not in plays: err.append(f"{p}: default integration applies to {s}, which {i} does not play")
        profiled |= {(i, s) for s in di.get("applies_to") or plays}
        for m in di["modes"]:
            pt = pats.get(m["pattern"])
            if not pt: err.append(f"{p}: default integration uses {m['pattern']}, which does not exist"); continue
            if pt["target_allowed"] is False: err.append(f"{p}: {m['pattern']} can never be a target, so it cannot be a default")
            if m["freshness"] not in pt["freshness_classes"]: err.append(f"{p}: {m['pattern']} cannot meet {m['freshness']}")
    inherit = sum(1 for o, p in by.get("binding", {}).values() if not o["target"]["pattern"]
                  and any((s, o["sor_type"]) in profiled for s in [o["target"]["system"], *o.get("candidates", [])] if s))
    if profiled: info.append(f"default integrations · {len({s for s, _ in profiled})} systems; {inherit} bindings without a target pattern could take one")
    # --- event types: one per entity, derived from it, with its transitions and its personal data ---
    per_ent = {}
    for i, (o, p) in by.get("event-type", {}).items():
        e = by.get("entity", {}).get(o["entity"], (None,))[0]
        if not e: err.append(f"{p}: entity {o['entity']} does not exist"); continue
        if o["entity"] in per_ent: err.append(f"{p}: a second event type for {o['entity']} ({per_ent[o['entity']]}) — one topic per entity")
        per_ent[o["entity"]] = i
        if o["sor_type"] != e["generic_sor"]: err.append(f"{p}: sor_type {o['sor_type']} is not the entity's System of Record {e['generic_sor']}")
        want = ("group." if o["sor_type"] in group_level else "{instance}.") + f"{o['sor_type'].split('.', 1)[1]}.{o['entity'].split('.', 1)[1]}."
        if not o["topic"].startswith(want): err.append(f"{p}: topic must start {want} (instance, role, entity)")
        fp = field_parts(e)
        for t in o["transitions"]:
            if t["field"] not in fp: err.append(f"{p}: transition {t['event']} reads field {t['field']}, which {o['entity']} does not have")
            vs = by.get("value-set", {}).get(t["value_set"], (None,))[0]
            codes = {v["code"] for d in (vs or {}).get("dimensions", []) if not t.get("dimension") or d["name"] == t["dimension"] for v in d["values"]}
            if t["to"] not in codes: err.append(f"{p}: transition {t['event']} goes to {t['to']}, which is not a code of {t['value_set']}")
        pii = {f["field"] for f in e["key_fields"] if f.get("pii")}
        listed = {f["field"] for f in o["privacy"]["fields"]}
        for f in listed - {f["field"] for f in e["key_fields"]}: err.append(f"{p}: privacy names field {f}, which {o['entity']} does not have")
        for f in pii - listed: err.append(f"{p}: {f} holds personal data and the event type does not say how it travels")
    if by.get("event-type"):
        for i in sorted(set(by.get("entity", {})) - set(per_ent)): warn.append(f"{i}: no event type")
        n_tr = sum(len(o["transitions"]) for o, _ in by["event-type"].values())
        n_gap = sum(1 for o, _ in by["event-type"].values() if o.get("gaps"))
        info.append(f"event types · {len(by['event-type'])}: {n_tr} named transitions; {n_gap} with a status that has no group list yet")

CLASS_ORDER = {"real-time": 0, "near-real-time": 1, "batch": 2}
def question_sources(objs, q):
    """The System-of-Record types a question reads: question → Complex → Primary or bridge → entity → generic System of Record."""
    ents, sors = set(), set()
    for ca in q.get("reads", []):
        for r in (objs.get(ca, (None, None, {}))[2] or {}).get("reads", []):
            o = objs.get(r, (None, None, {}))[2] or {}
            for e in [o.get("entity")] + (o.get("built_from") or []) + (o.get("entities") or []):
                if e and e in objs: ents.add(e)
    for e in ents:
        s = objs[e][2].get("generic_sor")
        if s: sors.add(s)
    return sors
def freshness_checks(objs, by, err, warn, info):
    """F1 A (rul.v1-baseline): the strictest question a System of Record feeds sets its target freshness; every binding is checked."""
    need = {}
    nofresh = []
    for i, (q, p) in by.get("question", {}).items():
        f = q.get("freshness")
        if not f: nofresh.append(i); continue
        if T["cadence_class"][f["cadence"]] != f["class"]: err.append(f"{p}: cadence {f['cadence']} is class {T['cadence_class'][f['cadence']]}, not {f['class']}")
        bl = objs.get(q["asset_360"], (None, None, {}))[2].get("business_line") if q.get("asset_360") in objs else None
        for s in question_sources(objs, q):
            c = f["class"] if (f["class"] == "batch" or s in f.get("pace", [])) else "batch"
            k = (s, bl)
            if k not in need or CLASS_ORDER[c] < CLASS_ORDER[need[k][0]]: need[k] = (c, i)
        if f.get("gap") and not f.get("decision"): warn.append(f"F2 · {i}: a freshness gap with no decision")
    if nofresh: warn.append(f"F3 · {len(nofresh)} questions carry no freshness need")
    group_level = set(T.get("group_level_sor", []))
    slow, unset = 0, 0
    for i, (b, p) in by.get("binding", {}).items():
        inst = objs.get(b["instance"], (None, None, {}))[2]
        bl = inst.get("business_line")
        cands = [v for (s, qbl), v in need.items() if s == b["sor_type"] and (b["instance"] == "inst.group" or not qbl or not bl or qbl in (bl, "Both"))]
        if not cands: continue
        req = min(cands, key=lambda v: CLASS_ORDER[v[0]])
        tf = b["target"].get("freshness")
        if not tf:
            unset += 1
            if req[0] != "batch": warn.append(f"F1 · {i}: no target freshness, while {req[1]} needs {req[0]}")
        elif CLASS_ORDER[tf] > CLASS_ORDER[req[0]]:
            err.append(f"{p}: F1 — target freshness {tf} is slower than {req[1]} needs ({req[0]})"); slow += 1
    info.append(f"freshness · {len(need)} source needs pulled from {len(by.get('question', {})) - len(nofresh)} questions; {unset} bindings without a target freshness")

def agentic_checks(objs, by, err, warn, info):
    """Tools, use cases and readiness (agentic lineage). Rules: mcp-servers-as-products §3–§8, C22, B6.1–B6.8, the eighteen practices (C51)."""
    tools = by.get("tool", {}); unmapped = []
    names = {}
    for i, (o, p) in tools.items():
        key = (o["domain"], o["name"].lower())
        if key in names: err.append(f"{p}: two tools named '{o['name']}' in {o['domain']} (C22: one name per tool)")
        names[key] = i
        z, t = o["zone"], o["tier"]
        if z in ("certified", "outside") and t.startswith("W"): err.append(f"{p}: a {z} tool cannot write — agents never write EDP 360, outside sources are read only (B6.1, B6.7)")
        if z == "master" and t.startswith("R"): err.append(f"{p}: a master-record tool must be W1 or W2 — reads go to certified data (B6.1)")
        tc = o.get("touches", [])
        if not tc and not o.get("sor_types") and not o.get("outside_source"): unmapped.append(i)
        for x in tc:
            if x["mode"] == "write" and t.startswith("R"): err.append(f"{p}: an {t} tool writes {x.get('object') or x.get('label')}")
            if x["mode"] == "write" and str(x.get("object", "")).startswith(("ca.", "a360.", "pa.")): err.append(f"{p}: writes {x['object']} — agents never write certified assets (B6.1, B6.2)")
            if not x.get("object") and not x.get("label"): err.append(f"{p}: a touch needs an object or a label")
        if t.startswith("W") and tc and not any(x["mode"] == "write" for x in tc): err.append(f"{p}: a {t} tool must write something (B6.2)")
        if o.get("shortcut"):
            if t.startswith("W"): err.append(f"{p}: a shortcut is read only (§8 rule 3)")
            sy = o["shortcut"].get("system")
            if sy and sy not in by.get("system", {}): err.append(f"{p}: shortcut system {sy} does not exist")
        if o.get("shortcut") and o.get("no_shortcut"): err.append(f"{p}: says both that it has a shortcut and that none exists")
    if unmapped: info.append(f"tools · {len(tools)}: {len(tools) - len(unmapped)} mapped to sources, {len(unmapped)} not yet (C22 names only)")
    working = [i for i, (o, _) in tools.items() if o["name_status"] == "working"]
    if working: warn.append(f"C22 · {len(working)} tools carry working names, named when their domain product is defined (R3 A): " + ", ".join(tools[i][0]["name"] for i in working))
    # use cases
    order = ["R0", "R1", "W1", "W2"]
    for i, (o, p) in by.get("use-case", {}).items():
        used = []
        for j in o["journeys"]:
            for s in j["steps"] + j.get("also_uses", []):
                if s not in tools: err.append(f"{p}: journey {j['id']} uses {s}, which does not exist")
                else: used.append(s)
            if len(set(j["steps"])) != len(j["steps"]): err.append(f"{p}: journey {j['id']} repeats a step — the expected path is an ordered list of distinct calls (P16)")
        for s in o.get("core_tools", []):
            if s not in used: err.append(f"{p}: core tool {s} is in no journey")
        if o.get("first_instance") and o["first_instance"] not in objs: err.append(f"{p}: instance {o['first_instance']} does not exist")
        top = max((tools[s][0]["tier"] for s in used), key=order.index, default="R0")
        rt = o.get("runtimes", {})
        if top == "W2" and rt.get("B") and "EdenSpark" in rt["B"]: err.append(f"{p}: needs W2, so Lane B, and EdenSpark is Lane 0→A only (§10 phase 3)")
        if top == "W2" and not rt.get("B"): warn.append(f"{i}: needs W2, so Lane B — no production runtime named yet (§10 phase 3)")
        oc = o.get("outcome", {})
        miss = [k for k in ("metric", "baseline", "accountable") if not oc.get(k)]
        if miss: warn.append(f"P2 · {i}: outcome without {', '.join(miss)} — needed at the Lane 0→A gate (C41)")
        if not o.get("stop_criteria"): warn.append(f"P17 · {i}: no stop criteria written — needed at the Lane 0→A gate")
        if not o.get("loop_three"): warn.append(f"P5 · {i}: no loop three named (who outside the build team looks, and how often)")
        ev = o.get("evidence", {}); gap = [k for k in ("eval_set", "error_analysis", "unit_cost", "fallback_provider") if not ev.get(k)]
        if gap: info.append(f"{i}: before the Lane A→B gate — {', '.join(gap)} (P3, P12, P13, P16)")
        if o["assessment"]["frame"] == "working": warn.append(f"{i}: the 12 Questions are a working frame; the toolkit wording is not in the model")
        if any(g["verdict"] == "fail" for g in o["assessment"]["gates"].values()): warn.append(f"{i}: an elimination gate fails — the use case stops")
    # readiness
    seen = set(); binds = {(o["instance"], o["sor_type"]): o for o, _ in by.get("binding", {}).values()}
    group_level = set(T.get("group_level_sor", []))
    for i, (o, p) in by.get("readiness", {}).items():
        k = (o["instance"], o["tool"])
        if k in seen: err.append(f"{p}: a second readiness for {o['tool']} in {o['instance']}")
        seen.add(k)
        if o["tool"] not in tools: err.append(f"{p}: tool {o['tool']} does not exist"); continue
        if o["instance"] not in objs: err.append(f"{p}: instance {o['instance']} does not exist")
        tl = tools[o["tool"]][0]
        if o.get("shortcut_open"):
            if not tl.get("shortcut"): err.append(f"{p}: opens a shortcut on {o['tool']}, which has no accepted shortcut (§8)")
            if o.get("ready_from") in ("L0", "A1") : err.append(f"{p}: a shortcut is only useful when the target is not ready in Lane A")
            if not (o["shortcut_open"].get("owner") and o["shortcut_open"].get("end_date")): warn.append(f"§8 · {i}: shortcut without an owner and an end date — set them at the Lane A gate")
        if o.get("ready_from") in ("L0", "A1"):
            for sor in tl.get("sor_types", []):
                b = binds.get(("inst.group" if sor in group_level else o["instance"], sor))
                if not b or b["current"]["label"] == "discovery":
                    warn.append(f"{i}: ready from {o['ready_from']}, but {sor} is {'unbound' if not b else 'still in discovery'} in this instance")

def main():
    objs = load_all(); err = []; warn = []
    for i, (t, d, o, path) in objs.items():
        for e in Draft202012Validator(SCHEMAS[t]).iter_errors(o):
            err.append(f"{path}: {'/'.join(map(str, e.path)) or '(object)'} — {e.message}")
        if not path.endswith(i + ".yaml"): err.append(f"{path}: file name must be the ID {i}")
        if not i.startswith(d["prefix"] + "."): err.append(f"{path}: ID must start with {d['prefix']}.")
        if t == "comment" and "#" in o.get("target", ""):
            ent, field = o["target"].split("#")
            if ent in objs and not any(field in re.split(r"\s*[/+]\s*", f["field"]) for f in objs[ent][2].get("key_fields", [])):
                err.append(f"{path}: {ent} has no field {field}")
        for r in refs(o):
            if r not in objs and not r.startswith("a360.merchant360"):
                err.append(f"{path}: points to {r}, which does not exist")
        if t in STEWARDED and o.get("owners", {}).get("steward") in (None, ""):
            warn.append(f"{i}: no steward (RD1)")
        if t in T["types"] and o.get("owners", {}).get("meaning_owner") in (None, "") :
            warn.append(f"{i}: no meaning owner (RD1)")
    # every value set named on a key field exists; every relation points to an entity
    for i, (t, d, o, path) in objs.items():
        if t == "entity":
            for f in o.get("key_fields", []):
                for v in f.get("value_sets", []):
                    if not v.startswith("vs.") and v != "local list": err.append(f"{path}: field {f['field']} names list '{v}' without an ID")
    info = []
    _br = [o for (t, d, o, p) in objs.values() if t == "bridge"]
    _open = [o["id"] for o in _br if not o.get("created_by")]
    if _open: warn.append(f"RD2 · {len(_open)} of {len(_br)} bridges do not say whether they are declared or matched, nor their overlap rule (to fill by the asset owners)")
    for o in _br:
        if o.get("bridge_kind") is None: err.append(f"{o['id']}: a bridge must say its kind (source-key or relationship)")
    deep_checks(objs, err, warn, info)
    # BL1: an owner scoped to a business line owns an object that applies to that business line (tags from tools/business_lines.py)
    from business_lines import business_lines, norm
    _bl = business_lines(objs)
    for i, (t, d, o, p) in objs.items():
        ob = norm((o.get("owners") or {}).get("business_line")) - {"Group"}
        if ob and _bl.get(i) and not ob <= set(_bl[i]):
            warn.append(f"BL1 · {i}: owner scoped to {', '.join(sorted(ob))}, but the object applies to {', '.join(_bl[i])}")
    info.append(f"business lines · {len(_bl)} objects tagged; " + ", ".join(f"{b}: {sum(1 for v in _bl.values() if b in v)}" for b in ("Benefits & Engagement", "Mobility", "Group")))
    by = {}
    for i, (t, *_ ) in objs.items(): by[t] = by.get(t, 0) + 1
    print("objects:", json.dumps(by))
    stew = sum(1 for w in warn if "steward" in w); mo = sum(1 for w in warn if "meaning owner" in w)
    print(f"errors: {len(err)} · warnings: {len(warn)} ({stew} without steward, {mo} without meaning owner)")
    for x in info: print("INFO ", x)
    # Without --warnings, only the summary warnings are shown; with it, every warning, each once.
    full = "--warnings" in sys.argv
    for w in warn:
        if full or w.startswith(("RD", "lists", "C46")): print("WARN ", w)
    for e in err[:50]: print("ERROR", e)
    return 1 if err else 0

if __name__ == "__main__": sys.exit(main())
