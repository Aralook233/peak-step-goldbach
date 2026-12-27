import urllib.request,urllib.parse,json,time
ids={'MM':'https://doi.org/10.48550/arxiv.2112.11412','Maynard':'https://doi.org/10.48550/arxiv.1311.4600','Helfgott':'https://doi.org/10.48550/arxiv.1312.7748','Akeno_small':'https://doi.org/10.48550/arxiv.2508.02769'}
for name,doi in ids.items():
 try:
  u='https://api.openalex.org/works/'+urllib.parse.quote(doi,safe=':/')
  w=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'mailto:research@example.com'}),timeout=30))
  print('\n',name,w['id'],w['display_name'],w['cited_by_count'])
  cc=w['cited_by_api_url']+'&per-page=100&select=display_name,publication_year,doi,id,primary_location'
  d=json.load(urllib.request.urlopen(urllib.request.Request(cc,headers={'User-Agent':'mailto:research@example.com'}),timeout=30))
  for x in d['results']:
   if x.get('publication_year',0)>=2020:
    print(' ',x.get('publication_year'),x['display_name'],x.get('doi'))
 except Exception as e: print('ERR',name,e)
 time.sleep(.3)
