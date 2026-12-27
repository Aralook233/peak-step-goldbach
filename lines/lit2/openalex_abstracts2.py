import urllib.request,urllib.parse,json
for doi in ['https://doi.org/10.1007/978-3-030-67996-5_17','https://doi.org/10.1007/s00208-021-02321-4','https://doi.org/10.1112/blms.12956','https://doi.org/10.1007/s00605-024-02032-3']:
 try:
  w=json.load(urllib.request.urlopen(urllib.request.Request('https://api.openalex.org/works/'+urllib.parse.quote(doi,safe=':/'),headers={'User-Agent':'mailto:r@example.com'}),timeout=30))
  print('\n',w['display_name'],w['publication_year'],w['doi'],w.get('cited_by_count'))
  print('authors',[a['author']['display_name'] for a in w.get('authorships',[])])
  print('venue',(w.get('primary_location') or {}).get('source',{}).get('display_name'))
  inv=w.get('abstract_inverted_index')
  if inv:
   pos={}
   for word,inds in inv.items():
    for i in inds: pos[i]=word
   print(' '.join(pos[i] for i in sorted(pos))[:3500].encode('ascii','replace').decode())
  else: print('no abstract')
 except Exception as e: print('ERR',repr(e))
