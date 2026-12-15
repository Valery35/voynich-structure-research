"""Re-extract the f17v observations from the two original IVTFF files."""
import hashlib
import re
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
if len(sys.argv) != 2:
    raise SystemExit("Usage: python3 experiments/261/verify.py DIRECTORY_WITH_TRANSCRIPTIONS")
checks = (here.parent / "264/inputs.sha256").read_text().splitlines()
hashes = {Path(name).name: digest for digest, name in map(str.split, checks)}
output = ["reading\tline\tleft_id\tk"]
for tag, name in (("ZL", "ZL3b-n.txt"), ("IT", "IT2a-n.txt")):
    data = (Path(sys.argv[1]) / name).read_bytes()
    if hashlib.sha256(data).hexdigest() != hashes[name]:
        raise SystemExit(f"Unexpected checksum for {name}")
    ids = {}
    for line in data.decode(errors="replace").splitlines():
        match = re.match(r"<f17v\.(\d+),.P.>\s+(.+)", line)
        if not match or not 1 <= int(match[1]) <= 23:
            continue
        for segment in match[2].split("<->"):
            previous = ""
            for word in filter(None, re.sub("<[^>]*>", "", segment).split(".")):
                token = re.fullmatch(r"[a-z]*a(i*)n", word)
                if token and (not previous or (previous.isalpha() and previous.isascii()
                                               and previous.islower() and not re.search("ai*n$", previous))):
                    idx = ids.setdefault(previous, len(ids) + 1) if previous else 0
                    output.append(f"{tag}\t{match[1]}\t{idx}\t{len(token[1])}")
                previous = word
if output != (here / "f17v.tsv").read_text().splitlines():
    raise SystemExit("Mismatch in f17v.tsv")
print("OK: f17v.tsv matches both source files")
