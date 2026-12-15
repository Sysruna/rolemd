# `v0.3.0` runtime backlog

`v0.2.0`–`v0.2.2` are documentation, JSON Schema, governance and packaging releases. The items below are **runtime code** and are deliberately not part of them; each one needs its own reviewed change with tests.

## 1. `importlib.resources` disclaimer loader (packaging follow-up of `v0.2.2`)

`tools/compiler/compile_role.py` resolves the notices it injects from the checkout:

```python
REPO_ROOT = Path(__file__).resolve().parents[2]
p = REPO_ROOT / "disclaimers" / f"{d_id}.md"
```

Run from a clone that is correct. Run from an installed distribution, `parents[2]` of `site-packages/rolemd/compile_role.py` is `site-packages`, so a jurisdiction overlay that requires `kr/legal` fails with `FileNotFoundError` even though the notice ships with the package.

`v0.2.2` therefore only declares the notices as package data in `pyproject.toml`:

```toml
[tool.setuptools.data-files]
"share/rolemd/disclaimers/eu" = ["disclaimers/eu/*.md"]
"share/rolemd/disclaimers/kr" = ["disclaimers/kr/*.md"]
"share/rolemd/disclaimers/us" = ["disclaimers/us/*.md"]
```

The `v0.3.0` change replaces the path join with a resource read (`importlib.resources.files`, `as_file` for tools that need a real path), keeps the same failure message and exit code when a required notice is missing, and adds a wheel-install CI job that compiles a KR + EU bundle out of `site-packages` to prove it. Data-file layout (`share/rolemd/disclaimers/...`) and in-package layout are the two candidates; the choice is part of that change, not this one.

Until then: run the compiler from a checkout, which is how the CI gates and the Quickstart examples call it.

## 2. `rolemd export --to agents-md|skill-md`

Specified in [`CLI_SPEC_v0.2.md`](./CLI_SPEC_v0.2.md); today only `--format skillmd` on the existing compiler exists. `export` adds frontmatter stripping by default and the `AGENTS.md` target.

## 3. `--emit-digest`

The digest manifest (`spec/v1/digest.schema.json`, [`DIGEST_AND_PINNING.md`](./DIGEST_AND_PINNING.md)) is published; the emission path and the `urn:rolemd:` → `urn:x-sysruna:` mapping at runtime are not implemented.

## 4. Token-budget linter

The 150-line ceiling and its counting rule are published in [`TOKEN_BUDGET_LINTER.md`](./TOKEN_BUDGET_LINTER.md); the `lint --max-lines 150 --strict` execution and its CI gate placement are not.

## 5. Stale overlay reference check

[`STALE_OVERLAY_VALIDATION.md`](./STALE_OVERLAY_VALIDATION.md) specifies exit code `14` for an overlay that references a role slug or ISCO major that does not exist. The validator does not yet resolve those references.

## 6. Vocabulary reconciliation with the shared contracts

`identifier.schema.json` `0.2.2` widened `<kind>` to 14 values (`agent`, `owner`, `adapter` added) and allowed a dotted reverse-domain namespace. The role-bundle URNs in this repository (`urn:x-sysruna:role:global/<slug>@<semver>`) are already valid; the next runtime pass should add a test that every emitted `urn` validates against the shared `identifier` pattern rather than a local copy of it.
