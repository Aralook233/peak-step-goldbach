import urllib.parse,urllib.request,json,time
queries=['iterated local maxima random sequence','iterated peaks random permutation','local maxima iid sequence repeated smoothing','coarsening local maxima random sequence','iterated extrema random sequence renormalization','peak density iterated random sequence']
for q in queries:
 url='https://api.semanticscholar.org/graph/v1/paper/search?'+urllib.parse.urlencode({'query':q,'limit':8,'fields':'title,year,authors,url,abstract'})
 try:
  req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0'})
  d=json.load(urllib.request.urlopen(req,timeout=30))
  print('\nQ',q,'total',d.get('total'))
  for p in d.get('data',[]): print(p.get('year'),p.get('title'),p.get('url'))
 except Exception as e: print('ERR',e)
 time.sleep(3)
