"""Build the release files from the objects: the canonical-model YAML, the questions, the lineage graph,
and the projections the catalogue receives (glossary, reference lists, metric definitions).
Usage: python3 tools/export.py   → build/canonical-model.yaml · build/questions.yaml · build/lineage.json · build/catalogue/ · build/explorer.html · build/governance-register.yaml · build/value-chain.html"""
import os, json, yaml
from validate import load_all, ROOT, refs, T
O = load_all()
by = {}
for i, (t, d, o, p) in O.items(): by.setdefault(t, {})[i] = o
NAME = {i: o["name"] for i, (t, d, o, p) in O.items()}
NAME["a360.merchant360"] = "Merchant360"   # named on entities; no design yet
def n(i): return NAME.get(i, i)
def ns(lst): return [n(x) for x in lst]
fw = {}
for f in sorted(os.listdir(os.path.join(ROOT, "framework"))):
    fw.update(yaml.safe_load(open(os.path.join(ROOT, "framework", f))))

def sev(o):
    s = o["severity"] + (f" ({o['checked_at']})" if o.get("checked_at") else "")
    return s + (f" → {o['escalates_to']}" if o.get("escalates_to") else "")

def owner_text(ow):
    """A role and its business line, as the release file shows it."""
    if not ow or not ow.get("meaning_owner"): return None
    t = n(ow["meaning_owner"]) + (f" — {ow['business_line']}" if ow.get("business_line") not in (None, "each") else "")
    t += "".join(f", with {n(c)}" for c in ow.get("consulted", []))
    return t + (f" ({ow['note']})" if ow.get("note") else "")

def cut(o, keys): return {k: o[k] for k in keys if k in o}

ents = {}
for o in by["entity"].values():
    e = cut(o, ["definition", "group", "class"]); e["domain"] = n(o["domain"]); e["generic_sor"] = by["sor-type"][o["generic_sor"]]["key"]
    e.update(cut(o, ["declared_sor"])); e["assets"] = {n(k): v for k, v in o.get("assets", {}).items()}
    e.update(cut(o, ["business_line"]))
    e["key_fields"] = [{**{k: v for k, v in f.items() if k != "value_sets"}, **({"value_sets": ns(f["value_sets"])} if f.get("value_sets") else {})} for f in o["key_fields"]]
    e["relations"] = [{**r, "to": n(r["to"])} for r in o.get("relations", [])]
    e.update(cut(o, ["tags", "standard", "conformance", "conformance_gap"]))
    ents[o["name"]] = e
rules = {"domain": {}, "common": [], "register": []}
for o in by["rule"].values():
    r = {"id": o["name"], "rule": o["rule"], "severity": sev(o)}
    if o["rule_family"] == "domain":
        r.update(cut(o, ["kind", "bundle", "effect", "tags", "decision"])); rules["domain"].setdefault(o["domain"], []).append(r)
    else: rules[o["rule_family"]].append(r)
order = lambda r: [int(x) if x.isdigit() else x for x in r["id"].replace("RD", "").replace("U", "").split(".")]
domain_rules = {}
for i, o in by["domain"].items():
    if not o.get("rule_scope"): continue
    rs = o["rule_scope"]
    domain_rules[o["name"]] = {"entities": ns(rs["entities"]), "delivered_by": rs["delivered_by"],
                               "rules": sorted(rules["domain"].get(i, []), key=order), "bindings_to_check": rs["bindings_to_check"], **cut(rs, ["note"])}
pa_per = [{"name": o["name"], "entity": n(o["entity"]), **cut(o, ["class", "kind", "anchor"]), "assets": {n(k): v for k, v in o.get("assets", {}).items()},
           **cut(o, ["tags", "re_keyed_to", "versioning"])} for o in by["primary-asset"].values() if o["scope"] == "per-entity"]
pa_x = [{"name": o["name"], **cut(o, ["kind"]), "built_from": ns(o["built_from"]),
         **cut(o, ["identity", "history", "resolution", "common_fields", "coverage"]), "owners": owner_text(o["owners"]), **cut(o, ["assets", "tags"])}
        for o in by["primary-asset"].values() if o["scope"] == "across-entities"]
a360 = {}
for i, o in by["asset-360"].items():
    k = i.split(".", 1)[1]
    prim = []
    for u in o["primary_assets"]:
        if "bridge" in u:
            b = by["bridge"][u["bridge"]]
            prim.append({"id": u["local_id"], "name": b["name"], "kind": "Bridge", **cut(b, ["key", "decides"]), "entities": ns(b.get("entities", [])),
                         **cut(b, ["example", "tags", "systems_of_record"]), **cut(u, ["reuses"])})
        else:
            prim.append({"id": u["local_id"], **{f: u[f] for f in ("name", "kind", "summary", "identity", "history", "resolution", "coverage") if f in u}, "owners": owner_text(u.get("owners")),
                         "entities": ns(u.get("entities", [])), **cut(u, ["example", "systems_of_record", "tags", "reuses"])})
    loc = {}
    for u in o["primary_assets"]:
        loc[u.get("bridge") or u.get("primary_asset") or tuple(u.get("value_sets", []))] = u["local_id"]
    def local(reads, cas):
        out, j = [], 0
        while j < len(reads):
            r = reads[j]
            if r.startswith("vs."):
                key = max((kk for kk in loc if isinstance(kk, tuple) and list(reads[j:j + len(kk)]) == list(kk)), key=len)  # longest list group
                out.append(loc[key]); j += len(key); continue
            out.append(cas.get(r) or loc[r]); j += 1
        return out
    cas = {c["id"]: c["local_id"] for c in by["complex-asset"].values() if c["asset_360"] == i}
    cx = [{"id": c["local_id"], "name": c["name"], "business_rule": " ".join(b["text"] for b in c["business_rules"]), "business_rules": [b["text"] for b in c["business_rules"]],
           **cut(c, ["counted_per"]), "owner": owner_text(c["owners"]), **cut(c, ["coverage", "example"]), "reads": c.get("reads_text", []),
           "reads_ids": local(c["reads"], cas), **cut(c, ["tags", "why"])} for c in by["complex-asset"].values() if c["asset_360"] == i]
    a360[k] = {"name": o["name"], **cut(o, ["business_line", "purpose"]), "complex_assets": cx, "primary_assets": prim, **cut(o, ["tags", "group", "anchor", "instances", "identity"])}

model = {"meta": fw["meta"], "commandments": fw["commandments"], "admission_test": fw["admission_test"], "naming_rules": fw["naming_rules"],
 "domains": {o["name"]: {**cut(o, ["definition", "family", "family_definition"]), "meaning_owner": owner_text(o["owners"]), **cut(o, ["client360_bundle", "why", "tags", "mcp_server"])} for o in by["domain"].values()},
 "generic_systems_of_record": {"rules": fw["sor_rules"], "types": {o["key"]: {"name": o["name"], "group": o["group"], "masters": ns(o["masters"]), "domains": o.get("domains_text", ""), **cut(o, ["tags"])} for o in by["sor-type"].values()}, "external_reference": fw["sor_external_reference"]},
 "entities": ents, "value_sets": fw["value_sets"], "envelope": fw["envelope"], "primary_envelope": fw["primary_envelope"], "bridge_record": fw["bridge_record"], "external_reference": fw["external_reference"],
 "severities": fw["severities"], "run_status": fw["run_status"], "record_states": fw["record_states"], "common_rules": rules["common"],
 "reference_framework": [{"value_set": o["name"], "values": o["summary"], "scope": o["scope"], "used_by": o.get("used_by_text", ""), "tier": o["tier"],
                          **cut(o, ["kind", "tags", "standard", "conformance", "conformance_gap"])} for o in by["value-set"].values()],
 "glossary": [{"term": o["name"], **cut(o, ["group", "plain", "example", "not"])} for o in by["term"].values()],
 "register_rules": rules["register"],
 "bundles": {o["name"]: {"sor_role": by["sor-type"][o["sor_role"]]["key"], "entities": ns(o["entities"]), "bundle_rules": ns(o.get("rules", [])), **cut(o, ["why"])} for o in by["bundle"].values()},
 "entities_alone": fw["entities_alone"], "domain_rules": domain_rules,
 "checks_across_sources": [{"family": o["name"], "example": o["example"], "outcome": o["outcome"]} for o in by["check"].values()],
 "binding_acceptance_checklist": fw["binding_acceptance_checklist"], "products": fw["products"],
 "primary_assets": {"note": fw["note"], "per_entity": pa_per, "across_entities": pa_x}, **cut(fw, ["certification_score"]), "assets_360": a360, **cut(fw, ["groups_360"])}
os.makedirs(os.path.join(ROOT, "build"), exist_ok=True)
yaml.safe_dump(model, open(os.path.join(ROOT, "build/canonical-model.yaml"), "w"), sort_keys=False, allow_unicode=True, width=200)
qs = [{"id": o["id"], "question": o["name"], "asset_360": n(o["asset_360"]), "asked_by": o.get("asked_by"), "decision": o.get("decision"),
       "reads": ns(o["reads"])} for o in by["question"].values()]
yaml.safe_dump({"questions": qs}, open(os.path.join(ROOT, "build/questions.yaml"), "w"), sort_keys=False, allow_unicode=True, width=200)
edges = [{"from": i, "to": r, "via": t} for i, (t, d, o, p) in O.items() if t in ("question", "complex-asset", "primary-asset", "bridge", "entity", "bundle", "sor-type")
         for r in dict.fromkeys(refs(o)) if r in O and O[r][0] in ("complex-asset", "primary-asset", "bridge", "entity", "value-set", "sor-type", "domain")]
json.dump({"nodes": {i: {"type": t, "name": o["name"]} for i, (t, d, o, p) in O.items() if t in by and t not in ("proposal", "ruling", "release")}, "edges": edges},
          open(os.path.join(ROOT, "build/lineage.json"), "w"), ensure_ascii=False, indent=0)
# projections for the catalogue: it receives them, it does not author them
os.makedirs(os.path.join(ROOT, "build/catalogue"), exist_ok=True)
json.dump([{"guid": o["id"], "name": o["name"], "definition": o.get("plain"), "example": o.get("example"), "not": o.get("not"), "release": o["release"]}
           for o in by["term"].values()], open(os.path.join(ROOT, "build/catalogue/glossary.json"), "w"), ensure_ascii=False, indent=1)
json.dump([{"id": o["id"], "name": o["name"], "summary": o["summary"], "dimensions": o["dimensions"], "external": o.get("external"), "scope": o["scope"], "tier": o["tier"], "standard": o.get("standard"),
            "owner": owner_text(o["owners"]), "steward": n(o["owners"].get("steward")) if o["owners"].get("steward") else None, "release": o["release"]}
           for o in by["value-set"].values()], open(os.path.join(ROOT, "build/catalogue/reference-lists.json"), "w"), ensure_ascii=False, indent=1)
json.dump([{"id": o["id"], "name": o["name"], "asset_360": n(o["asset_360"]), "definition": " ".join(b["text"] for b in o["business_rules"]), "grain": o.get("counted_per"),
            "owner": owner_text(o["owners"]), "release": o["release"]} for o in by["complex-asset"].values()],
          open(os.path.join(ROOT, "build/catalogue/metric-definitions.json"), "w"), ensure_ascii=False, indent=1)
# ---------- quality checks: written in rules, and derived from the model ----------
SEV = {r["name"]: r["severity"] for r in by["rule"].values()}
qc = []
for r in by["rule"].values():
    for c in r.get("checks", []):
        qc.append({"id": f"{r['id']}#{c['n']}", "rule": r["id"], "kind": c["kind"], "severity": r["severity"], "checked_at": r.get("checked_at") or "run",
                   "targets": c["targets"], "text": c["text"], "origin": "written", "targets_derived": c.get("derived", False)})
for e in by["entity"].values():
    for f in e["key_fields"]:
        tgt = f"{e['id']}#{f['field']}"
        if "key" in f["type"]:
            qc.append({"id": f"derived.{e['id']}#{f['field']}.unique", "kind": "uniqueness", "severity": "quarantine", "checked_at": "run", "targets": [tgt],
                       "text": f"{f['field']} is set and unique in the instance.", "origin": "derived from the key field", "severity_basis": "GC, 30 Oct 2026 (decision 4 A)"})
        if "required" in f["type"]:
            qc.append({"id": f"derived.{e['id']}#{f['field']}.required", "kind": "completeness", "severity": SEV.get("U1", "block"), "checked_at": "run", "targets": [tgt],
                       "text": f"{f['field']} is set.", "origin": "derived from 'required'", "implements": "rule.u1"})
        for v in f.get("value_sets", []):
            if v.startswith("vs."):
                qc.append({"id": f"derived.{e['id']}#{f['field']}.in.{v}", "kind": "validity", "severity": SEV.get("U6", "quarantine"), "checked_at": "run", "targets": [tgt, v],
                           "text": f"{f['field']} holds a code of {n(v)}, by version; an unmapped code is held.", "origin": "derived from the reference list", "implements": "rule.u6"})
    for rel in e.get("relations", []):
        tgt = f"{e['id']}#{rel['field']}" if rel.get("field") else e["id"]
        qc.append({"id": f"derived.{e['id']}.{rel.get('field') or 'link'}.to.{rel['to']}", "kind": "reference", "severity": SEV.get("U11", "quarantine"), "checked_at": "run",
                   "targets": [tgt, rel["to"]], "text": f"points to an existing {n(rel['to'])}; across source instances this is bridge work at Primary.", "origin": "derived from the relation", "implements": "rule.u11"})
json.dump({"checks": qc}, open(os.path.join(ROOT, "build/quality-checks.json"), "w"), ensure_ascii=False, indent=1)

# ---------- reference values, flat: one row per code ----------
rows = [{"value_set": o["id"], "list": o["name"], "dimension": d["name"], "code": v["code"], "parent": v.get("parent"), **{f"label_{l}": v["label"].get(l) for l in T["languages"]},
         "valid_from": v["valid_from"], "valid_to": v["valid_to"], "proposed": bool(v.get("proposed"))} for o in by["value-set"].values() for d in o["dimensions"] for v in d["values"]]
json.dump(rows, open(os.path.join(ROOT, "build/reference-values.json"), "w"), ensure_ascii=False, indent=1)

# ---------- one mapping sheet per instance: the System-of-Record roles, current and target ----------
import csv
os.makedirs(os.path.join(ROOT, "build/bindings"), exist_ok=True)
COLS = ["binding", "role", "masters", "current_system", "current_platform_instance", "current_pattern", "current_freshness", "current_label", "current_end_date",
        "current_migration_trigger", "target_system", "target_pattern", "target_freshness", "target_by", "target_basis", "candidates", "owner"]
for inst in by.get("instance", {}).values():
    with open(os.path.join(ROOT, f"build/bindings/{inst['id']}.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, COLS); w.writeheader()
        for b in sorted((b for b in by.get("binding", {}).values() if b["instance"] == inst["id"]), key=lambda b: b["sor_type"]):
            c, t = b["current"], b["target"]
            w.writerow({"binding": b["id"], "role": n(b["sor_type"]), "masters": " · ".join(ns(b["entities"])), "current_system": n(c["system"]) if c["system"] else "",
                        "current_platform_instance": c.get("platform_instance") or "", "current_pattern": n(c["pattern"]) if c["pattern"] else "",
                        "current_freshness": c.get("freshness") or "", "current_label": c["label"], "current_end_date": c.get("end_date") or "",
                        "current_migration_trigger": c.get("migration_trigger") or "", "target_system": n(t["system"]) if t["system"] else "",
                        "target_pattern": n(t["pattern"]) if t["pattern"] else "", "target_freshness": t.get("freshness") or "", "target_by": t.get("by") or "",
                        "target_basis": t.get("basis") or "", "candidates": " · ".join(ns(b.get("candidates", []))), "owner": owner_text(b["owners"]) or ""})
# ---------- events: the catalogue, and one topic list per instance ----------
evts = sorted(by.get("event-type", {}).values(), key=lambda o: o["id"])
yaml.safe_dump({"event_types": [{"id": o["id"], "entity": n(o["entity"]), "role": n(o["sor_type"]), **cut(o, ["direction", "topic", "key", "change_kinds"]),
                                 "transitions": [{"event": t["event"], "name": t["name"], "to": t["to"]} for t in o["transitions"]],
                                 "privacy": o["privacy"]["level"], **cut(o, ["status", "gaps"])} for o in evts]},
               open(os.path.join(ROOT, "build/event-catalogue.yaml"), "w"), sort_keys=False, allow_unicode=True, width=200)
os.makedirs(os.path.join(ROOT, "build/topics"), exist_ok=True)
evt_of = {o["entity"]: o for o in evts}
BL = {"B&E": "Benefits & Engagement", "Mobility": "Mobility"}   # an entity of one business line has no topic in the other's instance (commandment 7)
def in_line(e, inst): return not inst.get("business_line") or BL.get(by["entity"][e]["business_line"], inst["business_line"]) == inst["business_line"]
n_topics = 0
for inst in by.get("instance", {}).values():
    with open(os.path.join(ROOT, f"build/topics/{inst['id']}.csv"), "w", newline="") as fh:
        w = csv.DictWriter(fh, ["topic", "event_type", "entity", "role", "binding", "direction", "privacy", "transitions", "status"]); w.writeheader()
        for b in sorted((b for b in by.get("binding", {}).values() if b["instance"] == inst["id"]), key=lambda b: b["sor_type"]):
            for e in b["entities"]:
                o = evt_of.get(e)
                if not o or not in_line(e, inst): continue
                w.writerow({"topic": o["topic"].replace("{instance}", inst["id"].split(".", 1)[1]), "event_type": o["id"], "entity": n(e), "role": n(b["sor_type"]),
                            "binding": b["id"], "direction": o["direction"], "privacy": o["privacy"]["level"],
                            "transitions": " · ".join(t["event"] for t in o["transitions"]), "status": o["status"]}); n_topics += 1
print(f"{len(evts)} event types · {n_topics} topics across {len(by.get('instance', {}))} instances")
print(f"{len(qc)} quality checks · {len(rows)} reference values · {len(by.get('instance', {}))} mapping sheets")
print(f"build/canonical-model.yaml · {len(qs)} questions · {len(edges)} lineage edges")
# the Explorer reads the model file just written, so it is built last
import subprocess, sys
subprocess.run([sys.executable, os.path.join(ROOT, "tools/explorer.py")], check=True)
subprocess.run([sys.executable, os.path.join(ROOT, "tools/register.py")], check=True)
subprocess.run([sys.executable, os.path.join(ROOT, "tools/valuechain.py")], check=True)
