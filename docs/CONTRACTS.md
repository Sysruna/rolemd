# Shared contracts as consumed by `rolemd`

This repository publishes the five lightweight contracts of the open agent stack in [`schemas/contracts/`](../schemas/contracts/), byte-identical to `agentapis`, `vestmd`, `syncdok`, `fromfive` and the personal-agent runtime, and records here how each one lands on a role bundle. The normative schemas are in that directory; this page is the mapping.

Status legend: **published** = document and schema in this repository at `v0.2.1`; **runtime** = a code path that emits or enforces it, owned by the runtime workstream.

## 1. Artifact identifier — `identifier.schema.json`

| Use | Value for a role bundle | Status |
| --- | --- | --- |
| Pin the compiled bundle | `urn:x-sysruna:role:global/<slug>@<version>` + `sha256` of the emitted bytes | published (`--emit-digest` manifest), runtime (emission) |
| Pin one input | the same pair per base role / overlay, listed under `inputs[]` | published, runtime |
| Hand a binding to a policy engine | the pair with `enforcement: advisory \| required_if_present \| fail_closed` | published |

`ROLE.md` keeps its own `role_id` in the v1.0 spec form (`urn:rolemd:global:<isco>:<slug>`) — that field is part of a published schema and is not changed. The mapping to the shared form is mechanical and total; see [`DIGEST_AND_PINNING.md`](./DIGEST_AND_PINNING.md) §4.

Rules that follow:

- A role directory slug and its ISCO code are part of the public identity. Renaming either is a corpus-wide edit (paths, `applies_to`, consumer pins), batched into one release.
- A digest identifies **bytes**, not a claim: it is a checksum, not a signature. Authenticity comes from pinning the digest out of band (a release note, a reviewed pull request, a signed tag).
- Nothing in this repository enforces a digest at runtime. It publishes the identity and the digest; the consumer refuses on mismatch.

## 2. Schema pin — `schema-pin.schema.json`

A role bundle is only meaningful against the schema it was validated with, so a pinned bundle carries a schema pin as well as a digest:

| Field | Value a bundle emits | Why |
| --- | --- | --- |
| `schema_version` | `1.0` | the `spec/v1/` schema family the frontmatter was validated against |
| `schema_urn` | `urn:x-sysruna:schema:rolemd/role@1.0.0` (or `overlay@1.0.0`) | names the schema itself, with its own semver |
| `digest` | `sha256` of the schema file bytes | closes the TOCTOU gap between review and execution |
| `pinned_url` | the `raw/v0.2.1/spec/v1/role.schema.json` URL | where a consumer re-reads the exact bytes |
| `canonicalization` | `rfc8785-jcs` | the digest is over JCS-canonical JSON, so whitespace and key order do not change it |

Status: published (shape and mapping), runtime (emission by `--emit-digest`).

## 3. Authorization decision — `authzen-decision.schema.json`

`rolemd` does not decide anything: it compiles policy. The decision contract is the OpenID AuthZEN 1.0 evaluation response, and this repository supplies exactly two things the evaluator needs:

| The evaluator asks | `rolemd` answers |
| --- | --- |
| may this action proceed? | the merged `policies.permit` / `forbid` / `hitl_gates` of the compiled bundle |
| why? | `context.reason` from the merged rule key (`role_forbid_rule`, `hitl_gate_required`), with `context.policy_urn` / `context.policy_digest` naming the compiled bundle and `context.step_up_required` for a human gate |

A refusal is `HTTP 200` + `{"decision": false}` and never a 4xx: a role that forbids an action has evaluated *successfully*. Status: published (mapping), runtime (evaluation by the consumer).

## 4. Transport error — `problem.schema.json`

Every failure of a `rolemd` service surface (a future HTTP compile/export endpoint, or the CLI's own machine-readable mode) is `application/problem+json` per RFC 9457, with `retryable` and `trace_id`. The schema allows RFC 9457 §3.2 extension members, so a service can add `retry_after_sec`, `tos_tier` or `alternative_api_urn` without leaving the contract. The CLI's exit codes are the local equivalent: they are stable, documented in [`CLI_SPEC_v0.2.md`](./CLI_SPEC_v0.2.md) §6, and a `401`-equivalent (usage error) is never conflated with a validation failure.

Status: published.

## 5. Receipt envelope — `receipt.schema.json`

Two `rolemd` events can emit a receipt when asked:

| Event | `receipt_type` | bindings |
| --- | --- | --- |
| a compile that produced a digest manifest | `execution` | every entry of the manifest's `inputs[]` |
| an export that produced an `AGENTS.md` / `SKILL.md` | `execution` | the compiled bundle urn + digest |

The envelope also carries `outcome` (`ok | denied | failed | closed | partial | unknown`), `prev_receipt_digest` for a chain, and `span_id` / `trace_id` for correlation; `receipt_type: revocation` is available to a consumer that retires a pinned artifact. The receipt is optional and unsigned. A consumer that needs proof pins the bundle digest rather than trusting a receipt. Status: published (shape), runtime (emission).

## Reporting a gap

If a consumer needs a member these contracts cannot express, open an issue describing the consumer, the member and the failure it prevents. Contract changes are negotiated across the sibling repositories in one release window; a contract is never edited in place under a published digest — the digest lock in `schemas/contracts/contracts.lock.json` and the CI check beside it make that structural.
