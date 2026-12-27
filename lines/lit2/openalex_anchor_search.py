import urllib.parse, urllib.request, json, time
queries=['Siegel zeros twin primes Goldbach conjecture primes short intervals Matomaki Merikoski','Multiplicative chaos Matomaki Radziwill Tao','Small gaps between primes Maynard','Green Tao Ziegler linear equations in primes','The ternary Goldbach conjecture is true Helfgott','Small gaps between Goldbach primes Akeno','On the level of distribution of Goldbach primes Akeno']
out={}
for q in queries:
 url='https://api.openalex.org/works?'+urllib.parse.urlencode({'search':q,'per-page':5})
 try:
  req=urllib.request.Request(url,headers={'User-Agent':'mailto:research@example.com'})
  d=json.load(urllib.request.urlopen(req,timeout=30))
  print('\nQUERY',q)
  for w in d['results'][:3]:
   print(w['id'],w.get('publication_year'),w['display_name'],w.get('cited_by_count'),w.get('doi'))
   out[w['id']]=w['display_name']
 except Exception as e: print('ERR',e)
 time.sleep(.2)
open(r'F:\GoldBach\hpe_work\lit2\openalex_anchors.json','w',encoding='utf-8').write(json.dumps(out,ensure_ascii=False,indent=2))
