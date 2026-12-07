"""RIOS offline reference fixture. No market, network, or execution access."""
import hashlib
import json
import sqlite3
from contextlib import closing

VERSION = 'rios-synthetic-1'

def canonical(obj):
    return json.dumps(obj, sort_keys=True, separators=(',', ':'), allow_nan=False)

def digest(obj):
    return hashlib.sha256(canonical(obj).encode()).hexdigest()

def admit(h, rows, authorized, cost_cents):
    if authorized is not True or type(cost_cents) is not int or cost_cents != 0:
        raise ValueError('authority or cost denied')
    if not isinstance(h, dict) or set(h) != {'id','cutoff','threshold','max_rows'}:
        raise ValueError('hypothesis schema')
    if not isinstance(h['id'], str) or not h['id'] or any(type(h[k]) is not int for k in ('cutoff','threshold','max_rows')):
        raise ValueError('hypothesis types')
    if not isinstance(rows, list) or not 1 <= len(rows) <= h['max_rows'] <= 1000:
        raise ValueError('row budget')
    roots = set()
    for row in rows:
        if not isinstance(row, dict) or set(row) != {'root','event','received','local','value'}:
            raise ValueError('evidence schema')
        if not isinstance(row['root'], str) or not row['root'] or row['root'] in roots:
            raise ValueError('root missing or duplicate')
        if any(type(row[k]) is not int for k in ('event','received','local','value')):
            raise ValueError('evidence types')
        if not 0 <= row['event'] <= row['received'] <= row['local'] <= h['cutoff']:
            raise ValueError('chronology')
        roots.add(row['root'])
    return sorted(rows, key=lambda r:r['root'])

def run(db, h, rows, authorized=False, *, cost_cents=0):
    rows = admit(h, rows, authorized, cost_cents)
    identity = digest([VERSION,h,rows])
    total = sum(row['value'] for row in rows)
    result = dict(id=identity, version=VERSION, grade='fixture', input_sha256=digest(rows),
                  n=len(rows), total=total, cost_cents=0, execution_authorized=False,
                  verdict='SUPPORTED_FIXTURE' if total > h['threshold']*len(rows) else 'REJECTED',
                  proposal=dict(parent=identity, status='REVIEW_REQUIRED', max_rows=h['max_rows'], cost_cents=0,
                                action='TEST_FROZEN_RIVAL_ON_NEW_FIXTURE'))
    with closing(sqlite3.connect(db)) as conn, conn:
        conn.execute('CREATE TABLE IF NOT EXISTS receipts (id TEXT PRIMARY KEY, body TEXT NOT NULL)')
        conn.execute('INSERT OR IGNORE INTO receipts VALUES (?,?)', (identity,canonical(result)))
        body = conn.execute('SELECT body FROM receipts WHERE id=?',(identity,)).fetchone()[0]
        if body != canonical(result): raise ValueError('stored receipt conflict')
    return result

def verify(db, identity, h, rows):
    """Separate reader and rational-mean calculation; not independent personnel review."""
    from fractions import Fraction
    try:
        ordered = admit(h,rows,True,0)
        if identity != digest([VERSION,h,ordered]): return False
        with closing(sqlite3.connect(db)) as conn:
            record = conn.execute('SELECT body FROM receipts WHERE id=?',(identity,)).fetchone()
        if not record: return False
        r = json.loads(record[0]); values = [x['value'] for x in ordered]
        expected = 'SUPPORTED_FIXTURE' if Fraction(sum(values),len(values)) > h['threshold'] else 'REJECTED'
        return r == dict(id=identity,version=VERSION,grade='fixture',input_sha256=digest(ordered),n=len(values),
                         total=sum(values),cost_cents=0,execution_authorized=False,verdict=expected,
                         proposal=dict(parent=identity,status='REVIEW_REQUIRED',max_rows=h['max_rows'],cost_cents=0,
                                       action='TEST_FROZEN_RIVAL_ON_NEW_FIXTURE'))
    except (ValueError,TypeError,KeyError,sqlite3.Error): return False
