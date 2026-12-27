import urllib.request,urllib.parse,json,time,pathlib
ids={'ChirreHagen':'https://doi.org/10.48550/arxiv.2512.23534','CullyDudek':'https://doi.org/10.48550/arxiv.2206.00433'}
for name,doi in ids.items():
 try:
  u='https://api.openalex.org/works/'+urllib.parse.quote(doi,safe=':/')
  w=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'mailto:research@example.com'}),timeout=30))
  print('\n',name,w['display_name'],w['cited_by_count'],w['id'])
  d=json.load(urllib.request.urlopen(urllib.request.Request(w['cited_by_api_url']+'&per-page=100&select=display_name,publication_year,doi',headers={'User-Agent':'mailto:research@example.com'}),timeout=30))
  for x in d['results'][:30]: print(x.get('publication_year'),'|',x['display_name'].encode('ascii','replace').decode(),'|',x.get('doi'))
 except Exception as e: print('ERR',repr(e))
 time.sleep(.3)
