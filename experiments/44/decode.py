"""Decode the demonstration using only the shuffled columns and key."""

from generate import decode, Path, csv


def read(n):
    return list(csv.DictReader(open(n + ".tsv"), delimiter="\t"))


if __name__ == "__main__":
    d = [dict(page=t["page"], w=t["message"]) for t in read("generated")]
    b = decode(d, read("demo_key"))
    print(b.decode("ascii"))
    assert b == Path("decoded.txt").read_bytes() and Path(
        "caesar.txt"
    ).read_bytes().startswith(b + b" ")
