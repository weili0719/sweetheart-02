import json as j,os,re
W=re.findall
l=str.lower
[i]=os.listdir('/input')
d=j.load(open('/input/'+i))
G=W(r'\w+',d['message'])
s={l(x)for x in G if x[2:]}
H=d['history']
R=[y for h in H if h[0]>'c'for w in[W(r'\w+',h[6:])]if{l(x)for x in w if x[2:]}&s for y in w if y!=l(y)]
L='happy yay sad hug tired nap anxious safe angry vent excited hype lonely alone bored game'.split()
open('/output/'+i[:-2]+'out','wb').write(j.dumps({'reply':f"{d['name']}, {L[L.index(d['mood'])+1]} {len(H)} {' '.join(R)}",'remember':[x for x in G if x!=l(x)]}).encode())
