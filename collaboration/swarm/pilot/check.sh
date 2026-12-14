#!/bin/sh
set -eu
src=$(cd "$1" && pwd)
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
python3 -m unittest -v
dst=$(mktemp -d)
python3 pilot.py "$src" "$dst"
python3 verify.py "$src" "$dst"
for name in pages summary sensitivity;do cmp "results/$name.tsv" "$dst/$name.tsv";done
echo "All three result tables match. Fresh run in $dst"
