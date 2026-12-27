import urllib.request,urllib.parse,json,time,pathlib
ids={'MM':'https://doi.org/10.48550/arxiv.2112.11412','Maynard':'https://doi.org/10.48550/arxiv.1311.4600','Helfgott':'https://doi.org/10.48550/arxiv.1312.7748','Akeno_small':'https://doi.org/10.48550/arxiv.2508.02769'}
out={}
for name,doi in ids.items():
 try:
  u='https://api.openalex.org/works/'+urllib.parse.quote(doi,safe=':/')
  w=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'mailto:research@example.com'}),timeout=30))
  rows=[]
  for page in [1,2,3]:
   cc=w['cited_by_api_url']+f'&per-page=100&page={page}&select=display_name,publication_year,doi,id,primary_location,type'
   d=json.load(urllib.request.urlopen(urllib.request.Request(cc,headers={'User-Agent':'mailto:research@example.com'}),timeout=30))
   rows+=d['results']
   if len(d['results'])<100: break
  out[name]={'title':w['display_name'],'year':w['publication_year'],'count':w['cited_by_count'],'rows':rows}
  pathlib.Path(r'F:\GoldBach\hpe_work\lit2\cites_'+name+'.json').write_text(json.dumps(out[name],ensure_ascii=False,indent=2),encoding='utf-8')
  print(name,w['cited_by_count'],'downloaded',len(rows))
 except Exception as e: print('ERR',name,repr(e))
 time.sleep(.4)
