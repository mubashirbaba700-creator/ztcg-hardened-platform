# ZTCG Hardened Platform (Week 6 Release)

Hardened reference repository for **Week 6: Final Hardened Release & Walkthrough** on [Placement.pk](https://placement.pk/dashboard/candidate/virtual-internships/workspace/4/55).

## Included Controls & Artifacts
- **Authentication & Rate Limiting:** Burst throttling (`HTTP 429`) and lockout rules on login endpoints.
- **Object-Level Authorization:** Ownership checks returning `HTTP 403` on BOLA/IDOR attempts.
- **Key Lifecycle:** Dual-key rotation workflow and zero hardcoded secrets.
- **Audit Logging:** Hash-chained audit verification script (`scripts/verify_audit_chain.py`).
- **On-Call Operations:** Runbook and OWASP ASVS L2 mapping in `docs/SOC_RUNBOOK.md`.
- **CI Gates:** Secret scanning, linting, and audit-chain verification in `.github/workflows/security-checks.yml`.

## Quick Verification
```bash
python3 scripts/verify_audit_chain.py
