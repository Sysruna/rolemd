# Disputes, corrections and appeals

`rolemd` publishes statements about professions: what a role may decide, what it must refuse, which statute applies in which jurisdiction. Those statements are read by humans and loaded into agent contexts, so a disagreement about one deserves a predictable process and a recorded answer rather than a quiet edit.

This file is the project's dispute policy. [GOVERNANCE.md](GOVERNANCE.md) describes how the corpus is changed; this file describes what happens when someone says a published statement is wrong, unsafe or unfair.

## 1. What can be disputed

| Object | Example | Where it is settled |
| --- | --- | --- |
| A taxonomy mapping | a role filed under the wrong ISCO-08 code; an overlay under the wrong ISIC Rev. 5 division | this policy |
| A jurisdiction overlay | a statute cited that has been repealed, or a requirement that applies to a different regulated activity | this policy |
| A title guardrail | `regulated_profession.title_guardrail` blocks a task the profession in that jurisdiction may actually perform, or permits one it may not | this policy, with a licensed reviewer |
| A disclaimer | a required notice missing from `disclaimers/`, or one that misstates the obligation | this policy |
| A governance or licence decision | how a release, a deprecation or a licence change was handled | this policy, then the maintainers |
| A security defect | a prompt-injection path, a hidden character, a workflow permission gap | [SECURITY.md](SECURITY.md), privately |

Not a dispute: the ILO's or UNSD's own classification of an occupation (raise it with the standard body; we mirror it), a preference for different wording without a factual claim, or a licence question answered by [`LICENSES/`](LICENSES/) and [`NOTICE`](NOTICE).

## 2. Who may raise one, and how

Anyone may: a professional body, a licensed practitioner, a regulator, a translator, a consumer that pinned a bundle, or a contributor who noticed the error while editing something else. You do not need to be a contributor, and you do not need to open a pull request.

Open a GitHub issue titled `dispute: <path or role slug> — <one-line claim>`, or, if the issue tracker is unavailable, write to the maintainer address in [`NOTICE`](NOTICE). A pull request that fixes the problem is welcome, but the issue is the record that starts the clock.

A complete report has:

1. the path (`roles/global/...`, `overlays/...`, `disclaimers/...`) and the exact line or member you contest;
2. what the artifact currently says, and what it should say;
3. the **primary source** for your position — the statute's own article, the regulator's page, the classification table, the licensing body's requirements (a secondary summary can support a description, never a statutory claim);
4. the date the source took effect, if the change is recent;
5. who you are in relation to the claim (practitioner, body, regulator, third party). This changes the review path, not the standard of evidence.

Do **not** include personal data, credentials or client material. A public statute or a public licensing page is enough.

## 3. Service level

| Step | Commitment |
| --- | --- |
| Acknowledgement | within **24 hours** of a complete report |
| First review | within **72 hours**: the reviewer states which parts are accepted, which need more evidence, and whether the artifact is being marked `draft` in the meantime |
| Resolution | within **7 days**, unless the review needs the disputing body's own documentation or a licensed reviewer's reading of a statute |
| Urgent case (a guardrail that could cause harm if followed) | the contested member is marked `compliance_review.status: draft` and `review_due_at` is brought forward within **24 hours**, before the full review |

If a report is missing the primary source, the reviewer says so once and the clock starts when it arrives. A partial report is not ignored: the missing piece is named.

## 4. Possible outcomes

| Outcome | When |
| --- | --- |
| **Corrected** | the primary source supports the report: the mapping, citation, guardrail or disclaimer is fixed, with the date of the source |
| **Tightened** | the report shows the artifact is too permissive: a `forbid` rule, an `hitl_gate` or a disclaimer is added, never quietly removed elsewhere |
| **Marked `draft`** | the evidence is ambiguous or conflicting: the artifact stays published but says it is under review, with a dated `review_due_at`, rather than keeping a confident claim |
| **Kept, with the rebuttal recorded** | the evidence supports the published statement: the issue is closed with the reasoning and the sources, linked from the artifact's history |
| **Deprecated** | the role or overlay no longer describes a real practice: the path stays, with a dated deprecation note, so a pinned URN keeps resolving |

Outcomes are decided by the evidence, never by who asked, how senior they are, or how many people asked. A maintainer with a personal or commercial interest in the outcome recuses themselves and says so in the thread.

## 5. Corrections the project makes without a dispute

- A dead link, a moved statute or a repealed article found by a maintainer is corrected on sight, with the date and the new source.
- A taxonomy code that no longer matches the current ISCO-08 or ISIC Rev. 5 table is corrected in a dedicated corpus-wide change, announced in the release notes.
- A disclaimer that a regulator has superseded is updated with the effective date, and the superseded text is kept in the changelog, not silently dropped.

## 6. Appeal

If you believe a review missed its own commitment or misread the source, reply in the same issue with the specific point. The review is re-opened with the original report intact and a second maintainer reads it. If the project still disagrees, the thread records both positions and the sources, and the artifact states which one it follows and why. There is no vote by popularity, and no deadline after which a documented objection is discarded.

## 7. What this file does not cover

- **Licence questions** — [`LICENSES/`](LICENSES/), [`NOTICE`](NOTICE) and [GOVERNANCE.md](GOVERNANCE.md).
- **Security reports** — [SECURITY.md](SECURITY.md), privately.
- **Contribution mechanics and DCO sign-off** — [CONTRIBUTING.md](CONTRIBUTING.md).
- **Legal advice** — nothing here is legal advice. Every role and overlay is a dated, human-reviewed specification published `as-is`, and a runtime that drops a required disclaimer has a bug, not a licence to proceed.
