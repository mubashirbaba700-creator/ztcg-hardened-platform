#### 2. `docs/SOC_RUNBOOK.md`
```markdown
# SOC On-Call Runbook

## Severity & Escalation
- **P0 (Critical):** 5 min ack / 30 min mitigate — Audit-chain mismatch, auth bypass, signing key compromise. Escalate to Security Lead + Incident Commander.
- **P1 (High):** 15 min ack / 2 hr mitigate — Credential stuffing, BOLA/IDOR spike, TLS certificate expiring within 24 hours. Escalate to Platform Engineering.

## Triage & Containment
1. **Credential Stuffing:** Verify login failure spikes by source IP and ASN; enable WAF rate limits (`429`) and revoke sessions after anomalous logins.
2. **BOLA / IDOR Spike:** Check distinct object IDs per actor; enforce object-ownership assertions (`403` on unauthorized access) and quarantine anomalous tokens.
3. **Audit-Chain Mismatch:** Freeze log deletion, run `python3 scripts/verify_audit_chain.py`, snapshot affected logs, and rotate signing keys.
4. **Expiring TLS Certs:** Check expiry dates with `openssl`, renew via automated CA/Vault, and reload ingress pods in rolling order.

## OWASP ASVS L2 Mapping
| Control | ASVS Ref | Verification |
| :--- | :--- | :--- |
| Rate limiting & auth | V2.2 | Burst throttling and MFA step-up |
| Session revocation | V3.5 | Token invalidation on compromise |
| Object authorization | V4.1 | Ownership enforcement (`403`) |
| Key rotation | V6.4 | Scheduled overlap and secret scans |
| Tamper-evident logs | V7.1 / V7.2 | Hash-chain verification script |
