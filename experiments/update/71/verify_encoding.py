from experiment import *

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
    for rule in ["long", "odd", "mod3"]:
        enc = [
            "".join(
                (
                    "B"
                    if c in "ia"
                    else forms[category(len(v), rule)] if c == "e" else key[c]
                )
                for c in v
            )
            for v in w
        ]
        raw = re.findall("ey|edy|eody|.", "".join(enc))
        known = synth(s, w, rule, "raw")
        assert np.array_equal(
            np.concatenate([v for v, b, g in known]),
            [forms.index(v) if v in forms else -1 for v in raw],
        )
        assert np.array_equal(
            np.cumsum(list(map(len, enc))),
            np.cumsum(list(map(len, raw)))[np.concatenate([b for v, b, g in known])],
        )
    start = finish
print("18 encoded streams and hidden boundaries verified")
