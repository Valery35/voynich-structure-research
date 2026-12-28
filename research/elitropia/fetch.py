from urllib.request import urlopen
from zipfile import ZipFile
from io import BytesIO
from pathlib import Path
src=Path(__file__).resolve().parent
url='https://raw.githubusercontent.com/Svedkim/Voynich-research-2026/820132e8ae2a1812ee92c73967575d778bd74744/EXPLORATORY/2026-12-26_HERBAL_98/Voynich_98_Evidence.zip'
with ZipFile(BytesIO(urlopen(url).read())) as z:
 (src/'large.psv').write_bytes(z.read('large.psv'))
for file in ['pairs.csv','frame_cases.csv']:
 (src/file).write_bytes(urlopen('https://raw.githubusercontent.com/alxbouchard/voynich-research/789dfc0cc1dbf6116df8595f8506d9075655f272/research/2026-12-28-round-22/results/'+file).read())
