import urllib.request,urllib.parse,json,time
qs=['Goldbach representations correlation shifts','Goldbach representations arithmetic progressions correlation','variance Goldbach representations primes','uniform Hardy-Littlewood prime k tuples growing shifts','prime tuples large shifts asymptotics','Goldbach short intervals log squared','Goldbach primes arithmetic progressions','Goldbach representations gap distribution','reflection symmetry Goldbach representations gaps prime pairs','bounded gaps between Goldbach primes']
for q in qs:
 url='https://api.openalex.org/works?'+urllib.parse.urlencode({'search':q,'filter':'from_publication_date:2020-01-01','per-page':10,'select':'display_name,publication_year,doi,primary_location,cited_by_count'})
 try:
  d=json.load(urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'mailto:research@example.com'}),timeout=30))
  print('\nQ',q,'count',d['meta']['count'])
  for w in d['results']:
   src=(w.get('primary_location') or {}).get('source') or {}
   print(w.get('publication_year'),'|',w['display_name'].encode('ascii','replace').decode(),'|',w.get('doi'),'|',src.get('display_name'))
 except Exception as e: print('ERR',e)
 time.sleep(.3)
