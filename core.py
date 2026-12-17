"""Pure, offline audit logic. No external service calls."""
from datetime import datetime, timezone
import math

def integer(v, low=0, high=10**12):
    if type(v) is not int or not low<=v<=high: raise ValueError("invalid integer")
    return v

def number(v, low, high):
    if type(v) not in (int,float) or not low<=v<=high or not math.isfinite(v): raise ValueError("invalid number")
    return v

def sequence(v, limit=10000):
    if not isinstance(v,list) or len(v)>limit: raise ValueError("invalid list")
    return v

def label(v):
    if not isinstance(v,str) or not v.strip() or len(v)>256: raise ValueError("invalid identifier")
    return v

def digest(v):
    if not isinstance(v,str) or len(v)!=64 or any(c not in "0123456789abcdef" for c in v): raise ValueError("invalid SHA256")
    return v

def instant(v):
    if not isinstance(v,str): raise ValueError("invalid timestamp")
    t=datetime.fromisoformat(v.replace("Z","+00:00"))
    if t.tzinfo is None: raise ValueError("timezone required")
    return t.astimezone(timezone.utc)

def audit(d):
    def ph(x):
        if not isinstance(x,str) or len(x)!=16 or any(c not in "0123456789abcdef" for c in x): raise ValueError("invalid 64-bit hash")
        return int(x,16)
    cutoff=integer(d["distance"],0,64)
    cap=number(d["max_reuse_fraction"],0,1)
    archive=[ph(x) for x in sequence(d["archive"],5000)]
    shots=sequence(d["shots"],1000)
    if not shots: raise ValueError("empty timeline")
    total=reused=0; flagged=[]
    for n,s in enumerate(shots):
        h=ph(s["hash"]); dur=integer(s["duration_ms"],1,3600000); total+=dur
        if any((h^old).bit_count()<=cutoff for old in archive):
            flagged.append(n); reused+=dur
    ratio=reused/total
    return {"needs_review":ratio>cap,"reuse_fraction":ratio,"flagged_shots":flagged}
