# EDP 360 canonical model — working notes for Claude

This repository is the canonical model of EDP 360, written as code: one YAML file per object, checked by JSON Schemas and by `tools/validate.py`. Read `README.md` for the folders, the object types and the rules of the road; `types.yaml` lists every type, its ID prefix and its required fields. The current release is the V1 Baseline (`governance/releases/rel.v1-baseline.yaml`), the first version: one ruling, `rul.v1-baseline`, holds every decision in force, and earlier versions are kept only in the git history. Everything is mastered here; the catalogue (Unity Catalog, UC Metrics, Atlan) only receives projections from `build/`.

## Commands

```
pip install pyyaml jsonschema
python3 tools/validate.py                 # must end with "errors: 0" before any push
python3 tools/validate.py --warnings      # every warning, e.g. missing owners (RD1)
python3 tools/export.py                   # rebuild build/ — run after any change to objects/, framework/ or instances/
python3 tools/check_pr.py --changed $(git diff --name-only main) --body <pr-body.txt>   # the merge gate, as CI runs it
python3 tools/lineage.py <id>             # what an object serves and where it comes from
python3 tools/draft_events.py             # draft the event type of a new entity; never overwrites
python3 tools/freshness.py                # the freshness each System of Record must deliver, pulled by its strictest question
python3 tools/agentic.py uc.<id> [inst.<id>]   # agentic lineage of a use case: journeys → tools → assets → System of Record
python3 tools/explorer.py                # build/explorer.html from the model; export.py runs it
python3 tools/register.py                # build/governance-register.yaml, the governance register; export.py runs it
python3 tools/business_lines.py [id]     # the business lines an object applies to, read from the model; never type them in
python3 tools/valuechain.py              # build/value-chain.html, the value chain for newcomers; export.py runs it
```

CI (`.github/workflows/model.yml`) runs the merge gate on pull requests, then validates and builds on every push.

## How a change is made

1. Branch from `main`: `prop/<short-name>` for a model change, `docs/<short-name>` for anything else.
2. Edit the objects. Never edit `build/` by hand: run `tools/export.py` and commit what it writes. The Explorer's wording lives in `tools/templates/explorer-copy.json`; never type a model fact there.
3. Add a proposal, `governance/proposals/prop.<short-name>.yaml`: status `open`, `review_by` a role, and `targets` listing every object it touches. New objects carry `status: proposed` and `release: next`.
4. Run the validator and the merge gate, then open a pull request whose body starts `Proposal: prop.<id>`.
5. Only a ruling sets `baseline` or `canonical`. That needs a file in `governance/rulings` and a line `Ruling: rul.<id>` in the pull request; the gate refuses otherwise. Never write a ruling on your own initiative: GC or the Design Authority decides, and Claude only drafts.

## Rules that are easy to break

- **Business-line instances, no country instances.** Instances are business lines (`inst.mobility`, `inst.mobility-ev`, `inst.benefits-engagement`) or the group (`inst.group`); a country is set when a business unit takes one up. An entity of one business line is never bound in the other's instance (commandment 7). Name no country in new objects or wording. The national codes GC made valid (`rul.v1-baseline`) (tax identifiers, payment schemes) stay as ruled, beneath their group frame; add a new national value only by proposal. ISO lists (countries, currencies, languages, merchant categories) stay whole.
- **Edenred vocabulary and the naming convention.** Vendor names appear only in `objects/systems`, bindings and `framework/products.yaml` (commandment 1). Every entity, field and list follows `framework/naming-rules.yaml` (`rul.v1-baseline`): a name reads on its own (`client_invoice_status`, not `status`), references end `_ref`, outside identifiers `_key`, timestamps `_at`, dates `_date`, yes-or-no fields start `is_` or `has_`; one field per name, never a slash.
- **Owners are roles, never names.** `owners.meaning_owner`, `steward` and `consulted` must be IDs from `objects/roles`.
- **A valid code is never deleted (RD2).** Retire it with a `valid_to` date. A `proposed` value, which was never valid, may be withdrawn; a list dimension may be renamed if every code moves with it.
- **One System of Record per role and instance.** A second binding for the same pair is refused.
- **Reference lists hold codes**, with a label in the four group languages (en, fr, es, pt); a standard's own codes are kept as they are.
- **Read only.** Integrations never write back to a source (commandment 3).
- **Lineage is never typed in.** It is read from what each object says it reads.
- **IDs match file names:** `objects/entities/ent.contract.yaml` holds `id: ent.contract`.

## Writing

Plain English, for readers whose first language is not English: short sentences, one idea each, the decision before the reasoning. Say what and how before why. Dates as `2026-11-01`.

## This environment

- GitHub access goes through the Claude GitHub App: it can push, open and merge pull requests, but cannot create repositories, and in cloud sessions force-pushes and branch deletions are refused. Do not rewrite history; merge instead of rebasing a pushed branch.
- The repository is private on a free plan, so branch protection is not available; keep to pull requests anyway.
