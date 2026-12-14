from base import *
import subprocess, unicodedata

sha = "568035b4af7bda4f69f8ed5dea160f59bcf5b9371c7f2a62a97f94b826c0c1c6"


def cantos():
    p = Path("data/pg1012.txt")
    if not p.exists():
        p.parent.mkdir(exist_ok=True)
        raw = subprocess.check_output(
            [
                "curl",
                "-fsSL",
                "--retry",
                "2",
                "https://www.gutenberg.org/cache/epub/1012/pg1012.txt",
            ]
        )
        import hashlib

        if hashlib.sha256(raw).hexdigest() != sha:
            raise ValueError("edition mismatch")
        p.write_bytes(raw)
    assert digest(p) == sha
    text = p.read_text().split("TAVOLA DEI CARATTERI SPECIALI")[0]
    text = re.sub(r"(?m)^  (PURGATORIO|PARADISO) *$", "", text)
    parts = re.split(
        r"(?m)^  (?:Inferno|Purgatorio|Paradiso) • Canto [IVXLCD]+ *$", text
    )[1:]
    assert len(parts) == 100

    def tokens(s):
        u = "".join(
            c
            for c in unicodedata.normalize("NFD", s.lower())
            if not unicodedata.combining(c)
        )
        return re.findall("[a-z]+", u)

    return [tokens(s) for s in parts]
