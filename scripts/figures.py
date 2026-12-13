"""Draw the stage 44 comparison from the published table, in percentage points."""

from pathlib import Path
import csv

root = Path(__file__).resolve().parents[1]
with (root / "results/44/scores.tsv").open() as f:
    rows = {
        (r["name"], r["mode"]): 100 * (float(r["obs"]) - float(r["null"]))
        for r in csv.DictReader(f, delimiter="\t")
        if r["lag"] == "1" and r["metric"] == "order"
    }
for lang in ["ru", "en"]:
    ru = lang == "ru"
    title = (
        "Что остаётся от порядка соседей?" if ru else "How much adjacent order remains?"
    )
    fmt = lambda a: f"{a:.2f}".replace(".", "," if ru else ".")
    text = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="960" height="375" viewBox="0 0 960 375" role="img"><title>{title}</title><rect width="960" height="375" rx="12" fill="#F5F2E9"/><g font-family="DejaVu Sans, sans-serif" fill="#133F3D">'
    ]

    def label(x, y, t, size=17, anchor="start", w=400):
        text.append(
            f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-weight="{w}" font-size="{size}">{t}</text>'
        )

    label(30, 45, title, 28, w=700)
    label(
        30,
        77,
        (
            "Превышение над средним по 999 перестановкам, п. п."
            if ru
            else "Excess over the mean of 999 shuffles, percentage points"
        ),
        18,
    )
    colors = ["#A24F30", "#09685E"]
    for j, c in enumerate(colors):
        x = 30 + j * 338
        text.append(f'<rect x="{x}" y="98" width="18" height="14" rx="2" fill="{c}"/>')
        label(
            x + 26,
            111,
            (
                ["Простые края", "Расширенные края и длина"]
                if ru
                else ["Simple edges", "Extended edges and length"]
            )[j],
        )
    for j, (n, name) in enumerate(
        zip(
            ["caesar", "herbal", "ZL", "IT"],
            (
                ["Цезарь", "Калпепер", "Войнич · ZL", "Войнич · IT"]
                if ru
                else ["Caesar", "Culpeper", "Voynich · ZL", "Voynich · IT"]
            ),
        )
    ):
        y = 135 + j * 57
        label(30, y + 22, name, 18, w=600)
        for k, key in enumerate(["edge", "strict"]):
            v = rows[n, key]
            width = 19.5 * v
            text.append(
                f'<rect x="194" y="{y+19*k}" width="{width:.3f}" height="15" rx="1" fill="{colors[k]}"/>'
            )
            label(round(202 + width), y + 13 + 19 * k, fmt(v), 16)
    text.append("</g></svg>")
    (root / "assets" / f"order-{lang}.svg").write_text("\n".join(text) + "\n")
