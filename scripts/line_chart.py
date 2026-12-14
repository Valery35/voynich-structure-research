"""Generate bilingual figures from the held-out prediction table."""

from pathlib import Path
import csv

root = Path(__file__).resolve().parents[1]
with (root / "results/lines/forecast.tsv").open() as f:
    scores = {
        (r["tag"], r["test"]): float(r["gain_percent"])
        for r in csv.DictReader(f, delimiter="\t")
        if r["group"] == "all" and r["metric"] == "mean"
    }
for lang in ["en", "ru"]:
    ru = lang == "ru"
    title = "Снижение ошибки прогноза, %" if ru else "Reduction in prediction error, %"
    labels = (
        [
            "Начало строки → конец",
            "Без двух центральных записей",
            "Строка → следующая строка",
            "С учётом остальных строк страницы",
        ]
        if ru
        else [
            "First half → second half",
            "Omit the two central tokens",
            "Current line → next line",
            "Also use other lines on the page",
        ]
    )
    s = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="920" height="370" viewBox="0 0 920 370" role="img"><title>{title}</title><rect width="920" height="370" rx="14" fill="#faf8ef"/><g font-family="DejaVu Sans, sans-serif" fill="#18384a"><text x="25" y="39" font-size="24" font-weight="bold">{title}</text>'
    ]
    for i, (tag, color) in enumerate([("ZL", "#006a68"), ("IT", "#ad4a20")]):
        s.append(
            f'<text x="{735+80*i}" y="38" font-size="21" font-weight="bold" fill="{color}">■ {tag}</text>'
        )
        for j, key in enumerate(["half", "gap", "next", "nextExcludePair"]):
            a = scores[tag, key]
            y = 68 + j * 76 + i * 24
            if i == 0:
                s.append(f'<text x="25" y="{y+25}" font-size="18">{labels[j]}</text>')
            txt = f"{a:.2f}".replace(".", "," if ru else ".")
            s.append(
                f'<rect x="402" y="{y}" width="{a*83:.2f}" height="16" rx="3" fill="{color}"/><text x="{410+83*a:.2f}" y="{y+15}" font-size="17">{txt}</text>'
            )
    (root / "assets" / f"lines-{lang}.svg").write_text("\n".join(s + ["</g></svg>\n"]))
