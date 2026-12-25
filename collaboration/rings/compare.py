"""ASTRA ring cards. Python 3.10+, standard library only."""
import argparse
import base64
import csv
import hashlib
import html
import io
import itertools
import json
import math
import re
import statistics
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
LOCK = "520b9856ce764c2bf4a1690ebd6a07a79e1cddbd187ff96dbbe62f15a395f0e5"
CARDS = range(1, 52)
NAMES = ("ASTRA", "Alex", "BTTP")
COLORS = ("#0061ff", "#d40056", "#00844b")
MISSING = {"", "-", "?", "na", "n/a", "unknown", "unclear"}
NUMBER = r"(?:\d+(?:\.\d*)?|\.\d+)"
XY = re.compile(rf"({NUMBER})(?:\s*[,]\s*|\s+)({NUMBER})")


def coords(value):
    if value.strip().lower() in MISSING:
        return []
    matches = list(XY.finditer(value))
    if not matches or re.sub(r"[\s,;()\[\]]", "", XY.sub("", value)):
        raise ValueError(f"unrecognised coordinates {value!r}")
    points = [tuple(map(float, m.groups())) for m in matches]
    if any(v > 200 for p in points for v in p):
        raise ValueError("use 0..200 card coordinates")
    return points


def parse(row):
    result = dict(row)
    for field in ("hand", "shoulder", "mark"):
        pts = coords(row[field])
        if len(pts) > 1:
            raise ValueError(f"multiple points in {field}")
        result[field] = pts[0] if pts else None
    s = row["vertices"].strip().lower()
    if s in MISSING:
        result["lines"] = None
    elif s in ("none", "no", "0", "[]"):
        result["lines"] = []
    else:
        lines = [coords(piece) for piece in s.split("|")]
        if any(len(set(line)) < 2 for line in lines):
            raise ValueError("each stroke needs at least two distinct points")
        result["lines"] = lines
    return result


def read_form(data):
    text = data.decode("utf-8-sig")
    delimiter = max(",;\t", key=text.splitlines()[0].count) if text.strip() else ","
    rows = csv.DictReader(io.StringIO(text), delimiter=delimiter, strict=True)
    if not rows.fieldnames:
        raise ValueError("empty form")
    rows.fieldnames = [x.strip().lower() for x in rows.fieldnames]
    if len(set(rows.fieldnames)) != len(rows.fieldnames) or not set(
            "card hand mark shoulder vertices".split()).issubset(rows.fieldnames):
        raise ValueError("check form.csv headers")
    out = {}
    for row in rows:
        try:
            if None in row or None in row.values():
                raise ValueError("wrong number of fields, quote x,y cells")
            n = int(row["card"])
            if n not in CARDS or n in out:
                raise ValueError("invalid or duplicate card")
            out[n] = parse(row)
        except ValueError as exc:
            raise ValueError(f"CSV line {rows.line_num}: {exc}") from exc
    if set(out) != set(CARDS):
        raise ValueError(f"missing rows {sorted(set(CARDS)-set(out))}, retain blank cards")
    if not any(r["hand"] or r["lines"] is not None for r in out.values()):
        raise ValueError("no hand or stroke scores")
    return out


def original(data):
    if hashlib.sha256(data).hexdigest() != LOCK:
        raise ValueError("original points differ from the frozen first pass")
    result = {}
    for line in data.decode().splitlines():
        card, quality, *pts = line.split()
        shoulder, hand, mark = (pts + ["-"]*3)[:3]
        result[int(card)] = parse(dict(quality=quality, hand=hand, shoulder=shoulder,
                                       mark=mark, vertices=" ".join(pts[3:])))
    return result


def diameter(pts):
    return max(math.dist(a, b) for a, b in itertools.combinations(pts, 2))


def endpoints(lines):
    # A single orientation for each path across the entire group.
    candidates = []
    for flips in itertools.product((0, 1), repeat=len(lines)-1):
        oriented = [lines[0]] + [line[::-1] if flip else line
                                  for line, flip in zip(lines[1:], flips)]
        a, b = [diameter([line[i] for line in oriented]) for i in (0, -1)]
        candidates.append((max(a, b), a+b, a, b, flips))
    worst, _, a, b, flips = min(candidates)
    return dict(ends=worst, end1=a, end2=b, reversed="".join(map(str, flips)),
                path_spread=spread([sum(map(math.dist, line, line[1:])) for line in lines]),
                chord_spread=spread([math.dist(line[0], line[-1]) for line in lines]))


def spread(nums):
    return max(nums)-min(nums)


def score(n, ids, forms):
    rows = [forms[i][n] for i in ids]
    counts = [len(r["lines"]) if r["lines"] is not None else "?" for r in rows]
    if 0 in counts and any(c not in ("?", 0) for c in counts):
        status = "presence_disagreement"
    elif "?" in counts:
        status = "unknown"
    elif 0 in counts:
        status = "none"
    elif max(counts) > 1:
        status = "multiple_review"
    else:
        status = "single_each"
    row = dict(card=n, group="+".join(NAMES[i] for i in ids),
               pieces="/".join(map(str, counts)), status=status)
    for key in ("hand", "shoulder", "mark"):
        pts = [r[key] for r in rows]
        row[key] = diameter(pts) if all(pts) else None
    for field, a, b in (("reach_spread","shoulder","hand"),("gap_spread","hand","mark")):
        row[field] = (spread([math.dist(r[a], r[b]) for r in rows])
                      if all(r[a] and r[b] for r in rows) else None)
    if status == "single_each":
        row.update(endpoints([r["lines"][0] for r in rows]))
    return row


def summary(rows):
    for group, block in itertools.groupby(rows, key=lambda x: x["group"]):
        cards = list(block)
        for key in ("hand","shoulder","mark","reach_spread","gap_spread","ends",
                    "path_spread","chord_spread"):
            vals = sorted(r[key] for r in cards if r.get(key) is not None)
            n = len(vals)
            yield dict(group=group, metric=key, n=n, excluded=len(cards)-n,
                       median=statistics.median(vals) if n else None,
                       p90=vals[math.ceil(.9*n)-1] if n else None,
                       **{f"within_{t}px":sum(v <= t for v in vals) if n else None
                          for t in (5,10,15)})


def write(path, rows):
    fields = list(dict.fromkeys(k for row in rows for k in row))
    with path.open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        for row in rows:
            writer.writerow({k:round(v, 3) if isinstance(v,float) else v for k,v in row.items()})


def report(out, forms, rows, stats):
    def px(x):
        return "—" if x is None else f"{x:.1f}"
    parts = ['''<!doctype html><html lang="ru"><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>ASTRA · Три разметки</title><style>
body{font:16px/1.5 system-ui;max-width:980px;margin:auto;padding:1em;background:#faf9f4;color:#163533}
td,th{padding:.35em;text-align:right;border-bottom:1px solid #ccc}
section{display:grid;grid-template-columns:repeat(auto-fit,minmax(275px,1fr));gap:12px}
article{background:white;padding:12px}svg{width:100%}label{margin-right:1em;font-weight:bold}
header{position:sticky;top:0;background:#faf9f4;padding:.6em 0;z-index:1}
</style><h1>Кисти и тонкие линии</h1>
<p>Максимальное расхождение в пикселях карточки. В последней колонке указано число совпадений при допуске 10 пикселей. Для линии оба конца должны попасть в допуск.</p>
<div style="overflow:auto"><table><tr><th>Группа</th><th>Признак</th><th>Из 51</th><th>Медиана</th><th>P90</th><th>≤10</th></tr>''']
    for s in stats:
        if s["metric"] in ("hand","ends"):
            name = "Кисть" if s["metric"]=="hand" else "Концы"
            parts.append(f'<tr><td>{s["group"]}</td><td>{name}</td><td>{s["n"]}</td>'
                         f'<td>{px(s["median"])}</td><td>{px(s["p90"])}</td>'
                         f'<td>{s["within_10px"] if s["n"] else "—"}</td></tr>')
    parts.append('</table></div><p>Круг — кисть, квадраты — концы штриха. Число фрагментов в порядке легенды. ? — нет оценки, 0 — явно отмечено отсутствие. Первыми показаны наибольшие расхождения троих. Несколько фрагментов требуют ручной сверки.</p><header>')
    for i,c in enumerate(COLORS):
        parts.append(f'''<label style="color:{c}"><input type="checkbox" checked onchange="document.querySelectorAll('.r{i}').forEach(e=>e.style.display=this.checked?'':'none')">{NAMES[i]}</label>''')
    parts.append('</header><section>')
    with zipfile.ZipFile(HERE/"blind-kit.zip") as kit:
        for j in range(5):
            data = base64.b64encode(kit.read(f"blind{j+1}.png")).decode()
            parts.append(f'<svg width="0" height="0" style="position:absolute"><defs><image id="s{j}" width="840" height="648" href="data:image/png;base64,{data}"/></defs></svg>')
    for row in sorted(rows[:51], key=lambda r:max(r["hand"] or 0,r.get("ends",0)), reverse=True):
        n = row["card"]
        j, k = divmod(n-1,12)
        parts.append(f'<article><b>№ {n}</b> · кисть {px(row["hand"])} · концы {px(row.get("ends"))}'
                     f'<br>Фрагменты {row["pieces"]}<svg viewBox="0 0 200 200">'
                     f'<use href="#s{j}" x="{-210*(k%4)}" y="{-216*(k//4)-16}"/>')
        for i, form in enumerate(forms):
            r = form[n]
            parts.append(f'<g class="r{i}" fill="none" stroke="{COLORS[i]}" stroke-width="1.5">')
            if r["hand"]:
                x,y = r["hand"]
                parts.append(f'<circle cx="{x}" cy="{y}" r="{4+2*i}"/>')
            for line in r["lines"] or []:
                pts = " ".join(f"{x},{y}" for x,y in line)
                parts.append(f'<polyline points="{pts}"/>')
                for x,y in (line[0],line[-1]):
                    parts.append(f'<rect x="{x-2}" y="{y-2}" width="4" height="4"/>')
            parts.append('</g>')
        parts.append('</svg>')
        for i,form in enumerate(forms):
            notes = " · ".join(f"{f} {form[n][f]}" for f in ("quality","contact","breaks","crossings","notes") if form[n].get(f))
            parts.append(f'<small>{NAMES[i]} {html.escape(notes)}</small><br>')
        parts.append('</article>')
    (out/"report.html").write_text("".join(parts)+'</section></html>',encoding="utf-8")


def run(alex, bttp, out):
    inputs = [(HERE/"points").read_bytes(), alex.read_bytes(), bttp.read_bytes()]
    forms = [original(inputs[0]), read_form(inputs[1]), read_form(inputs[2])]
    if any(all((a[n]["hand"],a[n]["lines"]) == (b[n]["hand"],b[n]["lines"]) for n in CARDS) for a,b in itertools.combinations(forms,2)):
        raise ValueError("identical inputs, check independent scores")
    groups = [(0,1,2),(0,1),(0,2),(1,2)]
    rows = [score(n,g,forms) for g in groups for n in CARDS]
    stats = list(summary(rows))
    out.mkdir(parents=True,exist_ok=False)
    write(out/"cards.csv", rows)
    write(out/"summary.csv", stats)
    report(out, forms, rows, stats)
    hashes = {key:hashlib.sha256(data).hexdigest() for key,data in
              zip((*NAMES,"script","kit"), inputs+[Path(__file__).read_bytes(),(HERE/"blind-kit.zip").read_bytes()])}
    (out/"hashes.json").write_text(json.dumps(hashes,indent=2))
    print(out/"report.html")


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("alex",type=Path)
    cli.add_argument("bttp",type=Path)
    cli.add_argument("--out",type=Path,default=Path("comparison"))
    args = cli.parse_args()
    try:
        run(args.alex,args.bttp,args.out)
    except (ValueError,OSError,csv.Error) as e:
        cli.error(str(e))
