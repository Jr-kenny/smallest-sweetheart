import json,re,os
W=lambda s:re.findall(r"[^\W_]+",s)
N=lambda s:[w for w in W(s) if w[0].isupper() and w!="I"]
M=dict(zip("happy sad tired anxious angry excited lonely bored".split(),"yay sorry rest breathe vent thrilling company game".split()))
for f in sorted(os.listdir("/input")):
 if f[-3:]!=".in":continue
 d=json.load(open("/input/"+f,encoding="utf-8"))
 mw={w.lower() for w in W(d["message"]) if len(w)>2}
 rec=[]
 for h in d["history"]:
  if h[:6]=="user: " and mw&{w.lower() for w in W(h[6:]) if len(w)>2}:
   rec+=[n for n in N(h[6:]) if n not in rec]
 r=d["name"]+", "+M[d["mood"]]+("!" if not rec else ": "+", ".join(rec)+".")
 lc=[h[11:] for h in d["history"] if h[:11]=="companion: "]
 if lc and [w.lower() for w in W(r)]==[w.lower() for w in W(lc[-1])]:r=r[:-1]+" truly."
 rem=[];cur=""
 for n in N(d["message"]):
  if n in cur.split():continue
  if len(cur)+len(n)>99:rem+=[cur];cur=n
  else:cur=(cur+" "+n).strip()
 if cur:rem+=[cur]
 open("/output/"+f[:-3]+".out","w",encoding="utf-8").write(json.dumps({"reply":r,"remember":rem[:10]},ensure_ascii=False)+"\n")
