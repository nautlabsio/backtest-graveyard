"""Clip claim (a popular market-profile claim): a naked POC (a prior day's POC never traded again) 'acts as a magnet for price'.
Test on 1-minute ES/NQ futures data, RTH 09:30-16:00 ET, 2015-2026-07: POC = price with the most volume (1-minute volume at the bar's close, tick grid).
A POC is NAKED if no later bar of its own day after 15:00 ... (simplified: the next day opens away from it). For every day d, take the POC of d and ask:
within the next 1 / 5 / 10 sessions, does price trade at it? PLACEBO: a price at the SAME distance from the next open on the other side,
and a price at the same distance on the same side from a random other day's POC distance. Magnet = real hit-rate above placebo."""
# Usage: python test.py ES.parquet NQ.parquet   (1-minute bars: ts (UTC), instrument_id, high, low, close, volume; see DATA.md)
import sys,numpy as np,pandas as pd
ET='America/New_York'
def days(p):
    d=pd.read_parquet(p,columns=['ts','instrument_id','high','low','close','volume'])
    et=pd.to_datetime(d.ts,utc=True).dt.tz_convert(ET); m=et.dt.hour*60+et.dt.minute
    d=d[(m>=570)&(m<960)].assign(day=et.dt.tz_localize(None).dt.normalize()[(m>=570)&(m<960)])
    out=[]
    for day,g in d.groupby('day'):
        if len(g)<380 or g.instrument_id.nunique()!=1: continue
        px=(g.close*4).round()/4; vp=g.volume.groupby(px).sum()
        out.append(dict(day=day,k=g.instrument_id.iloc[0],o=g.close.iloc[0],h=g.high.max(),l=g.low.min(),poc=vp.idxmax()))
    return pd.DataFrame(out)
rng=np.random.default_rng(11)
for name,p in (('ES',sys.argv[1]),('NQ',sys.argv[2])):
    D=days(p)
    D=D[D.day>='2015-01-01'].reset_index(drop=True)
    res={1:[],5:[],10:[]}; plc={1:[],5:[],10:[]}; opp={1:[],5:[],10:[]}
    dists=[]
    for i in range(len(D)-10):
        n1=D.iloc[i+1]
        if n1.k!=D.iloc[i].k: continue
        lv=D.poc.iloc[i]; o=n1.o
        if n1.l<=lv<=n1.h and abs(o-lv)<1e-9: continue
        dist=lv-o; dists.append(dist)
        for N in (1,5,10):
            W=D.iloc[i+1:i+1+N]
            if W.k.nunique()!=1: continue
            hit=((W.l<=lv)&(W.h>=lv)).any(); res[N].append(hit)
            lv2=o-dist; opp[N].append(((W.l<=lv2)&(W.h>=lv2)).any())
    dists=np.array(dists)
    j=0
    for i in range(len(D)-10):
        n1=D.iloc[i+1]
        if n1.k!=D.iloc[i].k: continue
        o=n1.o; dd=dists[rng.integers(len(dists))]; lv3=o+dd
        for N in (1,5,10):
            W=D.iloc[i+1:i+1+N]
            if W.k.nunique()!=1: continue
            plc[N].append(((W.l<=lv3)&(W.h>=lv3)).any())
    for N in (1,5,10):
        print(f"{name} within {N:>2} session(s): prior-day POC traded {np.mean(res[N])*100:.1f}% (n {len(res[N])}) · mirror price (same distance, other side of the open) {np.mean(opp[N])*100:.1f}% · random distance {np.mean(plc[N])*100:.1f}%")
