"""Read-only ASTRA research memory. Run python recall.py --help."""
import argparse,sqlite3
from pathlib import Path
p=argparse.ArgumentParser(description='Поиск по карточкам и исходным отчётам ASTRA')
p.add_argument('query',help='номер этапа, ID или текст FTS5')
p.add_argument('--limit',type=int,default=12)
p.add_argument('--rel',help='только заданная связь, например против')
args=p.parse_args()
db=sqlite3.connect(Path(__file__).with_name('astra.sqlite').as_uri()+'?mode=ro',uri=True)
q=args.query.strip()
k=f'S{int(q):03}' if q.isdigit() else q.upper()
r=db.execute('SELECT title,summary,next,url,path FROM nodes WHERE id=?',(k,)).fetchone()
if r:
 print(k,r[0],r[1],r[2],r[3] or r[4],sep='\n')
 query='''SELECT n.id,e.rel,n.title,e.note FROM edges e JOIN nodes n ON n.id=CASE WHEN e.a=? THEN e.b ELSE e.a END WHERE (e.a=? OR e.b=?) AND (? IS NULL OR e.rel=?) ORDER BY n.id'''
 for i,t,name,note in db.execute(query,(k,k,k,args.rel,args.rel)):print(i,t,'·',name,('— '+note) if note else '')
else:
 try:
  for i,t,s in db.execute("SELECT id,title,snippet(search,-1,'[',']','…',18) FROM search WHERE search MATCH ? ORDER BY rank LIMIT ?",(q,args.limit)):print(i,t,'\n',s)
 except sqlite3.OperationalError as ex:p.error(str(ex))
