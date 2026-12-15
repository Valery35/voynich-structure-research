#!/bin/bash
set -eu
cd "$(dirname "$0")"
mkdir -p ../../work/264
cp *.py *.tsv inputs.sha256 ../../work/264/
cd ../../work/264
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 MPLBACKEND=Agg
for f in ZL3b-n.txt IT2a-n.txt;do
 if [ ! -f "../$f" ];then curl -fsSL "https://www.voynich.nu/data/$f" -o "../$f";fi
done
sha256sum -c inputs.sha256
python3 model.py
python3 links.py
python3 check.py
python3 atlas.py
python3 workshop.py
