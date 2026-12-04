import json,os,re
M={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'woohoo','lonely':'beside','bored':'game'}
W=re.compile(r'[^\W_]+')
w=lambda s:W.findall(s)
n=lambda s:[x for x in w(s)if x!='I'and x[0].isupper()]
I=os.environ.get('MAKEFUN_INPUT_DIR','/input');O=os.environ.get('MAKEFUN_OUTPUT_DIR','/output')
os.makedirs(O,exist_ok=True)
for f in sorted(os.listdir(I)):
 if f.endswith('.in'):
  c=json.load(open(os.path.join(I,f),encoding='utf-8'))
  mw={x.lower()for x in w(c['message'])if len(x)>=3}
  up=[];lc=''
  for h in c['history']:
   if h.startswith('user: '):
    t=h[6:]
    if any(len(x)>=3 and x.lower()in mw for x in w(t)):up.append(t)
   elif h.startswith('companion: '):lc=h[11:]
  r=[]
  for t in up:
   for x in n(t):
    if x not in r:r.append(x)
  rem=[];cur=''
  for x in n(c['message']):
   s=(cur+', '+x)if cur else 'met '+x
   if len(s)>100:
    if cur:rem.append(cur)
    cur='met '+x if len('met '+x)<=100 else x
   else:cur=s
  if cur:rem.append(cur)
  if len(rem)>10:
   rem=[];cur=''
   for x in n(c['message']):
    s=(cur+', '+x)if cur else x
    if len(s)>100:rem.append(cur);cur=x
    else:cur=s
   if cur:rem.append(cur)
   rem=rem[:10]
  p='Oh %s, %s!'%(c['name'],M[c['mood']])
  if r:p+=' I remember '+', '.join(r)+'.'
  p+=' Tell me more.'
  if len(p)>400:p='Oh %s, %s! %s'%(c['name'],M[c['mood']],', '.join(r))
  if lc and [x.lower()for x in w(p)]==[x.lower()for x in w(lc)]:p=p[:-1]+' please.'
  open(os.path.join(O,f[:-3]+'.out'),'w').write(json.dumps({'reply':p,'remember':rem})+'\n')
