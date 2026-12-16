# GeoCat — статус обновлений

Последняя успешная проверка: **16.12.2026 09:31:13 МСК**.

| Файл | Статус |
|---|---|
| geosite.dat | 🆕 Обновлён |
| geoip.dat | ✅ Проверен — изменений нет |

**Последнее изменение правил:** [16.12.2026 09:31:13 МСК · GeoSite +12](https://github.com/notb2-ai/geocat/actions/runs/49735517408)

## Оптимизация агрегатов GeoSite

| Категория | Вход | После | Записей с очищенными атрибутами | Атрибутов удалено | Дубликаты | Покрыты TLD | До семантической дедупликации | Удалено RootDomain | Удалено Full | Сохранены по метаданным или формату | Сокращение | Покрытие |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `geocat-ru` | 1937 | 1722 | 166 | 215 | 52 | 0 | 1885 | 46 | 117 | 0 | 11.10% | Эквивалентно |
| `geocat-tld` | 1948 | 594 | 166 | 215 | 52 | 1245 | 651 | 17 | 40 | 0 | 69.51% | Эквивалентно |

В исходный счётчик `geocat-tld` входят 11 фиксированных зон. Покрытие проверено относительно полного нефильтрованного входа каждой категории.

## 🔍 Что изменилось

**`geosite.dat`**: добавлено **12**, удалено **0**.

<details>
<summary><code>timeweb</code>: +5 / −0 (было 5, стало 10)</summary>

- ➕ <code>domain:timeweb.org</code>
- ➕ <code>domain:tw1.ru</code>
- ➕ <code>domain:tw1.su</code>
- ➕ <code>domain:twc1.net</code>
- ➕ <code>domain:webtm.ru</code>

</details>

<details>
<summary><code>geocat-ru</code>: +5 / −0 (было 1717, стало 1722)</summary>

- ➕ <code>domain:timeweb.org</code>
- ➕ <code>domain:tw1.ru</code>
- ➕ <code>domain:tw1.su</code>
- ➕ <code>domain:twc1.net</code>
- ➕ <code>domain:webtm.ru</code>

</details>

<details>
<summary><code>geocat-tld</code>: +2 / −0 (было 592, стало 594)</summary>

- ➕ <code>domain:timeweb.org</code>
- ➕ <code>domain:twc1.net</code>

</details>

Изменения типа и изменения атрибутов исходных категорий отображаются как удаление старой записи и добавление новой.

<!-- sing-box-report -->

## Проверенные DAT и SRS

| Категория | Записей DAT | Записей SRS v2 | SRS, байт | Покрытие |
|---|---:|---:|---:|---|
| `geocat-ru` | 1722 | 1722 | 11220 | Эквивалентно |
| `geocat-tld` | 594 | 594 | 4593 | Эквивалентно |

Общий `geosite.dat` — 77,472 байт. SHA-256 DAT и SRS указаны в [метаданных](metadata/geosite.dat.json).
