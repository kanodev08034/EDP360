"""The business lines each object applies to, read from the model; never typed in.
Usage: from business_lines import business_lines; BL = business_lines(objs)   ->  {object id: ["Benefits & Engagement", ...]}
       python3 tools/business_lines.py [id ...]                               prints the tags, or a count per type

One tag set for every object, in one vocabulary: "Benefits & Engagement", "Mobility", "Group".
Each type takes it from what it already says or links to:
  instance, binding, readiness  the instance                    entity            its business_line
  360 asset                     its business_line                event type        its entity
  primary asset                 its entity, its 360s or what it is built from       bridge            its 360
  complex asset, question       the owner's business line, else its 360
  System of Record              the instances it is bound in (Group when group-level)
  system                        the bindings it plays in, else its System-of-Record roles
  reference list                the entities whose fields use it, else Group
  rule                          its entities, else Group         tool              what it touches, else its domain
  domain                        its entities                     use case          its first instance
Terms, roles, patterns and governance files apply to the whole model and carry no tag."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

BE, MOB, GRP = "Benefits & Engagement", "Mobility", "Group"
ORDER = [BE, MOB, GRP]
NORM = {"Both": {BE, MOB}, "B&E": {BE}, BE: {BE}, MOB: {MOB}, "Group": {GRP}, f"{BE} · {MOB}": {BE, MOB}}
def norm(v): return set(NORM.get(v, set())) if isinstance(v, str) else set()
def ordered(s): return [x for x in ORDER if x in s]

def business_lines(objs):
    by = {}
    for i, (t, d, o, p) in objs.items(): by.setdefault(t, {})[i] = o
    out = {}
    def owner_bl(o): return norm((o.get("owners") or {}).get("business_line"))
    def get(i): return out.get(i, set())
    for i, o in by.get("instance", {}).items(): out[i] = norm(o.get("business_line")) or {GRP}
    for t in ("binding", "readiness"):
        for i, o in by.get(t, {}).items(): out[i] = set(get(o.get("instance")))
    for i, o in by.get("entity", {}).items(): out[i] = norm(o.get("business_line"))
    for i, o in by.get("asset-360", {}).items(): out[i] = norm(o.get("business_line")) or owner_bl(o)
    for i, o in by.get("event-type", {}).items(): out[i] = set(get(o.get("entity")))
    for i, o in by.get("primary-asset", {}).items():
        out[i] = (set(get(o.get("entity"))) or set().union(*[get(a) for a in (o.get("assets") or {})] or [set()])
                  or set().union(*[get(e) for e in (o.get("built_from") or [])] or [set()]))
    for i, o in by.get("bridge", {}).items(): out[i] = set(get(o.get("asset_360"))) or set().union(*[get(e) for e in o.get("entities", [])] or [set()])
    for t in ("complex-asset", "question"):
        for i, o in by.get(t, {}).items(): out[i] = owner_bl(o) or set(get(o.get("asset_360")))
    group_level = set()
    try:
        from validate import T
        group_level = set(T.get("group_level_sor", []))
    except Exception: pass
    for i, o in by.get("sor-type", {}).items():
        s = set().union(*[get(b) for b, bo in by.get("binding", {}).items() if bo.get("sor_type") == i] or [set()])
        out[i] = s | ({GRP} if i in group_level else set())
    for i, o in by.get("system", {}).items():
        s = set().union(*[get(b) for b, bo in by.get("binding", {}).items()
                          if i in ((bo.get("current") or {}).get("system"), (bo.get("target") or {}).get("system"))] or [set()])
        out[i] = s or set().union(*[get(p.get("sor_type")) for p in o.get("plays", [])] or [set()])
    users = {}
    for e, eo in by.get("entity", {}).items():
        for f in eo.get("key_fields", []):
            for v in f.get("value_sets") or []: users.setdefault(v, set()).update(get(e))
    for i, o in by.get("value-set", {}).items(): out[i] = users.get(i) or owner_bl(o) or {GRP}
    for i, o in by.get("rule", {}).items(): out[i] = set().union(*[get(e) for e in o.get("entities", [])] or [set()]) or {GRP}
    for i, o in by.get("domain", {}).items():
        out[i] = set().union(*[get(e) for e, eo in by.get("entity", {}).items() if eo.get("domain") == i] or [set()])
    for i, o in by.get("tool", {}).items():
        out[i] = set().union(*[get(x.get("object")) for x in o.get("touches", [])] or [set()]) or set(get(o.get("domain")))
    for i, o in by.get("use-case", {}).items():
        out[i] = set(get(o.get("first_instance"))) or owner_bl(o)
    return {i: ordered(s) for i, s in out.items()}

if __name__ == "__main__":
    import collections, validate as V
    objs = V.load_all(); BL = business_lines(objs)
    if sys.argv[1:]:
        for i in sys.argv[1:]: print(f"{i}: {' · '.join(BL.get(i, [])) or '—'}")
    else:
        c = collections.defaultdict(collections.Counter)
        for i, tags in BL.items(): c[objs[i][0]][" · ".join(tags) or "no tag"] += 1
        for t in sorted(c): print(f"{t:<16} " + "  ".join(f"{k}: {n}" for k, n in sorted(c[t].items())))
