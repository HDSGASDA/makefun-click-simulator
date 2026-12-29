import json, os, random
f=os.listdir('/input')[0]
w=open('/output/'+f[:-3]+'.out','w')
for l in open('/input/'+f):
 if l>' ':
  c=json.loads(l);p=c['clicks_per_second'];d=c['duration_seconds'];r=c['rhythm'];v=c.get('variability',0);T=1000/p;n=int(p*d+1e-9);G=random.Random(c['seed']);k=v*3**.5
  if r=='bursty':
   a=[];m=n
   while m>20:b=min(G.randint(3,20),m-3);a+=[T/2*(1+k*(2*G.random()-1)) for _ in range(~-b)];a+=[T*(b+1)/2];m-=b
   a+=[T/2*(1+k*(2*G.random()-1)) for _ in range(~-m)]
  else:a=[T*(1+k*(2*G.random()-1)) for _ in range(~-n)]
  q=~-n*T/sum(a);a=[x*q for x in a]
  w.write('click_index,timestamp_ms\n1,0\n');t=0
  for i,x in enumerate(a):t+=x;w.write(f'{i+2},{t}\n')
w.close()
