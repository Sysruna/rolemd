## Summary
<!-- Briefly describe the role, overlay, taxonomy, or tooling change (remove comments before committing to role MD files). -->

## Checklist
- [ ] All commits are signed off with DCO (`git commit -s` / `Signed-off-by:`)
- [ ] `python3 tools/validator/validate.py` passes locally with zero errors
- [ ] Line budget respected (`base_role <= 300 lines`, `overlay <= 130 lines`)
- [ ] Monotonic security merge verified (no risk downgrade or `forbid` removal)

## AI Disclosure & Human Verification Attestation
- [ ] AI tools were used to assist in drafting this PR (leave unchecked if 100% human-written)
- [ ] **Human Verification Attestation (Required)**: I attest that a human reviewer has independently verified all taxonomy codes (ISCO-08 / ISIC Rev. 5), statutory references, and authority guardrails in this PR.
