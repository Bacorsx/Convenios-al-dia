import random, statistics as st
# name: grupo SUBDERE, asignado, publico(asig), transf, rend, aprob, obs, revis (2023-2026, MM$) ; cohorte 2023: transf, rend, aprob, obs, revis
D = {
"Coquimbo":    (2,199317,182709,169705,129079,62611,10466,56001, 14397,12780,12471,259,49),
"La Serena":   (2,181874,120019,166150,127286,82828,13140,31317, 30373,27110,26412,236,462),
"Ovalle":      (3,67788,63304,64101,53998,44410,1065,8523, 12907,11910,11522,285,102),
"Illapel":     (3,24359,23399,22065,18554,16315,253,1984, 3479,3201,3201,0,0),
"Andacollo":   (3,5226,5087,4582,2809,2188,95,524, 637,601,473,0,128),
"Los Vilos":   (4,13794,12985,11115,7681,6005,591,1084, 1796,1636,1251,252,133),
"Vicuña":      (4,14574,13264,13257,9315,7500,439,1375, 2292,1976,1804,29,141),
"Paihuano":    (4,7681,7368,7363,4760,3570,476,713, 1279,1145,897,214,32),
"Monte Patria":(5,29001,28282,24348,18555,15007,569,2978, 4159,3851,3576,164,110),
"Salamanca":   (5,24722,23679,14678,9504,6412,912,2179, 2145,1598,1229,274,94),
"Canela":      (5,11738,11304,10947,8166,6440,445,1279, 1904,1779,1415,177,185),
"Punitaqui":   (5,10993,10768,10559,8083,5811,438,1833, 2062,1604,1207,289,107),
"Combarbalá":  (5,11809,11086,10437,7399,5375,518,1504, 1466,1295,998,51,244),
"Río Hurtado": (5,7976,7710,7499,5730,4156,731,842, 1286,1147,867,279,0.836),
"La Higuera":  (5,7569,7530,6353,4317,2792,702,822, 1741,1098,857,240,0),
}
# check identity rendido = aprob + obs + revis
for k,v in D.items():
    g,a,p,t,r,ap,o,rv,t3,r3,ap3,o3,rv3=v
    assert abs(r-(ap+o+rv))<=3, (k,r,ap+o+rv)
    assert abs(r3-(ap3+o3+rv3))<=3, (k,r3,ap3+o3+rv3)
rows={}
for k,v in D.items():
    g,a,p,t,r,ap,o,rv,t3,r3,ap3,o3,rv3=v
    A=r3/t3            # cumplimiento cohorte 2023
    B=1-o/r            # calidad 2023-2026
    C=ap/r             # resolución 2023-2026
    rows[k]=dict(g=g,pub=p/a,A=A,B=B,C=C,obs=o/r,t=t)
def igc(w): return {k:100*(w[0]*x['A']+w[1]*x['B']+w[2]*x['C']) for k,x in rows.items()}
base=igc((0.4,0.4,0.2))
order=sorted(base,key=lambda k:-base[k])
rank={k:i+1 for i,k in enumerate(order)}
def ranks(s):
    o=sorted(s,key=lambda k:-s[k]); return {k:i+1 for i,k in enumerate(o)}
def spearman(r1,r2):
    n=len(r1); d=sum((r1[k]-r2[k])**2 for k in r1); return 1-6*d/(n*(n*n-1))
alts={"iguales (1/3)":(1/3,1/3,1/3),"sin resolución (0.5/0.5/0)":(0.5,0.5,0),"calidad primero (0.25/0.5/0.25)":(0.25,0.5,0.25),"cumplimiento primero (0.5/0.25/0.25)":(0.5,0.25,0.25)}
print("SENSIBILIDAD (Spearman vs base 0.4/0.4/0.2):")
for n,w in alts.items(): print(f"  {n}: {spearman(rank,ranks(igc(w))):.3f}")
random.seed(42); N=5000; rr={k:[] for k in rows}
for _ in range(N):
    x=[random.gammavariate(1,1) for _ in range(3)]; s=sum(x); w=[y/s for y in x]
    r=ranks(igc(w))
    for k in rows: rr[k].append(r[k])
def pct(l,q): l=sorted(l); return l[int(q*(len(l)-1))]
print("\nCOMUNA | grupo | %pub | A cohorte23 | B calidad | C resol | IGC-0 | rank | rango P5-P95 (5000 pesos aleatorios)")
for k in order:
    x=rows[k]
    print(f"{k} | {x['g']} | {x['pub']*100:.0f}% | {x['A']*100:.1f} | {x['B']*100:.1f} | {x['C']*100:.1f} | {base[k]:.1f} | {rank[k]} | {pct(rr[k],.05)}-{pct(rr[k],.95)}")
print("\nPROMEDIO POR GRUPO SUBDERE (IGC-0, simple):")
for g in (2,3,4,5):
    ks=[k for k in rows if rows[k]['g']==g]
    print(f"  grupo {g}: n={len(ks)} media={st.mean(base[k] for k in ks):.1f} min={min(base[k] for k in ks):.1f} max={max(base[k] for k in ks):.1f}")
print("\nDENTRO DE GRUPO (puntaje relativo a la mediana del grupo):")
for g in (2,3,4,5):
    ks=[k for k in rows if rows[k]['g']==g]; m=st.median(base[k] for k in ks)
    print("  g%d: "%g + ", ".join(f"{k} {base[k]-m:+.1f}" for k in sorted(ks,key=lambda k:-base[k])))
# correlations
import math
def corr(x,y):
    mx,my=st.mean(x),st.mean(y); return sum((a-mx)*(b-my) for a,b in zip(x,y))/math.sqrt(sum((a-mx)**2 for a in x)*sum((b-my)**2 for b in y))
ks=list(rows)
print("\nCorrelación entre componentes (Pearson, n=15):")
print(f"  A-B {corr([rows[k]['A'] for k in ks],[rows[k]['B'] for k in ks]):.2f} | A-C {corr([rows[k]['A'] for k in ks],[rows[k]['C'] for k in ks]):.2f} | B-C {corr([rows[k]['B'] for k in ks],[rows[k]['C'] for k in ks]):.2f}")
print(f"  IGC-0 vs log(transferido) {corr([base[k] for k in ks],[math.log(rows[k]['t']) for k in ks]):.2f}")
# region
T3=sum(v[8] for v in D.values()); R3=sum(v[9] for v in D.values()); R=sum(v[4] for v in D.values()); O=sum(v[6] for v in D.values()); AP=sum(v[5] for v in D.values())
print(f"\nREGIÓN: A={R3/T3*100:.1f} B={(1-O/R)*100:.1f} C={AP/R*100:.1f} IGC-0={100*(0.4*R3/T3+0.4*(1-O/R)+0.2*AP/R):.1f}")
