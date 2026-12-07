def _age_s(stamp, now):
    """Age in seconds for an unambiguous timestamp, else None (fail closed)."""
    t = parse_aware_utc(stamp)
    if t is None:
        return None
    return round((now - t).total_seconds(), 1)

def assess(state, now=None, policy=None):
    """Return (verdict, reasons); GREEN requires every input present and fresh."""
    now = now or datetime.now(timezone.utc)
    if now.tzinfo is None:
        now = now.replace(tzinfo=timezone.utc)
    policy = policy or load_policy(".")
    reasons = []
    statuses = []

    for key, row in (policy.get("components") or {}).items():
        if key == "peer_packet" or row.get("mode") == "input":
            # Input rows (the peer packet) are checked by their own rule below.
            continue
        r = state.get(key)
        if not isinstance(r, dict):
            statuses.append("unknown")
            reasons.append(f"{key}: no run state (input absent)")
            continue
        conclusion = r.get("conclusion")
        if conclusion is None:
            statuses.append("unknown")
            reasons.append(f"{key}: run conclusion unavailable")
            continue
        if conclusion != "success":
            statuses.append("fail")
            reasons.append(f"{key}: {conclusion} ({r.get('at')}, {r.get('sha')})")
            continue
        age = _age_s(r.get("at"), now)
        bound = row.get("max_age_s")
        if age is None:
            statuses.append("unknown")
            reasons.append(f"{key}: last success timestamp missing, naive or unparseable")
        elif age < 0:
            statuses.append("fail")
            reasons.append(f"{key}: last success timestamp is {-age:.0f}s in the future")
        elif not isinstance(bound, (int, float)) or isinstance(bound, bool) or bound <= 0:
            statuses.append("unknown")
            reasons.append(f"{key}: no freshness bound configured")
        elif age > bound:
            statuses.append("fail")
            reasons.append(f"{key}: last success is {age:.0f}s old (limit {bound}s)")

    peer_row = (policy.get("components") or {}).get("peer_packet")
    peer_bound = peer_row.get("max_age_s") if isinstance(peer_row, dict) else None
    age = state.get("peer_packet_age_s")
    if age is None:
        statuses.append("unknown")
        reasons.append("peer packet: missing or unreadable timestamp")
    elif not isinstance(age, (int, float)) or isinstance(age, bool):
        statuses.append("unknown")
        reasons.append("peer packet: non-numeric age")
    elif age < 0:
        statuses.append("fail")
        reasons.append(f"peer packet timestamp is {-age:.1f} s in the future")
    elif not isinstance(peer_bound, (int, float)) or isinstance(peer_bound, bool) or peer_bound <= 0:
        statuses.append("unknown")
        reasons.append("peer packet: no freshness bound configured")
    elif age > peer_bound:
        statuses.append("fail")
        reasons.append(f"peer packet age {age} s exceeds {peer_bound} s")

    bad = state.get("malformed_events")
    if bad is None:
        statuses.append("unknown")
        reasons.append("custom-agent event scan unavailable")
    elif not isinstance(bad, list):
        statuses.append("unknown")
        reasons.append("custom-agent event scan returned an unusable result")
    elif any(str(x).startswith(("contract unreadable", "events directory missing", "events directory unreadable"))
             for x in bad):
        statuses.append("unknown")
        reasons.append("custom-agent event scan input missing or unreadable")
    elif bad:
        statuses.append("fail")
        reasons.append(f"{len(bad)} malformed custom-agent event(s)")

    counts = state.get("scheduled_runs_24h")
    for key, row in (policy.get("delivery") or {}).items():
        if row.get("mode") == "chained":
            statuses.append("unknown")
            reasons.append(f"delivery {key}: chained workflow_dispatch delivery is UNKNOWN; "
                           "schedule-triggered runs do not measure it")
            continue
        if row.get("cadence_unknown"):
            statuses.append("unknown")
            reasons.append(f"delivery {key}: scheduled cadence not derivable from "
                           f"{row.get('schedule_source') or 'the committed workflow'}; "
                           "delivery is UNKNOWN")
            continue
        floor = row.get("delivery_floor_24h")
        if floor is None:
            statuses.append("unknown")
            reasons.append(f"delivery {key}: no delivery floor configured")
            continue
        value = counts.get(key) if isinstance(counts, dict) else None
        if not isinstance(value, dict):
            statuses.append("unknown")
            reasons.append(f"delivery {key}: attempted/successful scheduled-run counts unavailable")
            continue
        attempted, succeeded = value.get("attempted"), value.get("succeeded")
        if not isinstance(succeeded, int) or isinstance(succeeded, bool):
            statuses.append("unknown")
            reasons.append(f"delivery {key}: successful scheduled-run count unavailable "
                           f"(attempted {attempted if isinstance(attempted, int) and not isinstance(attempted, bool) else 'unknown'})")
        elif succeeded < floor:
            statuses.append("fail")
            reasons.append(f"delivery {key}: {succeeded} successful scheduled runs in 24h below "
                           f"floor {floor} (attempted "
                           f"{attempted if isinstance(attempted, int) and not isinstance(attempted, bool) else 'unknown'})")

    verdict = "RED" if "fail" in statuses else ("UNKNOWN" if "unknown" in statuses else "GREEN")
    return verdict, reasons

