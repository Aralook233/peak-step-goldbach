import urllib.parse, urllib.request, json, time
queries=['iterated local maxima random sequence','iterated maxima iid sequence','local maxima random sequence coarsening','repeated local maxima random permutation','peaks random permutation iterated','local maxima iid gaps retention','iterated peak detection random','random sequence local maxima sums blocks']
for q in queries:
 url='https://api.openalex.org/works?'+urllib.parse.urlencode({'search':q,'per-page':8,'select':'display_name,publication_year,doi,id,primary_location'})
 try:
  req=urllib.request.Request(url,headers={'User-Agent':'research-agent/1.0 mailto:test@example.com'})
  d=json.load(urllib.request.urlopen(req,timeout=30))
  print('\nQUERY',q,'count',d.get('meta',{}).get('count'))
  for w in d.get('results',[]): print(w.get('publication_year'),w.get('display_name'),w.get('doi'))
 except Exception as ex: print('ERR',ex)
 time.sleep(.3)
