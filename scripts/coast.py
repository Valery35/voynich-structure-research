"""Optional regeneration from Natural Earth ne_50m_land.geojson, Shapely 2."""
import json,sys
from shapely.geometry import shape,box
from pathlib import Path
src=json.loads(Path(sys.argv[1]).read_text())
for name,x,y,w,h in [('italy',5,46.8,9,4.2),('europe',2,52,21,13)]:
    bounds=box(x,y-h,x+w,y)
    paths=[]
    for f in src['features']:
        land=shape(f['geometry']).intersection(bounds).simplify(.007)
        for g in getattr(land,'geoms',[land]):
            if g.area<.002: continue
            paths.append('M'+' '.join(f'{(a-x)*900/w:.1f},{(y-b)*640/h:.1f}' for a,b in g.exterior.coords)+'Z')
    Path(f'docs/{name}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 900 640"><path fill="#eee7d6" stroke="#978f73" stroke-width="1.5" d="{"".join(paths)}"/></svg>\n')
