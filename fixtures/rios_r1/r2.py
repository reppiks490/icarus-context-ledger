"""Offline synthetic research lifecycle. No network or broker interfaces."""
import hashlib, json, sqlite3
from contextlib import closing
from fractions import Fraction

VERSION='rios-r2-fixture-v1'
SPEC={'cutoff','threshold','max_rows','max_bytes','cost_cents','rival'}
ROW={'root','event','received','local','value'}

def encode(x): return json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False,ensure_ascii=True)
def sha(x): return hashlib.sha256(encode(x).encode('ascii')).hexdigest()
def identity(spec,rows): return sha([VERSION,spec,sorted(rows,key=lambda r:r['root'])])

def admit(spec,rows,authorized):
    if authorized is not True: raise ValueError('authority denied')
    if type(spec) is not dict or set(spec)!=SPEC or any(type(v) is not int for v in spec.values()): raise ValueError('spec schema')
    if spec['cost_cents']!=0 or not 1<=spec['max_rows']<=1000 or not 1<=spec['max_bytes']<=1048576: raise ValueError('budget denied')
    if type(rows) is not list or not 1<=len(rows)<=spec['max_rows']: raise ValueError('row budget')
    roots=set()
    for row in rows:
        if type(row) is not dict or set(row)!=ROW: raise ValueError('evidence schema')
        root=row['root']
        if type(root) is not str or not 1<=len(root)<=256 or root in roots: raise ValueError('root invalid')
        if any(type(row[k]) is not int or abs(row[k])>10**15 for k in ROW-{'root'}): raise ValueError('numeric boundary')
        if not 0<=row['event']<=row['received']<=row['local']<=spec['cutoff']: raise ValueError('chronology')
        roots.add(root)
    ordered=sorted(rows,key=lambda r:r['root'])
    if len(encode([spec,ordered]).encode('ascii'))>spec['max_bytes']: raise ValueError('byte budget')
    return ordered

def execute(db,spec,rows,authorized=False,*,before_commit=None):
    rows=admit(spec,rows,authorized)
    key=identity(spec,rows); n=len(rows); total=sum(r['value'] for r in rows)
    delta=total-spec['rival']*n
    result=dict(id=key,version=VERSION,grade='fixture',spec_sha=sha(spec),inputs_sha=sha(rows),n=n,total=total,
                verdict='SUPPORTED_FIXTURE' if total>spec['threshold']*n else 'REJECTED',
                rival='ABOVE' if delta>0 else 'BELOW' if delta<0 else 'TIED',cost_cents=0,execution_authorized=False,
                proposal={'parent':key,'status':'REVIEW_REQUIRED','action':'TEST_RIVAL_ON_UNTOUCHED_FIXTURE','max_rows':spec['max_rows'],'max_bytes':spec['max_bytes'],'cost_cents':0})
    with closing(sqlite3.connect(db)) as c:
        c.execute('PRAGMA journal_mode=WAL'); c.execute('PRAGMA synchronous=FULL')
        c.execute('CREATE TABLE IF NOT EXISTS results (id TEXT PRIMARY KEY, body TEXT NOT NULL)')
        with c:
            c.execute('INSERT OR IGNORE INTO results VALUES (?,?)',(key,encode(result)))
            if c.execute('SELECT body FROM results WHERE id=?',(key,)).fetchone()[0]!=encode(result): raise ValueError('receipt conflict')
            if before_commit: before_commit()
    return result

def verify(db,spec,rows):
    """Separate calculation and read-only database access; not independent personnel."""
    try:
        from pathlib import Path
        ordered=admit(spec,rows,True); key=identity(spec,ordered)
        with closing(sqlite3.connect(Path(db).resolve().as_uri()+'?mode=ro',uri=True)) as c:
            row=c.execute('SELECT body FROM results WHERE id=?',(key,)).fetchone()
        if not row: return False
        values=[r['value'] for r in ordered]; avg=Fraction(sum(values),len(values))
        expected={'id':key,'version':VERSION,'grade':'fixture','spec_sha':sha(spec),'inputs_sha':sha(ordered),'n':len(values),'total':sum(values),
          'verdict':'SUPPORTED_FIXTURE' if avg>spec['threshold'] else 'REJECTED','rival':{1:'ABOVE',0:'TIED',-1:'BELOW'}[(avg>spec['rival'])-(avg<spec['rival'])],
          'cost_cents':0,'execution_authorized':False,'proposal':{'parent':key,'status':'REVIEW_REQUIRED','action':'TEST_RIVAL_ON_UNTOUCHED_FIXTURE','max_rows':spec['max_rows'],'max_bytes':spec['max_bytes'],'cost_cents':0}}
        return row[0]==encode(expected)
    except (ValueError,TypeError,KeyError,sqlite3.Error,OverflowError): return False
