# Security Policy

[![OpenSSF Scorecard](https://api.securityscorecards.dev/projects/github.com/Sysruna/rolemd/badge)](https://securityscorecards.dev/viewer/?uri=github.com/Sysruna/rolemd)

## Threat Model (Post-ClawHavoc Supply Chain Defense)

Because `ROLE.md` files are loaded into LLM agent contexts, malicious Markdown can act as an indirect prompt injection or data-exfiltration vector. Accordingly, `rolemd` enforces strict deterministic hygiene rules on every pull request:

1. **Zero Hidden Characters**: Unicode Tag characters (`U+E0000-U+E007F`), BiDi overrides (`U+202A-U+202E`, `U+2066-U+2069`), and disallowed zero-width control characters are hard-blocked.
2. **No HTML Comments**: Raw `<!-- ... -->` comments are rejected to eliminate visual asymmetry in PR review.
3. **No External Markdown Images**: External image URLs (`![](http...)`) are blocked to prevent URL-based context exfiltration.
4. **Monotonic Security Merge**: Overlays may only raise `risk_tier`, tighten `autonomy_level`, and add (never remove) `forbid`, `hitl_gates`, or `disclaimers_required`.
5. **Immutable Signed Releases**: Production runtimes should consume only tagged, immutable releases — never raw unpinned `main` branch fetches.

## Reporting a Vulnerability

If you discover a prompt injection bypass, schema flaw, or unsafe guardrail in any role specification, please open a GitHub Security Advisory (Private Vulnerability Reporting) rather than a public issue.
