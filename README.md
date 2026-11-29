# EDP 360 canonical model — model as code

One file per object. Every object has a stable ID, a status, owners taken from the role list, and a release. The model YAML, the questions, the lineage and the catalogue projections are **built** from these files; nobody edits them by hand.

**The current release is the V1 Baseline** (2026-11-28): `governance/releases/rel.v1-baseline.yaml`, decided by GC in `rul.v1-baseline`. It is the first version of the model. Every object is baseline, and every reference value is valid from 2026-11-28. Earlier releases are not kept in the files; the git history holds them.

**Every object is mastered here.** Unity Catalog, UC Metrics and the Atlan glossary receive projections from each release (`build/catalogue/`). This rests on the model-as-code decision in `rul.v1-baseline` and needs the Design Authority's amendment of B5a.

## What is in here

| Folder | Object type | ID | Mastered in |
|---|---|---|---|
| `objects/domains` | Domain (13) | `dom.d06` | Git |
| `objects/sor-types` | Generic System of Record (39) | `sor.ev-charging` | Git |
| `objects/entities` | Entity, with its key fields and relations (95) | `ent.evse` | Git |
| `objects/value-sets` | Reference list (116) | `vs.evse-status` | Git — projected to the catalogue |
| `objects/rules` | Domain, common and register rules, with severity (138) | `rule.d13-4`, `rule.u8`, `rule.rd10` | Git |
| `objects/checks` | Checks across sources (7) | `chk.money-reconciles` | Git |
| `objects/bundles` | Bundle (10) | `bnd.billing` | Git |
| `objects/primary-assets` | Primary asset (98) | `pa.vehicle` | Git |
| `objects/bridges` | Bridge (46) | `brg.bv1` | Git |
| `objects/complex-assets` | Complex asset, with its business rules (101) | `ca.fv_tco` | Git — certified ones projected to UC Metrics |
| `objects/questions` | Business question (51) | `q.qv_top10` | Git |
| `objects/assets-360` | 360 asset (6) | `a360.vehicle360` | Git |
| `objects/glossary` | Glossary term (45) | `term.system-of-record-sor` | Git — projected to the Atlan glossary |
| `objects/roles` | Owner role (19) | `role.bl-data-owner` | Git |
| `objects/crosswalks` | Crosswalk: one source's codes to one list's codes, by version | `xw.evse-status.mobility.ev-charging` | Git |
| `objects/systems` | System: a product that can play System-of-Record roles (35) | `sys.paytech` | Git |
| `objects/integration-patterns` | Integration pattern (6) | `pat.event-stream` | Git |
| `objects/event-types` | Event type: one per entity — its topic, named transitions and personal data (95) | `evt.client-contract` | Git |
| `instances/` | Instance: one business line — its country set when a business unit takes it up — or the group (4) | `inst.mobility` | Git |
| `instances/bindings` | Binding: who plays each System-of-Record role in an instance, now and as target (63) | `bind.mobility.transaction-processing` | Git |
| `objects/tools` | Tool: one action of a domain product, named in Edenred language, at one tier, with what it reads or writes and the System-of-Record roles behind it (48) | `tool.active-client-status` | Git |
| `objects/use-cases` | Use case: an experience product's intent, 12 Questions, journeys (the expected path), outcome and stop criteria (1) | `uc.sparky-sales` | Git |
| `instances/readiness` | Readiness: from which lane step a tool's source answers in one instance, and which shortcut is open (24) | `rdy.mobility.identify-client-or-prospect` | Git |
| `framework/` | Doctrine kept whole: commandments, envelope, severities, run status… | — | Git |
| `governance/` | Comments, proposals, rulings, releases | `cmt.`, `prop.`, `rul.`, `rel.` | Git |

`types.yaml` lists every type, its folder, where it is mastered and what it must carry. `schemas/` holds one JSON Schema per type.

## Naming

Every entity, field and reference list follows one convention, set out in `framework/naming-rules.yaml` and published in the model file as `naming_rules`. A name reads on its own, out of its context: `client_invoice_status`, not `status`; `Client Invoice`, not `Invoice`. A reference to another entity ends with `_ref`; an identifier issued outside the model ends with `_key`; a timestamp ends with `_at`, a date with `_date`. One field per name, never two under a slash.

## Reference lists are codes, not text

Each list holds one or more **dimensions** (a list like *Consent purpose and channel* has two), and each dimension holds **values**: a code, a label in the group's four languages, a parent where the list is a group frame, and validity dates. A list that follows a standard keeps the standard's codes (OCPI, UNTDID 1001, UN/CEFACT); a list that *is* a standard (ISO 3166, ISO 4217, ISO 18245) is held as `external`, pinned to a version, not copied. A code is never deleted or reused (RD2): it gets a `valid_to` date.

**Proposed values.** In V1 every value is valid, from 2026-11-28. A value added later is proposed — from the standard where there is one, otherwise from the canon's notes or usual industry practice — and carries `proposed: true` and no validity date. The list says where its proposals come from (`proposal_basis`). A ruling accepts them: `tools/accept_values.py rul.<id> vs.<list>` removes the flag and makes them valid from the ruling's date. Proposed values are kept out of the release model file and are flagged in the catalogue projection. Each source's own codes reach the list through a **crosswalk**, one target per source code and version (RD6).

## Quality checks and business rules

Every written rule is split into **checks**, one per clause, each with a kind (completeness, validity, reference, uniqueness, consistency, timeliness, reconciliation, privacy, policy) and the entities and fields it guards. These targets were derived from the wording and carry `derived: true` until a steward confirms them. The build adds the checks the model implies: every coded field holds a code of its list (U6), every relation points to an existing record (U11), every key is set and unique. `tools/checks.py ent.evse#status` lists everything that guards a field.

The business rules of each Complex asset are numbered, typed (calculation, attribution, filter, threshold, scope, privacy) and flagged when they state their as-of date.

## Systems, instances and integration

A **binding** says, for one instance and one System-of-Record role, which system plays it **now** and which should play it as the **target**, with the integration pattern and the freshness class of each. The current one may be tactical: it is then labelled *transitional*, with an end date or a migration trigger. A manual load is never a target; a batch extract needs a written justification. The build writes one mapping sheet per instance (`build/bindings/<instance>.csv`), for the business unit to fill at SCOPE; `tools/import_bindings.py` brings it back.

## Events and topics

Every entity has one **event type**, and one topic per instance: `<instance>.<role>.<entity>.v<n>` (`mobility.transaction-processing.transaction.v1`); a group-level role publishes on `group.…`. The instance comes first, so access is granted by prefix and a business line never reads another's topics (commandment 7); the instance is the business line, whatever country takes it up; no vendor name appears (commandment 1). The key is the envelope's record ID; the message is the full record with the envelope and a change kind — created, updated, closed. **Named transitions** (`client-contract.activated`, `card.blocked`) are the codes of the entity's status list, so a transition exists only when its code does. Personal data travels as the entity's `pii` notes say: carried, tokenised, or withheld (a field kept only in the Core Issuing & Payments Platform never reaches a topic). The build writes the catalogue (`build/event-catalogue.yaml`) and one topic list per instance (`build/topics/<instance>.csv`).

A **system's default integration** is the standard way it is integrated, whatever role it plays: Salesforce (Change Data Capture into Kafka, Bulk API full runs, Data360 zero copy), Jira and Confluence & SharePoint (connector sync, webhooks where a consumer needs it now). A binding takes the default unless it records an exception.

## The rules of the road

1. **Comment anywhere, change through a proposal.** Anyone can comment on an object in the lineage assistant. The comments are imported here (`tools/import_comments.py`), each pinned to an object ID.
2. **A proposal is a pull request.** It names its targets and the comments it answers.
3. **Only a ruling sets `baseline` or `canonical`.** GC or the Design Authority rules; the ruling is a file in `governance/rulings`, and the pull request says `Ruling: rul.<id>`. The merge gate refuses otherwise.
4. **Nothing is edited in the catalogue.** A list, a term or a metric definition changes here; the next release projects it.
5. **Owners are roles, never names.** `owners.meaning_owner` and `owners.steward` must be IDs from `objects/roles`, with a business line where the role is scoped by one. The merge gate refuses any other value.
6. **Every object needs a meaning owner and a steward before it is published (RD1).** Today these are the main warnings.
7. **Lineage is never typed in.** It is read from what each object says it reads.
8. **A code is never deleted (RD2).** The merge gate refuses a pull request that removes one.
9. **One System of Record per role and instance.** Two bindings for the same role in one instance are refused.

## Tools

```
pip install pyyaml jsonschema
python3 tools/validate.py              # shapes, IDs, references; --warnings lists missing owners
python3 tools/export.py                # model YAML, questions, lineage, quality checks, reference values, mapping sheets, catalogue/
python3 tools/lineage.py ent.evse      # what it serves, where it comes from
python3 tools/import_comments.py comments.csv
python3 tools/checks.py ent.evse#status          # the quality checks that guard a field
python3 tools/accept_values.py rul.<id> vs.opportunity-stage   # accept proposed values after a ruling
python3 tools/crosswalk_sheet.py vs.evse-status bind.mobility.ev-charging
python3 tools/import_crosswalk.py <sheet.csv> vs.evse-status bind.mobility.ev-charging 1
python3 tools/import_bindings.py build/bindings/inst.mobility.csv
python3 tools/check_pr.py --changed <files> --body <pr.txt>
python3 tools/draft_events.py           # draft the event type of every entity that has none; never overwrites
python3 tools/explorer.py               # build/explorer.html, the Explorer page; export.py runs it
python3 tools/register.py               # build/governance-register.yaml, the governance register; export.py runs it
python3 tools/business_lines.py [id]    # the business lines each object applies to, read from the model
python3 tools/valuechain.py             # build/value-chain.html, the value chain for newcomers; export.py runs it
```

`build/canonical-model.yaml` is the release model file of the V1 Baseline, built from the objects.

## The Explorer

`build/explorer.html` is the EDP 360 Explorer: one page that walks from each business question back to the systems that hold the data, for data product owners and engineers. `tools/explorer.py` builds it from the model on every export, so it always shows the release in `framework/meta.yaml`. Never edit the page. Its app code is `tools/templates/explorer.html`. The few words the model does not hold — personas, plain-English descriptions, the narration of the walk-throughs — are in `tools/templates/explorer-copy.json`, keyed by object IDs; copy whose ID no longer exists is left out and named in the build output. A 360 with no question yet is not shown. In CI the page is stamped with the commit.

## The value chain page

`build/value-chain.html` explains EDP 360 to someone who knows neither the data nor the systems: the six steps from System of Record to question, told with one Client360 and one Vehicle360 question, then the canonical model, reference lists, global and local, and metadata for people and agents. `tools/valuechain.py` builds it from the model on every export: questions, Systems of Record, entities and field names, identity rules, bridges, business rules, owners, freshness, list codes, standards, programs and software, counts. `tools/templates/value-chain-copy.yaml` keeps only the people, invented records and numbers, and the narration; copy that points to something the model does not hold is left out and named in the build output. Never edit the page.

## The governance register

`build/governance-register.yaml` is one YAML to govern the design day to day. It holds the principles (commandments, naming rules, System-of-Record rules, severities, register and common rules, envelopes, lane gates, the certification score), every standard with the objects that follow it, the owner roles, and every domain, System of Record (with its bindings per instance), entity, reference list (with its codes and labels), primary asset, complex asset and question. Each object lists its owners and its open governance items (`gaps`); `summary` counts them. `tools/register.py` builds it on every export. Never edit it: change the model.

**Business lines.** Every object carries `business_lines`: Benefits & Engagement, Mobility, Group, or several. The tag is never typed in. `tools/business_lines.py` reads it from what each object already says or links to — an entity's own business line, a question's owner or 360, the instances a System of Record is bound in, the entities that use a list — so a filter on it maps the governance of one business line. `by_business_line` counts objects and open items per business line. The validator warns (BL1) when an owner scoped to one business line owns an object that does not apply to it.

## Agentic lineage

Data lineage starts from a source. Agentic lineage starts from an action: **use case → journey → domain → tool (tier) → asset or entity → System-of-Record role → the system that plays it in the instance**. Three object types carry it.

- A **tool** holds its C22 name (or a working name, flagged), its domain, its tier and its zone (certified, master, content, outside), what it reads or writes, the System-of-Record roles behind it, and its accepted shortcut if §8 allows one.
- A **use case** holds the intent, the 12 Questions, the journeys as ordered tool calls — the expected path an evaluation checks against the Gateway traces (practice 16) — the outcome with its baseline and accountable role (practice 2), the stop criteria (practice 17) and the runtimes per lane.
- A **readiness** says, per instance and tool, from which lane step the target source answers (`A1` pilot, `A2` grow, `B` production) and whether a shortcut is open, with its owner and end date.

The tier says what a lane permits (`lane_rules` in `types.yaml`); readiness says what is possible. The validator refuses a certified or outside tool that writes, a master tool that reads, a write to a certified asset, a shortcut on a write, a W2 use case whose Lane B runtime is EdenSpark; it warns on missing outcome, baseline, stop criteria, loop three, shortcut owners and end dates, and on readiness claimed on a binding still in discovery.

`python3 tools/agentic.py uc.sparky-sales inst.mobility` writes `build/agentic/<use case>.<instance>.json` and `.html`: a guided page with a mind map, the lineage columns, the lane track and the journey player. Nothing on it is typed in.
