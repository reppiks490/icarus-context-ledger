"""Run the byte-matched upstream function excerpt, not the entire Engine module."""
import copy
import json
from datetime import datetime, timedelta, timezone
import upstream_excerpt as u
from upstream_timeutil import parse_aware_utc
u.datetime, u.timezone, u.parse_aware_utc = datetime, timezone, parse_aware_utc
NOW = datetime(2026, 12, 7, 7, 43, tzinfo=timezone.utc)

def inputs():
    return ({'canonical_gate': {'conclusion':'success','at':(NOW-timedelta(seconds=1)).isoformat()},
             'peer_packet_age_s':1,'malformed_events':[],
             'scheduled_runs_24h':{'canonical_gate':{'attempted':4,'succeeded':2}}},
            {'components':{'canonical_gate':{'max_age_s':60},'peer_packet':{'mode':'input','max_age_s':60}},
             'delivery':{'canonical_gate':{'mode':'scheduled','delivery_floor_24h':2,'schedule_derivation':'remote'}}})

def cases():
    for name in ('clean','missing_attempted','success_exceeds_attempts','negative_attempted','nan_age','inf_bound','nan_floor','bool_floor','future_40ms','over_bound_40ms','fallback','chained_unknown'):
        s,p=inputs(); v=s['scheduled_runs_24h']['canonical_gate']; row=p['delivery']['canonical_gate']
        if name=='missing_attempted': v.pop('attempted')
        elif name=='success_exceeds_attempts': v['attempted']=1
        elif name=='negative_attempted': v['attempted']=-1
        elif name=='nan_age': s['peer_packet_age_s']=float('nan')
        elif name=='inf_bound': p['components']['canonical_gate']['max_age_s']=float('inf'); s['canonical_gate']['at']=(NOW-timedelta(days=999)).isoformat()
        elif name=='nan_floor': row['delivery_floor_24h']=float('nan'); v['succeeded']=0
        elif name=='bool_floor': row['delivery_floor_24h']=True; v['succeeded']=1
        elif name=='future_40ms': s['canonical_gate']['at']=(NOW+timedelta(milliseconds=40)).isoformat()
        elif name=='over_bound_40ms': s['canonical_gate']['at']=(NOW-timedelta(seconds=60,milliseconds=40)).isoformat()
        elif name=='fallback': row['schedule_derivation']='default-fallback'; row['delivery_floor_24h']=1;v['succeeded']=1
        elif name=='chained_unknown': p['delivery']['chained']={'mode':'chained'}
        yield name,s,p

if __name__=='__main__':
    for name,s,p in cases():
        print(name, *u.assess(s,NOW,p),sep=' | ')
