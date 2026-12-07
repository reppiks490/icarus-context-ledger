"""Review-only guard around the pinned upstream excerpt. No I/O or operational authority.

This is a candidate for the Engine reviewer, not a replacement for its full policy.
The caller supplies a trusted, complete expected policy. This adapter cannot infer
which component IDs were omitted by a caller or authenticate any run observations.
"""
import math
from datetime import datetime
from probe_upstream import u
from upstream_timeutil import parse_aware_utc


def _number(value, *, positive=False):
    # Bound magnitudes before float conversion; even arbitrary Python ints are input.
    if type(value) not in (int, float) or abs(value) > 10**12:
        return False
    return math.isfinite(value) and (value > 0 if positive else True)


def _count(value, *, positive=False):
    return type(value) is int and 0 <= value <= 10**9 and (not positive or value > 0)


def guarded_assess(state, now, policy):
    if not isinstance(now, datetime) or now.tzinfo is None or now.utcoffset() is None:
        return 'UNKNOWN', ['review clock requires an explicit offset']
    if type(state) is not dict or type(policy) is not dict:
        return 'UNKNOWN', ['invalid state or policy']
    components, delivery = policy.get('components'), policy.get('delivery')
    if (type(components) is not dict or not components or
        type(delivery) is not dict or not delivery or 'peer_packet' not in components or
        any(type(row) is not dict for row in (*components.values(), *delivery.values()))):
        return 'UNKNOWN', ['component/delivery policy absent or malformed']
    failures, unknowns = [], []
    for name,row in components.items():
        bound = row.get('max_age_s')
        if not _number(bound, positive=True):
            unknowns.append(f'{name}: invalid finite freshness bound')
        if name == 'peer_packet':
            age = state.get('peer_packet_age_s')
        elif row.get('mode') == 'input':
            unknowns.append(f'{name}: unqualified input component')
            continue
        else:
            run = state.get(name)
            if type(run) is not dict:
                unknowns.append(f'{name}: missing run')
                continue
            if run.get('conclusion') != 'success':
                if run.get('conclusion') is None:
                    unknowns.append(f'{name}: unknown conclusion')
                else:
                    failures.append(f'{name}: non-success conclusion')
                continue
            ts = parse_aware_utc(run.get('at'))
            age = (now - ts).total_seconds() if ts is not None else None
        if not _number(age):
            unknowns.append(f'{name}: invalid or absent age')
        elif age < 0:
            failures.append(f'{name}: future timestamp')
        elif _number(bound, positive=True) and age > bound:
            failures.append(f'{name}: stale timestamp')
    counts = state.get('scheduled_runs_24h')
    for name,row in delivery.items():
        if row.get('mode') == 'chained' or row.get('cadence_unknown'):
            unknowns.append(f'{name}: unmeasured cadence')
            continue
        if row.get('mode') != 'scheduled' or row.get('schedule_derivation') not in ('remote','committed'):
            unknowns.append(f'{name}: cadence not witnessed')
        floor = row.get('delivery_floor_24h')
        if not _count(floor,positive=True):
            unknowns.append(f'{name}: invalid delivery floor')
            continue
        value = counts.get(name) if type(counts) is dict else None
        if type(value) is not dict or not _count(value.get('attempted')) or not _count(value.get('succeeded')):
            unknowns.append(f'{name}: missing/invalid delivery counts')
        elif value['succeeded'] > value['attempted']:
            unknowns.append(f'{name}: contradictory delivery counts')
        elif value['succeeded'] < floor:
            failures.append(f'{name}: below verified delivery floor')
    bad = state.get('malformed_events')
    if type(bad) is not list or any(type(x) is not str for x in bad):
        unknowns.append('event scan missing/malformed')
    elif any(x.startswith(('contract unreadable','events directory missing','events directory unreadable')) for x in bad):
        unknowns.append('event scan source unavailable')
    elif bad:
        failures.append('event scan found malformed records')
    if failures:
        return 'RED',failures+unknowns
    if unknowns:
        return 'UNKNOWN',unknowns
    # The stricter boundary has passed; retain every additional upstream veto.
    return u.assess(state,now,policy)
