# ASTRA · 600 years of debugging

![ASTRA](docs/cover.png)

[Symbol / Знак](docs/mark.svg) · [Emblem / Эмблема](docs/herb.svg) · [Social preview / Обложка 1280 × 640](docs/cover.png)

The eight-point star serves as the mark. The plant and dial are original illustrations for ASTRA. The botanical plate is fictional. It does not identify a plant in MS 408.

Восьмиконечная звезда служит знаком проекта. Растение и круг созданы для ASTRA. На иллюстрации вымышленное растение. Она не устанавливает вид растения из MS 408.

| Color · Цвет | Hex |
|---|---|
| Ink · Чернила | `#1A322B` |
| Vermilion · Киноварь | `#A63822` |
| Paper · Бумага | `#F9F5E9` |
| Leaf · Лист | `#78865B` |

[Cormorant Garamond](docs/fonts/Cormorant-LICENSE.txt) · [IBM Plex Sans](docs/fonts/Plex-LICENSE.txt) · SIL Open Font License

## Website / Сайт

With Python 3 and Pandoc installed, run `python3 scripts/site.py` from the repository root to rebuild both languages. Publish main → /docs. The pages work offline. To set the GitHub social preview, upload cover.png under Settings → General → Social preview.

Для сборки обеих версий из корня репозитория запустите `python3 scripts/site.py` с установленными Python 3 и Pandoc. Источник GitHub Pages — main → /docs. Сайт работает и локально. Для карточки самого репозитория загрузите cover.png через Settings → General → Social preview.

### Owner setup / Настройка владельцем

Run `bash scripts/publish-pages.sh` from the checkout using GitHub CLI with repository administration and Pages write access. This selects main → /docs, sets the description and website, and adds topics. It stops if an existing site uses a different source.

В локальной копии репозитория запустите `bash scripts/publish-pages.sh` с GitHub CLI от имени администратора с правом записи Pages. Скрипт выбирает main → /docs, задаёт описание и адрес сайта и добавляет темы. При наличии сайта с другим источником скрипт остановится.
