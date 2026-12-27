import urllib.parse, urllib.request, xml.etree.ElementTree as ET, time
queries=['all:"iterated local maxima"','all:"iterated maxima" AND all:random','all:"local maxima" AND all:"iid" AND all:iterated','all:"local maxima" AND all:"coarsening"','all:"peaks" AND all:"random sequence" AND all:iterated','all:"strict local maxima" AND all:random','all:"local maxima" AND all:"random variables" AND all:asymptotic','all:"peak" AND all:"decimation" AND all:random']
for q in queries:
 url='http://export.arxiv.org/api/query?'+urllib.parse.urlencode({'search_query':q,'start':0,'max_results':8})
 try:
  raw=urllib.request.urlopen(url,timeout=30).read(); root=ET.fromstring(raw); ns={'a':'http://www.w3.org/2005/Atom'}
  print('\nQUERY',q)
  for e in root.findall('a:entry',ns):
   print(e.find('a:id',ns).text, '|', ' '.join(e.find('a:title',ns).text.split()))
 except Exception as ex: print('ERR',ex)
 time.sleep(1)
