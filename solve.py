import json,sys,time
from ortools.sat.python import cp_model
DX=[0,1,0,-1];DY=[-1,0,1,0]
mrot=lambda m,k:((m<<(k&3))|(m>>(4-(k&3))))&15
def solve(L,tl):
    C,R,t=L['C'],L['R'],L['t'];n=C*R;md=cp_model.CpModel()
    x=[[md.NewBoolVar(f"x{i}_{k}") for k in range(4)] for i in range(n)]
    for i in range(n):
        md.AddExactlyOne(x[i])
        if t[i][2]==1: md.Add(x[i][0]==1)
    arm=lambda i,d:sum(x[i][k]*((mrot(t[i][0],k)>>d)&1) for k in range(4))
    src=[i for i in range(n) if t[i][3]][0]
    f={};inn=[[] for _ in range(n)];out=[[] for _ in range(n)]
    for i in range(n):
        cx,cy=i%C,i//C
        for d in range(4):
            xx,yy=cx+DX[d],cy+DY[d]
            if 0<=xx<C and 0<=yy<R:
                j=yy*C+xx;e=md.NewBoolVar(f"e{i}_{d}");v=md.NewIntVar(0,n-1,f"f{i}_{d}")
                md.Add(e<=arm(i,d));md.Add(e<=arm(j,(d+2)&3));md.Add(v<=(n-1)*e)
                out[i].append(v);inn[j].append(v)
    for v in range(n):
        md.Add(sum(inn[v])-sum(out[v])==(-(n-1) if v==src else 1))
    md.Minimize(sum(x[i][k]*(0 if t[i][2]==1 else (k-t[i][1])%4) for i in range(n) for k in range(4)))
    s=cp_model.CpSolver();s.parameters.max_time_in_seconds=tl;s.parameters.num_workers=1
    st=s.Solve(md);name=s.StatusName(st)
    if st not in(cp_model.OPTIMAL,cp_model.FEASIBLE):return name,0,None
    ks=[max(range(4),key=lambda k:s.Value(x[i][k])) for i in range(n)]
    return name,int(round(s.ObjectiveValue())),ks
def check(L,ks):
    C,R,t=L['C'],L['R'],L['t'];n=C*R;src=[i for i in range(n) if t[i][3]][0]
    seen={src};q=[src]
    for c in q:
        m=mrot(t[c][0],ks[c])
        for d in range(4):
            if not(m>>d&1):continue
            x,y=c%C+DX[d],c//C+DY[d]
            if not(0<=x<C and 0<=y<R):continue
            j=y*C+x
            if j not in seen and (mrot(t[j][0],ks[j])>>((d+2)&3))&1:seen.add(j);q.append(j)
    return len(seen)==n
LV=json.load(open('/tmp/levels.json'));res=[]
a,b=int(sys.argv[1]),int(sys.argv[2])
for l in range(a,b+1):
    L=LV[l-1];t0=time.time();name,mn,ks=solve(L,40)
    ok=ks is not None and check(L,ks)
    cost=sum(0 if L['t'][i][2]==1 else (ks[i]-L['t'][i][1])%4 for i in range(len(ks))) if ks else 0
    par=sum((p-s%p)%p for m,s,p,sr in L['t'])
    res.append(dict(l=l,status=name,min=mn,par=par,ok=ok,cost=cost,ks=ks,sec=round(time.time()-t0,1)))
    print(l,name,mn,par,ok,cost==mn,res[-1]['sec'],flush=True)
    json.dump(res,open(f'/tmp/res_{a}_{b}.json','w'))
