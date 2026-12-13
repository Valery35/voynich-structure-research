"""Reconstruct the original paragraph tables from pinned IVTFF transcriptions."""

import re, csv, hashlib, sys, json, subprocess, collections
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
source = ROOT / "data"
work = ROOT / "work"


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def get(name, url, expected=None):
    p = source / name
    if not p.exists():
        print("Fetching", url, flush=True)
        raw = subprocess.check_output(
            [
                "curl",
                "-q",
                "--fail",
                "--silent",
                "--show-error",
                "--location",
                "--proto",
                "=https",
                "--max-time",
                "60",
                "--retry",
                "2",
                url,
            ]
        )
        if expected and hashlib.sha256(raw).hexdigest() != expected:
            raise ValueError(f"Unexpected SHA-256 for {url}. See data/README.md")
        p.write_bytes(raw)
    if expected and digest(p) != expected:
        raise ValueError(f"Wrong version: {name}")
    return p.read_text(errors="replace")


def corpus(raw, sep):
    rows = []
    active = None
    units = []
    counts = collections.Counter()
    for line in raw.splitlines():
        if line.startswith("<f") and " <! $" in line:
            m = dict(re.findall(r"\$(\w)=(\w)", line))
            meta = "".join(m.get(x, "?") for x in "ILH")
            active = None
        hit = re.match(r"<(f[^.]+)\.(\d+),(.)(P.)>\s+(.+)", line)
        if not hit:
            continue
        page, i, _, _, body = hit.groups()
        i = int(i)
        text = re.sub(
            "<[^>]*>", "", body.replace("<->", "|").replace("<~>", "|")
        ).replace(",", "," if sep else "")
        text = (
            re.sub(r"\[([^:\]]+):[^\]]*\]", r"\1", text)
            .replace("{", "")
            .replace("}", "")
        )
        pairs = re.findall(r"([.,|]*)([^.,|]+)", text)
        if not pairs:
            active = None
            continue
        if "<%>" in body:
            active = []
        if active is None:
            continue
        if active and active[-1][0] + 1 != i:
            active = None
            continue
        active.append((i, pairs))
        if "<$>" in body:
            hand = (
                meta
                if page != "f115r"
                else meta[:2] + ("3" if active[0][0] > 12 else "2")
            )
            units.append((page, hand, ord(m["Q"]) - 64, int(m["B"]), active))
            active = None
    seg = 0
    for unit, (page, hand, q, b, lines) in enumerate(units):
        counts[page] += 1
        for line, pairs in lines:
            for j, (before, w) in enumerate(pairs):
                word = w if re.fullmatch("[a-z]+", w) else ""
                mark = (
                    "^"
                    if j == 0
                    else "|" if "|" in before else "," if "," in before else "."
                )
                if (line == lines[0][0] and j == 0) or mark == "|" or not word:
                    seg += 1
                rows.append(
                    [
                        len(rows),
                        page,
                        line,
                        j + 1,
                        unit,
                        counts[page],
                        re.match("f[0-9]+|fRos", page)[0],
                        q,
                        b,
                        hand,
                        seg,
                        mark,
                        word,
                    ]
                )
    return rows


def prepare(controls=False):
    source.mkdir(exist_ok=True)
    work.mkdir(exist_ok=True)
    hashes = json.loads((ROOT / "scripts/hashes.json").read_text())
    for tag, name in [
        ("ZL", "ZL3b-n.txt"),
        ("IT", "IT2a-n.txt"),
        ("join", "ZL3b-n.txt"),
    ]:
        txt = get(name, "https://www.voynich.nu/data/" + name, hashes[name])
        path = work / f"tokens_{tag}.tsv"
        rows = corpus(txt, tag != "join")
        with path.open("w", newline="") as f:
            writer = csv.writer(f, delimiter="\t", lineterminator="\n")
            writer.writerow(
                "index page line pos unit para leaf Q B group seg bound word".split()
            )
            writer.writerows(rows)
        print(tag, len(rows), digest(path))
        if path.name in hashes and digest(path) != hashes[path.name]:
            raise ValueError("Corpus mismatch")
    if controls:
        latin = []
        for i in range(1, 8):
            t = get(
                f"g{i}.html", f"https://www.thelatinlibrary.com/caesar/gall{i}.shtml"
            )
            t = t.split('[<a name="1">')[1].split('<div class="footer">')[0]
            latin += re.findall("[a-z]+", re.sub("<[^>]*>", "", t).lower())
        t = get(
            "herbal-source.txt",
            "https://www.gutenberg.org/cache/epub/49513/pg49513.txt",
        ).split("ADDER’S TONGUE OR SERPENT’S TONGUE.", 1)[1]
        for n, a in [
            ("caesar.txt", latin),
            ("herbal.txt", re.findall("[a-z]+", t.lower())),
        ]:
            path = work / n
            path.write_text(" ".join(a[:34090]) + "\n")
            if digest(path) != hashes[n]:
                raise ValueError("Control text mismatch: " + n)
            print(n, "checked")


if __name__ == "__main__":
    prepare("--controls" in sys.argv)
