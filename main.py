import json,os,re
W=re.compile(r'[^\W_]+')
F=W.findall
M={'happy':'yay','sad':'hug','tired':'nap','anxious':'calm','angry':'vent','excited':'woohoo','lonely':'friend','bored':'game'}
def N(t):return[w for w in F(t)if w[0].isupper()and w!='I']
f=sorted(x for x in os.listdir('/input')if x.endswith('.in'))[0]
d=json.load(open('/input/'+f,encoding='utf-8'))
n=d['name'];h=d['history'];s=d['message']
m={w.lower()for w in F(s)if len(w)>2}
r=[]
for l in h:
 if l[:6]=='user: 'and m&{w.lower()for w in F(l[6:])if len(w)>2}:
  for w in N(l[6:]):
   if w not in r:r.append(w)
q=[]
for w in N(s):
 if w not in q:q.append(w)
e=[]
while q:
 c=q.pop(0)
 while q and len(c)+1+len(q[0])<101:c+=' '+q.pop(0)
 e.append(c)
p=n+', '+M[d['mood']]+(' '+' '.join(r)if r else '')+' always'
L=[l[11:]for l in h if l[:11]=='companion: ']
if L and[w.lower()for w in F(p)]==[w.lower()for w in F(L[-1])]:p+=' again'
os.makedirs('/output',exist_ok=True)
open('/output/'+f[:-3]+'.out','w',encoding='utf-8').write(json.dumps({'reply':p,'remember':e[:10]},ensure_ascii=False)+'\n')
