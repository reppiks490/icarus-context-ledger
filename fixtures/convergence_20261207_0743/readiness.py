"""Offline cross-system acceptance reconciler. Evidence claims are not authenticated by this tool.

The policy is a separately reviewed list of exact candidate heads and required checks.
It must not be inferred from whatever successful observations happen to be present.
No network, broker, deployment, or mutation authority is granted by a PASS.
"""
from collections import Counter, defaultdict
from datetime import datetime
import re
from upstream_timeutil import parse_aware_utc


class GateError(ValueError):
    pass


_SHA = re.compile(r'[0-9a-f]{40}\Z')
_DIGEST = re.compile(r'[0-9a-f]{64}\Z')
_REPO = re.compile(r'[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+\Z')
_GRADES = {'hosted', 'native', 'fixture', 'actual-isolated', 'deployed'}
_VERDICTS = {'OK', 'FAILING', 'DEGRADED', 'STALE', 'BLOCKED', 'UNKNOWN'}


def _text(x):
    return type(x) is str and bool(x) and x == x.strip() and len(x) <= 512


def _matches(rx, value):
    return type(value) is str and rx.fullmatch(value) is not None


def _strings(value, *, nonempty=False):
    return (type(value) is list and (bool(value) or not nonempty) and
            all(_text(x) for x in value) and len(value) == len(set(value)))


def _clock(now, max_age_s):
    stamp = parse_aware_utc(now)
    if stamp is None or type(max_age_s) is not int or not 0 < max_age_s <= 86400*365:
        raise GateError('invalid observation clock or freshness budget')
    return stamp


def _fresh(row, now, max_age_s, key='observed_at'):
    ts = parse_aware_utc(row.get(key))
    return ts is not None and 0 <= (now-ts).total_seconds() <= max_age_s


def _ordered(policy):
    if type(policy) is not dict or not policy or len(policy)>1000:
        raise GateError('nonempty bounded policy required')
    for name, rule in policy.items():
        if (not _text(name) or type(rule) is not dict or
            set(rule) != {'repo','head','grade','checks','depends'} or
            not _matches(_REPO,rule['repo']) or not _matches(_SHA,rule['head']) or
            type(rule['grade']) is not str or rule['grade'] not in _GRADES or
            not _strings(rule['checks'],nonempty=True) or not _strings(rule['depends']) or
            any(dep not in policy for dep in rule['depends'])):
            raise GateError(f'invalid gate definition: {name!r}')
    # Kahn-style deterministic topological order; never recursively traverse unbounded graphs.
    pending=set(policy);done=set();order=[]
    while pending:
        ready=sorted(name for name in pending if set(policy[name]['depends'])<=done)
        if not ready: raise GateError('dependency cycle')
        for name in ready:
            pending.remove(name);done.add(name);order.append(name)
    return order


def _identity(row):
    if row.get('grade')=='hosted':
        run,job=row.get('run_id'),row.get('job_id')
        if type(run) is int and type(job) is int and run>0 and job>0:
            return (row['repo'],'hosted',run,job)
    elif (_text(row.get('receipt_id')) and _matches(_DIGEST,row.get('artifact_sha256')) and
          row.get('independently_reviewed') is True):
        return (row['repo'],row['grade'],row['receipt_id'])
    return None


def evaluate(policy,evidence,now,*,max_age_s):
    now=_clock(now,max_age_s);order=_ordered(policy)
    if type(evidence) is not list or len(evidence)>100000:
        raise GateError('bounded observation list required')
    # Detect cross-check or cross-head reuse before filtering by a particular gate.
    identities={};conflicts=set();index=defaultdict(list);artifact_owners={}
    for row in evidence:
        if (type(row) is not dict or not _matches(_REPO,row.get('repo')) or
            not _matches(_SHA,row.get('head')) or not _text(row.get('check')) or
            type(row.get('grade')) is not str or row['grade'] not in _GRADES or
            row.get('execution_authorized',False) is not False or
            row.get('production_decision_authorized',False) is not False):
            continue
        key=_identity(row)
        if key is None: continue
        semantic={k:v for k,v in row.items() if k!='observed_at'}
        if key in identities and identities[key]!=semantic: conflicts.add(key)
        identities.setdefault(key,semantic)
        if row['grade']!='hosted':
            artifact_key=(row['grade'],row['artifact_sha256'])
            previous=artifact_owners.setdefault(artifact_key,key)
            if previous!=key: conflicts.update((previous,key))
        index[(row['repo'],row['head'],row['grade'],row['check'])].append((key,row))
    gates={}
    for name in order:
        rule=policy[name];checks={}
        for check in sorted(rule['checks']):
            matches=index[(rule['repo'],rule['head'],rule['grade'],check)]
            seen=set();outcomes=set();witnesses=[];bad_identity=False
            for key,row in matches:
                if key in conflicts: bad_identity=True
                if not _fresh(row,now,max_age_s): continue
                if key in seen: continue
                seen.add(key)
                if row.get('status')=='completed' and row.get('conclusion')=='success': outcome='PASS'
                elif row.get('status')=='completed' and row.get('conclusion') in ('failure','timed_out','action_required','startup_failure'): outcome='FAIL'
                else: outcome='UNKNOWN'
                outcomes.add(outcome);witnesses.append(':'.join(map(str,key)))
            if bad_identity or ('PASS' in outcomes and outcomes != {'PASS'}): status='REVIEW'
            elif 'FAIL' in outcomes: status='FAIL'
            elif outcomes=={'PASS'}: status='PASS'
            else: status='UNKNOWN'
            checks[check]={'status':status,'witnesses':sorted(witnesses)}
        statuses={x['status'] for x in checks.values()}
        local=('REVIEW' if 'REVIEW' in statuses else 'FAIL' if 'FAIL' in statuses else
               'PASS' if statuses=={'PASS'} else 'UNKNOWN')
        blocked=sorted(dep for dep in rule['depends'] if gates[dep]['status']!='PASS')
        gates[name]={'status':'BLOCKED' if blocked else local,'local_status':local,'checks':checks,
                     'blocked_by':blocked,'repo':rule['repo'],'head':rule['head'],'grade':rule['grade']}
    complete=all(x['status']=='PASS' for x in gates.values())
    # This is conditional on the declared policy, never proof of a complete release policy.
    return {'gates':gates,'all_declared_gates_pass':complete,
            'paper_acceptance_complete':complete and any(r['grade']=='native' for r in policy.values()),
            'execution_authorized':False,'production_decision_authorized':False}


def reconcile_health(doc,now,*,max_age_s):
    now=_clock(now,max_age_s)
    if type(doc) is not dict or doc.get('execution_authorized') is not False:
        return {'status':'REVIEW','counts':{},'fresh':False,'reasons':['missing research-only health document']}
    sources=doc.get('sources');summary=doc.get('counts');fresh=_fresh(doc,now,max_age_s,key='generated_at')
    if type(sources) is not list or not sources or len(sources)>100000 or type(summary) is not dict:
        return {'status':'REVIEW','counts':{},'fresh':fresh,'reasons':['missing source rows or summary']}
    seen=set();counts=Counter();reasons=[]
    for row in sources:
        if (type(row) is not dict or not _text(row.get('source')) or
            type(row.get('verdict')) is not str or row['verdict'] not in _VERDICTS):
            reasons.append('malformed source row');continue
        if row['source'] in seen: reasons.append('duplicate source identity')
        seen.add(row['source']);counts[row['verdict']]+=1
    counts=dict(sorted(counts.items()))
    if any(type(v) is not int or v<=0 for v in summary.values()) or summary!=counts:
        reasons.append('summary/row denominator mismatch')
    if reasons:status='REVIEW'
    elif counts.get('FAILING'):status='FAIL'
    elif not fresh or set(counts)!={'OK'}:status='UNKNOWN'
    else:status='PASS'
    if not fresh: reasons.append('health observation missing, future or stale')
    if set(counts)!={'OK'}: reasons.append('non-OK source observations remain')
    return {'status':status,'counts':counts,'fresh':fresh,'reasons':reasons}
