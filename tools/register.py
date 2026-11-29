"""Build the governance register (build/governance-register.yaml): one YAML to govern the design day to day.
Usage: python3 tools/register.py          (tools/export.py runs it)

It holds the principles (commandments, naming rules, standards, severities, certification score, gates), the owner roles,
and every entity, reference list, System of Record, primary asset, complex asset and question, each with its owners, its
links and its open governance items. Every line is read from the model; nothing is typed in. Never edit the file."""
import glob, json, os, sys
import yaml
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import validate as V
from business_lines import business_lines

ROOT = V.ROOT
OBJ = V.load_all()
BY = {}
for i, (t, d, o, p) in OBJ.items(): BY.setdefault(t, {})[i] = o
M = yaml.safe_load(open(os.path.join(ROOT, "build/canonical-model.yaml")))
FW = {}
for f in sorted(glob.glob(os.path.join(ROOT, "framework/*.yaml"))):
    x = yaml.safe_load(open(f)) or {}
    FW.update({"lane_gates": x.get("gates")} if "gates" in x else x)
LANGS = V.T.get("languages", ["en", "fr", "es", "pt"])
BL = business_lines(OBJ)

def name(i): return (OBJ.get(i, (None, None, {}))[2] or {}).get("name", i) if i else None
def owners(o):
    w = o.get("owners") or {}
    out = {"meaning_owner": w.get("meaning_owner"), "steward": w.get("steward")}
    if w.get("business_line"): out["business_line"] = w["business_line"]
    if w.get("consulted"): out["consulted"] = w["consulted"]
    return out
def gaps(o, extra=()):
    w, g = o.get("owners") or {}, []
    if not w.get("meaning_owner"): g.append("RD1: no meaning owner")
    if not w.get("steward"): g.append("RD1: no steward")
    return g + [x for x in extra if x]
def head(i, o):
    return {"id": i, "name": o.get("name"), "business_lines": BL.get(i, []), "status": o.get("status"), "release": o.get("release"), "owners": owners(o)}
def clean(d): return {k: v for k, v in d.items() if v not in (None, [], {}, "")}
def used_by(i):
    """Objects that read this one: lineage is read from what each object says it reads, never typed in."""
    out = []
    for j, (t, d, o, p) in OBJ.items():
        if t in ("proposal", "ruling", "release") or j == i: continue
        if i in V.refs(o): out.append(j)
    return sorted(out)

# ---------- principles ----------
standards = {}
for t in ("entity", "value-set"):
    for i, o in BY.get(t, {}).items():
        if o.get("standard"):
            standards.setdefault(o["standard"], []).append({"id": i, "conformance": o.get("conformance")})
principles = clean({
    "commandments": FW.get("commandments"),
    "admission_test": FW.get("admission_test"),
    "naming_rules": FW.get("naming_rules"),
    "system_of_record_rules": FW.get("sor_rules"),
    "record_states": FW.get("record_states"),
    "run_status": FW.get("run_status"),
    "severities": FW.get("severities"),
    "common_rules": M.get("common_rules"),
    "register_rules": M.get("register_rules"),
    "reference_value_rules": FW.get("value_sets"),
    "envelope": FW.get("envelope"), "primary_envelope": FW.get("primary_envelope"), "bridge_record": FW.get("bridge_record"),
    "external_reference": FW.get("external_reference"), "sor_external_reference": FW.get("sor_external_reference"),
    "groups_360": FW.get("groups_360"), "primary_asset_note": FW.get("note"),
    "binding_acceptance_checklist": FW.get("binding_acceptance_checklist"),
    "lane_gates": FW.get("lane_gates"),
    "certification_score": FW.get("certification_score"),
    "statuses": V.T.get("statuses"), "binding_labels": V.T.get("binding_labels"), "cadence_class": V.T.get("cadence_class"),
    "check_kinds": V.T.get("check_kinds"), "risk_tiers": V.T.get("tiers"), "languages": LANGS,
    "how_a_change_is_made": [
        "Comment anywhere, change through a proposal (governance/proposals), as a pull request whose body starts 'Proposal: prop.<id>'.",
        "New objects carry status proposed and release next. Only a ruling (governance/rulings) sets baseline or canonical.",
        "Owners are roles from the role list, never names. Every object needs a meaning owner and a steward before it is published (RD1).",
        "A valid code is never deleted or reused (RD2): it gets a valid_to date.",
        "One System of Record per role and instance. Integrations never write back to a source.",
        "Lineage is never typed in: it is read from what each object says it reads.",
        "Never edit build/: run tools/export.py. tools/validate.py must end with errors: 0."],
})
standards_list = [{"standard": s, "applies_to": sorted(x, key=lambda y: y["id"])} for s, x in sorted(standards.items())]
roles = [clean({"id": i, "name": o["name"], "kind": o.get("kind"), "scoped_by_business_line": o.get("scoped_by_business_line"),
                "definition": o.get("definition")}) for i, o in sorted(BY.get("role", {}).items())]

domains = [clean({**head(i, o), "family": o.get("family"), "definition": o.get("definition"), "why": o.get("why"),
                  "entities": sorted(e for e, eo in BY.get("entity", {}).items() if eo.get("domain") == i), "gaps": gaps(o)})
           for i, o in sorted(BY.get("domain", {}).items())]

# ---------- Systems of Record, with their bindings per instance ----------
binds = {}
for i, b in BY.get("binding", {}).items(): binds.setdefault(b["sor_type"], []).append((i, b))
systems_of_record = []
for i, o in sorted(BY.get("sor-type", {}).items()):
    bl = []
    for bi, b in sorted(binds.get(i, [])):
        c, t = b.get("current") or {}, b.get("target") or {}
        bl.append(clean({"binding": bi, "instance": b["instance"], "business_lines": BL.get(bi, []), "status": b.get("status"),
                         "current": clean({"system": name(c.get("system")), "pattern": c.get("pattern"), "freshness": c.get("freshness"), "label": c.get("label"),
                                           "end_date": c.get("end_date"), "migration_trigger": c.get("migration_trigger")}),
                         "target": clean({"system": name(t.get("system")), "pattern": t.get("pattern"), "freshness": t.get("freshness"), "confirmed": t.get("confirmed"), "basis": t.get("basis")}),
                         "gaps": [g for g in ["still in discovery" if c.get("label") == "discovery" else None,
                                              "no target system" if not t.get("system") else None, "no target pattern" if not t.get("pattern") else None,
                                              "no target freshness" if not t.get("freshness") else None] if g]}))
    systems_of_record.append(clean({**head(i, o), "key": o.get("key"), "group": o.get("group"), "domains": o.get("domains_text") or o.get("domains"),
                                    "masters": [name(e) for e in o.get("masters", [])] if isinstance(o.get("masters"), list) else o.get("masters"),
                                    "group_level": i in set(V.T.get("group_level_sor", [])),
                                    "played_by": sorted(name(s) for s, so in BY.get("system", {}).items() if any(p.get("sor_type") == i for p in so.get("plays", []))),
                                    "bindings": bl, "gaps": gaps(o)}))

# ---------- entities ----------
evt = {o["entity"]: (i, o) for i, o in BY.get("event-type", {}).items()}
rules_of = {}
for i, r in BY.get("rule", {}).items():
    for e in r.get("entities", []): rules_of.setdefault(e, []).append({"id": r["name"], "severity": r.get("severity"), "rule": r.get("rule")})
entities = []
for i, o in sorted(BY.get("entity", {}).items()):
    ev = evt.get(i)
    kf = [clean({"field": f["field"], "holds": f.get("holds"), "type": f.get("type"), "pii": f.get("pii"), "value_sets": f.get("value_sets")}) for f in o.get("key_fields", [])]
    entities.append(clean({**head(i, o), "label": "Canonical model · Entity",
                           "entity_kind": "group reference" if o.get("group") == "F" else "canonical entity",
                           "definition": o.get("definition"), "class": o.get("class"), "group": o.get("group"),
                           "domain": o.get("domain"), "system_of_record": o.get("generic_sor"), "declared_system": o.get("declared_sor"),
                           "business_line": o.get("business_line"), "standard": o.get("standard"), "conformance": o.get("conformance"),
                           "key_fields": kf, "relations": o.get("relations"), "rules": sorted(rules_of.get(i, []), key=lambda x: x["id"]),
                           "event": clean({"id": ev[0], "topic": ev[1].get("topic"), "transitions": [t.get("event") for t in ev[1].get("transitions", [])],
                                           "privacy": (ev[1].get("privacy") or {}).get("level")}) if ev else None,
                           "in_360s": o.get("assets"), "personal_data_fields": [f["field"] for f in kf if f.get("pii")],
                           "gaps": gaps(o, ["no rule guards it" if not rules_of.get(i) else None])}))

# ---------- reference lists ----------
reference_lists = []
for i, o in sorted(BY.get("value-set", {}).items()):
    dims, miss, n = [], 0, 0
    for d in o.get("dimensions", []):
        vals = []
        for v in d.get("values", []):
            lab = v.get("label") or {}
            miss += sum(1 for l in LANGS if not lab.get(l)); n += 1
            vals.append(clean({"code": v["code"], "label": clean({l: lab.get(l) for l in LANGS}), "parent": v.get("parent"),
                               "valid_from": v.get("valid_from"), "valid_to": v.get("valid_to"), "proposed": v.get("proposed")}))
        ext = bool(o.get("external"))
        dims.append(clean({"name": d.get("name"), "values_count": len(vals), "values": None if ext else vals}))
    reference_lists.append(clean({**head(i, o), "summary": o.get("summary"), "kind": o.get("kind"), "scope": o.get("scope"), "tier": o.get("tier"),
                                  "standard": o.get("standard"), "conformance": o.get("conformance"), "external": o.get("external"),
                                  "review_date": o.get("review_date"), "used_by": o.get("used_by_text"), "local_beneath": o.get("local_beneath"),
                                  "dimensions": dims,
                                  "gaps": gaps(o, ["RD1: no review date" if not o.get("review_date") else None,
                                                   f"RD4: {miss} labels missing of {n * len(LANGS)}" if miss and not o.get("external") else None])}))

# ---------- primary assets, with how each 360 resolves them ----------
in360 = {}
for ai, a in BY.get("asset-360", {}).items():
    for p in a.get("primary_assets", []):
        if p.get("primary_asset"): in360.setdefault(p["primary_asset"], []).append((ai, p))
cert = FW.get("certification_score") or {}
primary_assets = []
for i, o in sorted(BY.get("primary-asset", {}).items()):
    res = [clean({"asset_360": ai, "local_id": p.get("local_id"), "kind": p.get("kind"), "identity": p.get("identity"), "history": p.get("history"),
                  "resolution": p.get("resolution"), "coverage": p.get("coverage"), "example": p.get("example")}) for ai, p in in360.get(i, [])]
    primary_assets.append(clean({**head(i, o), "entity": o.get("entity"), "class": o.get("class"), "kind": o.get("kind"), "scope": o.get("scope"),
                                 "anchor": o.get("anchor"), "re_keyed_to": o.get("re_keyed_to"), "built_from": o.get("built_from"),
                                 "identity": o.get("identity"), "history": o.get("history"), "resolution": o.get("resolution"), "coverage": o.get("coverage"),
                                 "in_360s": o.get("assets"), "as_resolved_in_360s": res,
                                 "certification_score": "not scored yet" if cert.get("not_yet") else None,
                                 "used_by": [u for u in used_by(i) if u.startswith("ca.")],
                                 "gaps": gaps(o, ["no certification score" if cert.get("not_yet") else None])}))

# ---------- complex assets and questions ----------
complex_assets = [clean({**head(i, o), "asset_360": o.get("asset_360"), "counted_per": o.get("counted_per"), "coverage": o.get("coverage"),
                         "business_rules": o.get("business_rules"), "example": o.get("example"), "reads": o.get("reads"), "why": o.get("why"),
                         "gaps": gaps(o)}) for i, o in sorted(BY.get("complex-asset", {}).items())]
questions = []
for i, o in sorted(BY.get("question", {}).items()):
    f = o.get("freshness") or {}
    questions.append(clean({**head(i, o), "asset_360": o.get("asset_360"), "asked_by": o.get("asked_by"), "decision": o.get("decision"),
                            "example_answer": o.get("example_answer"), "reads": o.get("reads"), "freshness": f,
                            "systems_of_record": sorted(V.question_sources(OBJ, o)),
                            "gaps": gaps(o, ["F2: a freshness gap with no decision" if f.get("gap") and not f.get("decision") else None])}))

def tally(items): return {"objects": len(items), "with_open_items": sum(1 for x in items if x.get("gaps")),
                          "no_meaning_owner": sum(1 for x in items if not x["owners"].get("meaning_owner")),
                          "no_steward": sum(1 for x in items if not x["owners"].get("steward"))}
sections = {"domains": domains, "systems_of_record": systems_of_record, "entities": entities, "reference_lists": reference_lists,
            "primary_assets": primary_assets, "complex_assets": complex_assets, "questions": questions}
reg = {"register": clean({"title": "EDP 360 governance register", "release": M["meta"].get("version"), "date": M["meta"].get("date"),
                          "generated_by": "tools/register.py from the model; never edit this file",
                          "commit": os.environ.get("GITHUB_SHA", "")[:7] or None,
                          "how_to_use": ["Each object lists its owners (roles from roles:) and its open governance items (gaps:).",
                                         "business_lines: says which business lines an object applies to (Benefits & Engagement, Mobility, Group), read from the model by tools/business_lines.py; filter on it to map governance per business line. by_business_line: counts it.",
                                         "Change an object in the repository through a proposal, never here; this file is rebuilt on every export.",
                                         "summary: counts what is still open, section by section."]}),
       "summary": {k: tally(v) for k, v in sections.items()},
       "by_business_line": {b: {k: {"objects": sum(1 for x in v if b in x.get("business_lines", [])),
                                    "with_open_items": sum(1 for x in v if b in x.get("business_lines", []) and x.get("gaps"))}
                                for k, v in sections.items()} for b in ("Benefits & Engagement", "Mobility", "Group")},
       "principles": principles, "standards": standards_list, "roles": roles, **sections}
open(os.path.join(ROOT, "build/governance-register.yaml"), "w").write(
    "# EDP 360 governance register — generated by tools/register.py from the model. Do not edit: change the model and run tools/export.py.\n"
    + yaml.safe_dump(reg, sort_keys=False, allow_unicode=True, width=120))
print("build/governance-register.yaml · " + " · ".join(f"{len(v)} {k.replace('_', ' ')}" for k, v in sections.items()))
