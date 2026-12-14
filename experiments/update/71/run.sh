set -eu
sha256sum -c hashes.txt
g++ -O3 -shared -fPIC dp.cpp -o dp.so
python validate.py
python verify_encoding.py
python experiment.py
python adjacent.py
python positions.py
OPENBLAS_NUM_THREADS=1 python follow.py > compare.txt
sed -i "s/[[:space:]]*$//" compare.txt
python view.py
