# Token-budget linter (150-line ceiling)

**Status.** Specification for `rolemd lint` / `rolemd compile --max-lines`. The repository's `v0.2.0` release ships this document and the source-size limits already enforced by `tools/validator/validate.py`; the compiled-output linter is implemented by the runtime workstream. The number, the counting rule and the failure behaviour are fixed here so that implementation cannot quietly choose different ones.

## 1. Why a compiled-output budget

`ROLE.md` is not read by a human on a wiki page; it is pasted into an agent's context. A compiled bundle competes with the tool definitions, the conversation and the model's own instructions for the same window. Past that window, the tail of the bundle is silently truncated — and the tail is where the guardrails and disclaimers live. A bundle that is too long does not degrade gracefully; it loses exactly the sections that keep an agent safe.

The existing source limits (`base_role` ≤ 300 lines, overlays ≤ 130 lines) bound the *inputs*. They do not bound the *output*, because base + industry + jurisdiction + several operations overlays add up. The linter therefore measures what is actually handed to a runtime.

## 2. The ceiling

| Artifact | Limit | Behaviour at the limit |
| --- | --- | --- |
| compiled `rolemd` bundle | **150 lines** | warning by default, failure with `--strict` |
| `agents-md` export | **150 lines** | same |
| `skill-md` export | **150 lines** (excluding frontmatter) | same |

One hundred and fifty lines is roughly 1,200–2,000 tokens of dense instruction after the frontmatter, which fits the system-prompt budget of every runtime the stack targets, with room for the calling agent's own instructions. It is a ceiling, not a target: a bundle at 90 lines is better than one at 149.

## 3. Counting rule (exact, so two implementations agree)

- Count the **emitted bytes decoded as UTF-8 and split on `\n`**, after the trailing newline is dropped. A trailing newline is not a line.
- Count **every** line: frontmatter delimiters, frontmatter keys, headings, blank lines and injected disclaimers. The runtime consumes all of them.
- For `skill-md`, the frontmatter block is excluded because the runtime parses it as metadata rather than as instructions; it is still reported separately (`frontmatter_lines`) so a pathological frontmatter is visible.
- Do not count CRLF as two lines: normalise `\r\n` to `\n` first.
- A wrapped paragraph counts once per physical line, because physical lines are what the tokeniser sees.

```
total_lines       = len(normalised_output.rstrip("\n").split("\n"))
frontmatter_lines = 2 + number of frontmatter key lines   (skill-md only)
counted_lines     = total_lines - frontmatter_lines       (skill-md)
                  = total_lines                           (rolemd, agents-md)
```

## 4. Reporting

The linter prints one line per artifact to **stderr** (never stdout, so a piped compile stays clean):

```
budget: rolemd bundle 143/150 lines (ok)
budget: agents-md export 168/150 lines (over by 18)  ← warn
```

With `--strict` the overrun becomes a failure with exit code `15`; without it, the process still exits `0` and CI shows an annotation. The distinction matters: a new operations overlay may legitimately push one bundle over the line while the corpus as a whole is reviewed, and a hard failure on the *first* overrun would make contributors trim by deleting required disclaimers — the worst possible edit. The gate that must fail is the one on the *release* corpus, and that is where `--strict` is used.

## 5. CI placement

The linter belongs in CI as **Gate 2c**, immediately after the schema and monotonic-merge gate, over a fixed sample of composed bundles (the same three compositions the smoke test uses today, plus every base role compiled alone):

```yaml
# design only — added when the runtime implementation lands
- name: Gate 2c — compiled token budget
  run: |
    rolemd lint --role roles/global/2-professionals/2512/software-developer/ROLE.md \
      --industry overlays/industries/L/64/finance-fintech-insurance.overlay.md \
      --jurisdiction overlays/jurisdictions/kr/2/kr-regulated-general.overlay.md --max-lines 150 --strict
```

Adding this step before the implementation exists would make the workflow red for a reason unrelated to the contributor's change, so it is deliberately not in `ci.yml` yet. When it lands, it is one additive step and no existing gate changes.

## 6. When a bundle is over

In order of preference:

1. **Move jurisdiction-specific prose into the jurisdiction overlay** and keep the shared reasoning in the base — the overlay is loaded only when that jurisdiction applies.
2. **Cut anti-pattern examples to the one that actually happens.** An example that has never occurred in practice is documentation, not instruction; it belongs in a linked doc, not in the prompt.
3. **Compress the SOP into ordered steps** with one imperative per line; delete restatement.
4. **Drop a redundant operations overlay** whose rules the base already states in different words.

What must not be done: deleting an injected disclaimer, shortening a `forbid` entry, or moving a `hitl_gate` out of the frontmatter to save lines. Those are the lines the budget exists to protect; if the budget cannot be met without touching them, the bundle composition is wrong (too many overlays), not the guardrail.

## 7. Overlay trigger guidance (`overlay.schema.json` compatibility)

`spec/v1/overlay.schema.json` sets `additionalProperties: false`, so overlays must **not** add a `triggers:` key in YAML frontmatter. Instead, put trigger guidance under a Markdown body section titled `## Triggers — When to Use` using concise bullet points. `tools/validator/lint.py` recognizes both frontmatter `triggers:` (for `SKILL.md` / draft artifacts) and `## Triggers — When to Use` bullets when scoring readiness and checking trigger overlaps.
