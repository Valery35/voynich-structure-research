set -eu
cd "$(dirname "$0")"
src=$PWD
out=$PWD/../../work/update
mkdir -p "$out/data"
cp *.py *.tsv "$out/"
cp -r scripts "$out/"
cd "$out"
export OPENBLAS_NUM_THREADS=1
python scripts/prepare.py
python normalize.py
sha256sum -c "$src/hashes.txt"
for k in "${@:-71 68 69 70}"; do
 for stage in $k; do
  case "$stage" in 68|69|70|71) ;; *) exit 2;; esac
  mkdir -p "$stage"
  cp ZL.txt IT.txt dante.txt rules.tsv "$src/hashes.txt" "$src/$stage/"* "$stage/"
  if [ "$stage" = 71 ]; then cp "$src/70/"{base,common}.py "$stage/"; fi
  (
    cd "$stage"
    case "$stage" in
      68) python experiment.py; python parity.py; python context.py > conflicts.txt;;
      69) python study.py; python extra.py > extra.txt;;
      70) python study.py; python follow.py; python frozen.py > controls.txt;;
      71) bash run.sh;;
    esac
  )
 done
done
