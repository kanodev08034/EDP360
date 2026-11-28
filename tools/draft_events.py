"""Draft the event type of every entity that has none: its topic, its named transitions and the handling of its personal data.
Usage: python3 tools/draft_events.py            (writes objects/event-types/evt.<entity>.yaml; never overwrites a file)
Everything it writes is derived from the entity and carries status proposed and derived: true until a steward confirms it."""
import os, re, yaml
from validate import load_all, ROOT, T
O = load_all()
by = {}
for i, (t, d, o, p) in O.items(): by.setdefault(t, {})[i] = o
PUBLISHERS = {"sys.core360", "sys.core360-registry", "sys.model-repository"}   # EDP 360 itself plays these roles
published = {r["sor_type"] for s in PUBLISHERS if s in by["system"] for r in by["system"][s]["plays"]}

def slug(x): return x.split(".", 1)[1]

def handling(pii):
    """How a field's personal data travels on a topic, read from the entity's own pii note."""
    p = pii.lower()
    if "kept only in" in p or "pci" in p: return "withheld", "sensitive"
    if "sensitive" in p and "business-sensitive" not in p: return "tokenised", "sensitive"
    if "business-sensitive" in p: return "carried", "confidential"
    return "carried", "personal"

LEVEL = ["none", "personal", "confidential", "sensitive"]

def transitions(e):
    out = []
    for f in e["key_fields"]:
        if "lifecycle" not in f["type"] and f["field"] not in ("status", "state"): continue
        for v in f.get("value_sets", []):
            vs = by["value-set"].get(v)
            if not vs: continue
            dims = vs["dimensions"]
            dim = next((d for d in dims if d["name"] == e["name"]), dims[0] if len(dims) == 1 else None)
            if not dim: continue
            for c in dim["values"]:
                if c.get("valid_to"): continue
                out.append({"event": f"{slug(e['id'])}.{c['code'].lower().replace('_', '-')}", "name": f"{e['name']} {c['label']['en'].lower()}",
                            "field": f["field"], "value_set": v, **({"dimension": dim["name"]} if len(dims) > 1 else {}), "to": c["code"]})
    return out

def gaps(e, tr):
    g = []
    for f in e["key_fields"]:
        if ("lifecycle" in f["type"] or f["field"] in ("status", "state")) and "local list" in f.get("value_sets", []):
            g.append(f"{f['field']} has no group list yet, so its transitions cannot be named")
    return g

n = 0
for e in sorted(by["entity"].values(), key=lambda e: e["id"]):
    path = os.path.join(ROOT, "objects/event-types", f"evt.{slug(e['id'])}.yaml")
    if os.path.exists(path): continue
    sor = e["generic_sor"]
    fields, level = [], "none"
    for f in e["key_fields"]:
        if f.get("pii"):
            h, l = handling(f["pii"])
            fields.append({"field": f["field"], "handling": h, "basis": f["pii"]})
            level = max(level, l, key=LEVEL.index)
    tr = transitions(e)
    ow = {"meaning_owner": e["owners"].get("meaning_owner"), **({"business_line": e["owners"]["business_line"]} if e["owners"].get("business_line") else {}),
          **({"consulted": ["role.data-protection-officer"]} if level in ("personal", "sensitive") else {}), "steward": None}
    o = {"id": f"evt.{slug(e['id'])}", "type": "event-type", "name": f"{e['name']} changes", "status": "proposed", "release": "next", "owners": ow,
         "entity": e["id"], "sor_type": sor, "direction": "published by EDP 360" if sor in published else "from the source",
         "topic": ("{instance}." if sor not in T["group_level_sor"] else "group.") + f"{slug(sor)}.{slug(e['id'])}.v1",
         "key": "envelope record_id: source_system · source_instance · source_record_id",
         "payload": "the full record, its key fields, with the envelope",
         "change_kinds": ["created", "updated", "closed"], "transitions": tr,
         **({"gaps": gaps(e, tr)} if gaps(e, tr) else {}),
         "privacy": {"level": level, "fields": fields}, "derived": True, "proposal": "prop.events-and-integration-profiles",
         "source": f"drafted by tools/draft_events.py from {e['id']}"}
    yaml.safe_dump(o, open(path, "w"), sort_keys=False, allow_unicode=True, width=120); n += 1
print(f"{n} event types drafted")
