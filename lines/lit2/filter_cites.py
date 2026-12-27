import json,re
for name in ['MM','Maynard','Helfgott','Akeno_small']:
 d=json.load(open(r'F:\GoldBach\hpe_work\lit2\cites_'+name+'.json',encoding='utf-8'))
 print('\n###',name,d['title'],'total',d['count'],'got',len(d['rows']))
 seen=set()
 for w in d['rows']:
  y=w.get('publication_year') or 0; t=w['display_name']; doi=w.get('doi') or ''
  if y<2020: continue
  if 'zenodo' in doi: continue
  if name=='Maynard':
   if not re.search(r'Goldbach|tuple|k-tuple|short interval|correlat|large shift|growing|uniform|chaos|Siegel|additive',t,re.I): continue
  if name=='Helfgott':
   if not re.search(r'Goldbach|binary|ternary|circle method|exceptional|short interval',t,re.I): continue
  key=t.lower()
  if key in seen: continue
  seen.add(key)
  print(y,'|',t.encode('ascii','replace').decode(),'|',doi)
