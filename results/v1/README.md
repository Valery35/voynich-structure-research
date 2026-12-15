# ASTRA 1.0 · Selected tables / Избранные таблицы

- 132 · [Audit of saved predictions / Проверка сохранённых прогнозов](recheck.tsv)
- 262 · [Synthetic controls / Имитации](models.tsv) · [Mergers / Слияния](mergers.tsv) · [Direction and counts / Направление и частоты](direction.tsv)
- 263 · [Key candidates / Кандидаты](keys.tsv) · [Coverage / Охват](coverage.tsv)
- 264 · [Validation / Проверка](validation.tsv) · [Bifolios / Пергаменты](by_sheet.tsv) · [Repetition / Повторы](repeat_test.tsv) · [Distances / Расстояния](sensitivity.tsv) · [Labels / Подписи](label_test.tsv) · [Workshop / Мастерская](workshop.tsv)

[Rebuild stage 264 / Воспроизвести этап 264](../../experiments/264/README.md)

test=1 marks held-out bifolios. cross=1 excludes the target hand from training. Bits measure gain in validation.tsv and loss in workshop.tsv. Names of qualities in keys.tsv are hypothetical slots. The trial keys yielded no verified reading.

test=1 обозначает проверочные пергаменты. cross=1 исключает целевую руку из обучения. В validation.tsv биты измеряют выигрыш, в workshop.tsv — потери. Названия свойств в keys.tsv условны. Подтверждённого чтения нет.
