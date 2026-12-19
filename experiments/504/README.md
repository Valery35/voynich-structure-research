# ASTRA 504 · Language controls / Контроль на известных языках

[Логика рукописи](../../research/ru/logic.md#languages) · [Manuscript logic](../../research/en/logic.md#languages) · [CSV](summary.csv)

В разделе о языках приведена строка `transfer;0.850000;1`. При проверке сменили образцы рецептов, модель писца и таблицу записи. В модели V6 вероятность обращения к входному тексту на каждом шаге составляла 85%. Результаты усреднены по 24 таблицам и трем вариантам выбора проверочного писца. В столбце avg указана точность по сочетаниям знаков (32,18%), в shape_mean — по длине слов, повторам, частотам начальных и конечных знаков и другим признакам (70,58%). Это доли правильно классифицированных фрагментов в опыте, а не вероятности для рукописи.

The language section cites row `transfer;0.850000;1`. The source sample, simulated hand and writing table changed at test time. V6 drew on the input with probability 0.85 at each step. Means cover 24 tables and three held-out hand choices. The avg column reports accuracy for sign sequences (32.18%). The shape_mean column reports accuracy for word lengths, repetitions, initial and final sign frequencies and other features (70.58%). These are classification rates on known texts. They do not assign probabilities to the Voynich manuscript.

| Language / Язык | Training → test / Обучение → проверка |
|---|---|
| French / Французский | Le Viandier, Vatican → Sion |
| Middle Dutch / Средненидерландский | Ghent collection, chapter 1 → chapter 2 |
| Latin / Латынь | Liber de coquina → Tractatus |

Французские версии родственны. Нидерландские главы взяты из одной книги. Эти кулинарные сборники не позволяют судить обо всех медицинских текстах XV века.

The French witnesses are related. Both Dutch chapters come from the same collection. These culinary samples cannot represent all fifteenth-century medical writing.

The CSV uses semicolons and percentage points. Tests include seven languages (seven), three languages (triad), new samples (transfer), reversed samples (reverse) and an alternative later Dutch source (late). Power −1 denotes original text, 0 no input, 2 direct substitution. Intermediate values are input probabilities. Newkey 1 indicates a changed table. Minimum and maximum are observed extremes across runs.
