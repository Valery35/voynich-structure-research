from check import *


def dataset(data):
    for i, t in enumerate(data):
        s = t["word"]
        for j, x in enumerate(s):
            if j == 0 and (not i or not linked(data[i - 1], t)):
                continue
            prev = s[j - 1] if j else data[i - 1]["word"][-1]
            yield (i, j, t, prev, x)


pred = []
rates = []
forms = []
for tag in ["ZL", "IT", "join"]:
    data = read(tag)
    tr = [z for z in dataset(data) if z[2]["hand"] in "12" and z[2]["Q"] != "20"]
    te = [z for z in dataset(data) if z[2]["hand"] in "35" and z[4] == "d"]
    assert not {z[2]["sheet"] for z in tr} & {z[2]["sheet"] for z in te}
    for group in ["any", "non-d", "only-d", "blank", "cut"]:
        counts = defaultdict(Counter)
        for i, j, t, p, x in tr:
            if group == "non-d" and x == "d" or group == "only-d" and x != "d":
                continue
            counts[p][int(j == 0)] += 1
        for p, c in counts.items():
            if group not in ("blank", "cut"):
                rates.append(
                    dict(
                        tag=tag,
                        training=group,
                        previous=p,
                        space=c[1],
                        inside=c[0],
                        proportion=c[1] / sum(c.values()),
                    )
                )
        for subset in ["all", "3", "5", "daiin", "dy", "da*"]:
            perf = Counter()
            for i, j, t, p, x in te:
                if subset not in ("all", t["hand"], t["word"][j:]) and not (
                    subset == "da*" and t["word"][j:].startswith("da")
                ):
                    continue
                c = counts[p]
                guess = (
                    1 if group == "cut" else 0 if group == "blank" else int(c[1] > c[0])
                )
                perf[int(j == 0), guess] += 1
            tp, fp, fn, tn = [perf[k] for k in [(1, 1), (0, 1), (1, 0), (0, 0)]]
            if tp + fn == 0 or tn + fp == 0:
                continue
            pred.append(
                dict(
                    tag=tag,
                    training=group,
                    test=subset,
                    n=sum(perf.values()),
                    tp=tp,
                    fp=fp,
                    fn=fn,
                    tn=tn,
                    accuracy=(tp + tn) / sum(perf.values()),
                    recall=tp / (tp + fn),
                    specificity=tn / (tn + fp),
                    balanced=0.5 * (tp / (tp + fn) + tn / (tn + fp)),
                )
            )
    for key in ("daiin", "dy", "dar", "dal", "dain"):
        for dir in ["before", "after"]:
            for a in ("all", "firm"):
                evidence = Counter()
                for r in cases:
                    if r["tag"] != tag or r["right"] != key:
                        continue
                    evidence[r["word"]] += r[dir + ("_pair" if a == "all" else "_firm")]
                forms.append(
                    dict(
                        tag=tag,
                        tail=key,
                        position=dir,
                        gaps=a,
                        total_types=len(evidence),
                        types_with_evidence=sum(v > 0 for v in evidence.values()),
                        occurrences=sum(evidence.values()),
                        leaders=str(evidence.most_common(5)),
                    )
                )
save("predictions", pred)
save("training", rates)
save("forms", forms)
