import hashlib
import json


def build_chain(records: list[dict]) -> list[dict]:
    prev_hash = "GENESIS"
    chained = []
    for rec in records:
        payload = json.dumps({"seq": rec["seq"], "event": rec["event"], "prev": prev_hash}, sort_keys=True)
        digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()
        entry = {**rec, "prev_hash": prev_hash, "hash": digest}
        chained.append(entry)
        prev_hash = digest
    return chained


def verify_chain(chained: list[dict]) -> bool:
    prev_hash = "GENESIS"
    for entry in chained:
        payload = json.dumps({"seq": entry["seq"], "event": entry["event"], "prev": prev_hash}, sort_keys=True)
        expected = hashlib.sha256(payload.encode("utf-8")).hexdigest()
        if entry["prev_hash"] != prev_hash or entry["hash"] != expected:
            return False
        prev_hash = entry["hash"]
    return True


if __name__ == "__main__":
    sample = [
        {"seq": 1, "event": "auth_login_success"},
        {"seq": 2, "event": "policy_reload"},
        {"seq": 3, "event": "key_rotation_verified"},
    ]
    chain = build_chain(sample)
    assert verify_chain(chain), "Valid chain failed verification"

    tampered = [dict(x) for x in chain]
    tampered[1]["event"] = "tampered_event"
    assert not verify_chain(tampered), "Tampered chain should fail verification"

    print("PASS: Audit-chain integrity and tamper detection verified.")
