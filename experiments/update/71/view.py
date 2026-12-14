import pandas as pd

a = pd.read_table("means.tsv")
print(
    a.query('source in ["Dante","ZL"]')[
        [
            "source",
            "rule",
            "unit",
            "control",
            "precision",
            "rate",
            "recall",
            "words",
            "top",
            "gain",
        ]
    ]
    .round(4)
    .to_string(index=False)
)
