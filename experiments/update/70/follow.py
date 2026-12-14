from study import *
from pathlib import Path

out = []
shifts = []
start = 0
for i in range(6):
    finish = start
    total = 0
    while total < n:
        total += len(words[finish])
        finish += 1
    if total > n:
        words[finish - 1] = words[finish - 1][: n - total]
    w = words[start:finish]
    s = "".join(w)
    ln = np.array(list(map(len, w)))
    odds = np.repeat(ln % 2, ln)
    e = np.frombuffer(s.encode(), np.uint8) == 101
    # exact distribution for every cyclic boundary offset
    rates = np.fft.irfft(np.fft.rfft(e) * np.fft.rfft(odds).conj(), n=n) / e.sum()
    assert abs(rates[0] - odds[e].mean()) < 1e-10
    out.append(
        [
            i,
            int(e.sum()),
            int(odds[e].sum()),
            rates[0],
            odds.mean(),
            *np.quantile(rates[1:], [0.025, 0.975]),
            rates[1:].max(),
            (rates >= rates[0] - 1e-9).sum(),
        ]
    )
    pos = 0
    for a in range(1, len(w)):
        pos += len(w[a - 1])
        if pos >= ends[0]:
            break
    cuts = np.cumsum(ln)
    for distance in [1, 2, 3, 7, 31, 101]:
        bit = np.roll(odds, distance)
        z = bit[e]
        valid = np.diff(seg[e]) == 0
        shifts.append([i, distance, z.mean(), np.mean(np.diff(z)[valid] != 0)])
    if i == 0:
        seq, orig, g = encode(s, w, "merge")
        k = next(k for k in range(len(seq)) if lengths[k] >= 40 and lengths[k] < 60)
        with open("example.txt", "w") as f:
            print("input", s[starts[k] : ends[k]], file=f)
            print("span", k, file=f)
            for method, ww in split(seq, orig, g, i):
                print(method, " ".join(ww[k]), file=f)
    start = finish
pd.DataFrame(
    out,
    columns="block total_e odd_e share slot_rate low high max_shift at_least".split(),
).to_csv("offsets.tsv", sep="\t", index=False)
pd.DataFrame(shifts, columns="block shift share switch".split()).to_csv(
    "shifts.tsv", sep="\t", index=False
)
