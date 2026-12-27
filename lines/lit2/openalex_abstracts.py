import urllib.request,urllib.parse,json
for doi in ['https://doi.org/10.1007/s10476-026-00191-z','https://doi.org/10.1016/j.jnt.2026.09.008','https://doi.org/10.48550/arxiv.2610.26756']:
 try:
  w=json.load(urllib.request.urlopen(urllib.request.Request('https://api.openalex.org/works/'+urllib.parse.quote(doi,safe=':/'),headers={'User-Agent':'mailto:r@example.com'}),timeout=30))
  print('\n',w['display_name'],w['publication_year'],w['doi'],w.get('cited_by_count'))
  print('venue',(w.get('primary_location') or {}).get('source',{}).get('display_name'))
  inv=w.get('abstract_inverted_index')
  if inv:
   pos={}
   for word,inds in inv.items():
    for i in inds: pos[i]=word
   print(' '.join(pos[i] for i in sorted(pos))[:4000].encode('ascii','replace').decode())
  else: print('no abstract')
 except Exception as e: print('ERR',repr(e))
