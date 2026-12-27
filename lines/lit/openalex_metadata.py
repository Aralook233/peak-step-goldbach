import urllib.parse,urllib.request,json
for q in ['PEAKS AND EULERIAN NUMBERS IN A RANDOM SEQUENCE','Central Limit Theorem for Peaks of a Random Permutation in a Fixed Conjugacy Class']:
 url='https://api.openalex.org/works?'+urllib.parse.urlencode({'search':q,'per-page':3})
 try:
  d=json.load(urllib.request.urlopen(urllib.request.Request(url,headers={'User-Agent':'research/1.0'}),timeout=30))
  print('\n',q)
  for w in d['results']:
   print(w['display_name'],w['publication_year'],w.get('doi'),[a['author']['display_name'] for a in w.get('authorships',[])],w.get('primary_location',{}).get('source',{}).get('display_name') if w.get('primary_location') else '')
 except Exception as e: print(e)
