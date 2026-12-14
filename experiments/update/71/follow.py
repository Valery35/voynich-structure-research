from experiment import *
from sklearn.linear_model import LogisticRegression
from sklearn.feature_extraction import DictVectorizer

r = []
for t in ["ZL", "IT"]:
    meta = [l.split()[:3] for l in open(t + ".txt")]
    rows = []
    features = []
    for (x, b, page), (_, g, sh) in zip(manuscript_data(t, "odd"), meta):
        if len(x) < 25:
            continue
        q, pr = infer(x, "odd", "raw")
        for i, j in enumerate(np.flatnonzero(x >= 0)):
            if j < 12 or j >= len(x) - 12:
                continue
            f = {"hand": g[-1], "group": g}
            for lab, arr in [("l", x[:j][::-1]), ("r", x[j + 1 :])]:
                hit = np.flatnonzero(arr >= 0)
                if len(hit):
                    d = hit[0]
                    f[lab] = str(arr[d])
                    f[lab + "gap"] = (
                        str(arr[d]) + "_" + str(np.searchsorted([2, 7, 15, 31], d))
                    )
            features.append(f)
            rows.append([t, page, g[-1], int(sh), x[j], pr[i, 1]])
    a = pd.DataFrame(rows, columns="tag page hand sheet y raw".split())
    for h in [0, 1]:
        train = (a.sheet % 2 == h).values
        test = ~train
        a.loc[test, "constant"] = a.y[train].mean()
        for model in ["mode", "local", "both"]:
            D = [({} if model == "mode" else f.copy()) for f in features]
            if model != "local":
                for f, p in zip(D, a.raw):
                    f["odds"] = np.log(p / (1 - p))
            X = DictVectorizer().fit_transform(D)
            m = LogisticRegression(C=1, max_iter=500, tol=1e-8).fit(
                X[train], a.y[train]
            )
            a.loc[test, model] = m.predict_proba(X[test])[:, 1]
    for k in ["constant", "raw", "mode", "local", "both"]:
        a[k] = -np.log2(np.where(a.y, a[k], 1 - a[k]))
    r.append(a)
a = pd.concat(r)
a.to_csv("predict.tsv", sep="\t", index=False)
print(a.groupby("tag").mean(numeric_only=True).round(5).to_string())
print(a.groupby(["tag", "hand"]).mean(numeric_only=True).round(5).to_string())
