import json,os,statistics as s
m=s.median;U="insufficient_data";N="no_change"
def solve(d):
 t=d["timestamps"];v=d["values"];M=m(v);A=[p for p in zip(t,v)if p[1]>=M/2]
 T,V=zip(*A);n=len(A)
 if n<15 or T[-1]-T[0]<14:return U,None
 B=m(V[:12]);F=B*1.15
 k=next((i for th in(B*1.4,F)for i in range(n-5)if m(V[i:i+6])>th and V[i+8:i+12]and m(V[i+6:i+12])>th),None)
 if k is None:
  if m(V[-5:])>F:return U,None
  return N,None
 if n-k<6 or T[k]-T[0]<10 or T[-1]-T[k]<14 or k<6:return U,None
 E=m(V[-6:]);P=max(m(V[i:i+6])for i in range(k,n-5));o=(T[k-1]+T[k])*.5
 if E<P*.8 and E<B*1.5:return("spike_recovery"if P>B*1.4 else N),o
 j=k+(n-k)//2
 return("sustained_rise"if E>m(V[j:j+6])*1.15 else"step_stable"),o
I=os.getenv("MAKEFUN_INPUT_DIR","/input");O=os.getenv("MAKEFUN_OUTPUT_DIR","/output")
for f in os.listdir(I):
 l,o=solve(json.load(open(I+"/"+f)))
 json.dump({"label":l,"onset_time":o},open(O+"/"+f[:-2]+"out","w"))
