"""Build the equality-only input from a local ASTRA-376 tokens.tsv."""
import csv,sys
rows=list(csv.DictReader(open(sys.argv[1]),delimiter='\t'))
keep={r['w'] for r in rows if r['page']=='f96r'}|set('cpheol cpheal cheodain cheodaiin archeody qokeedy'.split())
keys={}
with open('tokens.tsv','w') as f:
 out=csv.DictWriter(f,fieldnames=rows[0],delimiter='\t',lineterminator='\n');out.writeheader()
 for r in rows:
  if r['w'] not in keep:r['w']=keys.setdefault(r['w'],'w'+str(len(keys)))
  out.writerow(r)
