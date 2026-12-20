"""Build the bilingual bifolium comparison from the published tables and protocol."""

import csv, math, re, subprocess
from pathlib import Path
from bs4 import BeautifulSoup

root = Path("collaboration/bttp")
git = "https://github.com/Valery35/voynich-structure-research"
data = git + "/blob/main/collaboration/bttp/"


def graph(t):
    x = lambda i: 60 + math.log(i) * 585 / math.log(200)
    y = lambda v: 260 - 233 * math.log(v / 3) / math.log(1000 / 3)
    lines = [
        f'<svg viewBox="0 0 680 300" role="img" aria-label="{t("Частота слова по рангу", "Word frequency by rank")}">'
    ]
    for i in [1, 2, 5, 10, 20, 50, 100, 200]:
        lines.append(
            f'<path d="M{x(i)} 22V260" stroke="#dcd9ce"/><text x="{x(i)}" y="286" text-anchor="middle">{i}</text>'
        )
    for i in (5, 10, 20, 50, 100, 200, 500, 1000):
        lines.append(
            f'<path d="M60 {y(i)}H645" stroke="#dcd9ce"/><text x="50" y="{y(i) + 5}" text-anchor="end">{i}</text>'
        )
    with (root / "zipf.tsv").open() as fp:
        rows = list(csv.DictReader(fp, delimiter="\t"))
    for file, k, color in [
        ("ZL", "first_over_rank", "#af5925"),
        ("ZL", "count", "#006754"),
        ("IT", "count", "#644e9a"),
    ]:
        pts = " ".join(
            f"{x(int(r['rank'])):.1f},{y(float(r[k])):.1f}"
            for r in rows
            if r["version"].startswith(file)
        )
        lines.append(
            f'<polyline points="{pts}" stroke="{color}" stroke-width="2.6" fill="none"/>'
        )
    return "".join(lines) + "</svg>"


def build(t, s):
    title = t("Две строки на листе 56v", "Two lines on folio 56v")
    desc = t(
        "Из 110 страниц с растениями только на этой одна тройка слов повторяется дважды. Мы проверили наблюдение BTTP и сравнили рукопись с двумя моделями.",
        "Of 110 herbal pages, only this one repeats a three-word sequence on the same page. We checked BTTP’s observation and compared the manuscript with two models.",
    )
    md = (root / ("README" + s + ".md")).read_text().split("\n## ")[1:-1]
    chunks = ["## " + m for m in md]
    body = BeautifulSoup(
        subprocess.check_output(
            ["pandoc", "-f", "gfm", "-t", "html5", "--wrap=none"],
            input="\n".join(chunks),
            text=True,
        ),
        "html.parser",
    )
    for a in body.select("a[href]"):
        href = a["href"]
        if href.startswith("../../"):
            a["href"] = git + "/blob/main/" + href[6:]
        elif not href.startswith("https:"):
            a["href"] = data + href
    for table in body.select("table"):
        table.wrap(body.new_tag("div", attrs={"class": "wide"}))
    for h in body.select("h2"):
        h.attrs.pop("id", None)

    def add(where, frag):
        where.insert_before(BeautifulSoup(frag, "html.parser"))

    sections = body.select("h2")
    add(
        sections[-3],
        f'''<figure><a href="https://collections.library.yale.edu/catalog/2002046?child_oid=1006167"><img loading="lazy" src="f47v-lines.jpg" alt="{t("Строка 9 на f47v", "Line 9 of f47v")}"></a><figcaption>P92 · f47v.9　{t("Сравните последнюю группу знаков перед зелёным краем листа с концом строки 16 на P110.", "Compare the last group before the green leaf with the end of line 16 on P110.")}</figcaption></figure>''',
    )
    sections[-2]["id"] = "models"
    sections[-1]["id"] = "zipf"
    sections[-1].insert_after(
        BeautifulSoup(
            f"""<figure>{graph(t)}<figcaption>{t("Ранг по горизонтали, число вхождений по вертикали. Обе шкалы логарифмические.", "Rank on the horizontal axis and occurrences on the vertical axis. Both scales are logarithmic.")} <b style="color:#006754">ZL</b> · <b style="color:#644e9a">IT</b> · <b style="color:#af5925">790 / {t("ранг", "rank")}</b></figcaption></figure>""",
            "html.parser",
        )
    )
    works = t(
        [
            "Сравнили порядок слов в рукописи и генераторах Алекса Бушара V1 и V6.",
            "Проверили, как окончание предыдущего слова связано с началом следующего.",
            "Смоделировали копирование четырёх слов с изменением первого. В группе B получилось в среднем 239,42 вхождения повторяющихся троек при 230 в рукописи.",
            "Проверили, сколько разных слов встречается между shey и chedy. Сравнение с перестановками показало, что одного числа повторов недостаточно.",
        ],
        [
            "Compared word order in the manuscript with Alex Bouchard’s V1 and V6 generators.",
            "Tested how a word ending relates to the opening of the next word.",
            "Simulated copying four words and changing the first. Currier B averaged 239.42 occurrences of repeated triples against 230 in the manuscript.",
            "Examined words between shey and chedy. A shuffle control showed why the repeat count alone cannot identify a shared instruction.",
        ],
    )
    links = [
        "500" + s + ".html",
        git + "/tree/main/experiments/501-503/phase501",
        data + "split502.tsv",
        "503" + s + ".html",
    ]
    work = "".join(
        f'<li><a href="{u}">ASTRA {i}</a><span>{z}</span></li>'
        for i, (u, z) in enumerate(zip(links, works), 500)
    )
    page = f'''<div class="bif"><div class="tag">ASTRA　 /　 BEINECKE MS 408　 /　 P110</div><h1>{title}</h1><p class="intro">{desc}</p>
    <figure><a href="https://collections.library.yale.edu/catalog/2002046?child_oid=1006185"><img src="f56v-lines.jpg" width="1280" height="310" alt="{t("Последние две строки f56v", "Final two lines of f56v")}"></a>
    <figcaption>{t("Справа от красной отметки в обеих строках повторяется", "Two lines beside the red mark share the sequence")} <b>chol chol daiin</b>. Beinecke Library, Yale University.</figcaption></figure>
    <p class="refs"><a href="https://x.com/BTTP1605/status/2134585783352795342">BTTP</a><a href="#work">ASTRA 500–503</a><a href="#models">{t("Модели", "Models")}</a><a href="#zipf">{t("Закон Ципфа", "Zipf’s law")}</a><a href="{data}README{s}.md">GitHub</a></p>
    <h2 id="work">{t("Что проверяла ASTRA", "What ASTRA tested")}</h2><ul>{work}</ul>
    <p>{t("Сам лист f56v относится к группе A. На 26 бифолиях мы искали любую пару, общую для всех четырёх страниц.", "Folio 56v belongs to Currier A. On 26 bifolia we looked for any pair shared by all four pages.")}</p>
    <div class="compare"><b>2<small>{t("в рукописи", "in the manuscript")}</small></b><b>0 / 30<small>{t("запусков V6 с таким листом", "V6 runs with such a sheet")}</small></b><b>0 / 12<small>{t("запусков ASTRA-502 с таким листом", "ASTRA-502 runs with such a sheet")}</small></b></div>
    {body}<p class="refs"><a href="report{s}.html#bttp">{t("Научный отчёт", "Research report")}</a><a href="{data}README{s}.md">{t("Данные и воспроизведение", "Data and reproduction")}</a></p></div>'''
    return title, page, desc
