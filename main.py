import os,json
g=os.getenv
i=g('MAKEFUN_INPUT_DIR','/input')+'/'
o=g('MAKEFUN_OUTPUT_DIR','/output')+'/'
f=os.listdir(i)[0]
d=json.load(open(i+f))
t,v=d['timestamps'],d['values']
m=lambda a:sorted(a)[len(a)//2]
M=m(v)
ta,va=map(list,zip(*[(x,y)for x,y in zip(t,v)if y>.5*M]))
n=len(va)
L='insufficient_data';Q=None
if n>=15 and ta[-1]-ta[0]>=14:
 B=m(va[:12]);S=m([abs(x-B)for x in va[:12]]);T=B+4*S
 E=m(va[-6:]);P=m(va[n//2-3:n//2+4])
 if E<=1.15*B and P<=1.3*B:L='no_change'
 else:
  s=lambda H:next((j for j in range(6,n)if m(va[j:j+6])>H),None)
  O=s(T)or s(1.15*B)
  if O and ta[O-1]-ta[0]>=10 and ta[-1]-ta[O]>=14:
   Q=(ta[O-1]+ta[O])/2 if O else ta[O]
   if P>1.3*B and E<.9*P:L='spike_recovery'
   else:
    p=(O+n)//2;R=m(va[p-3:p+4]);Z=m(va[-12:-6])
    L='sustained_rise' if E>1.3*R or E>1.15*Z else 'step_stable'
open(o+f[:-2]+'out','w').write(json.dumps({'label':L,'onset_time':Q}))
