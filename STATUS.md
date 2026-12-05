# GeoCat — статус обновлений

Последняя успешная проверка: **05.12.2026 21:20:04 МСК**.

| Файл | Статус |
|---|---|
| geosite.dat | 🆕 Обновлён |
| geoip.dat | ✅ Проверен — изменений нет |

**Последнее изменение правил:** [05.12.2026 21:20:04 МСК · GeoSite −24](https://github.com/notb2-ai/geocat/actions/runs/47553049959)

## Оптимизация агрегатов GeoSite

| Категория | Вход | После | Дубликаты | Покрыты TLD | До семантической дедупликации | Удалено RootDomain | Удалено Full | Сохранены по метаданным или формату | Сокращение | Покрытие |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `geocat-ru` | 2181 | 2093 | 67 | 0 | 2114 | 10 | 11 | 145 | 4.03% | Эквивалентно |
| `geocat-tld` | 2192 | 766 | 67 | 1356 | 769 | 3 | 0 | 55 | 65.05% | Эквивалентно |

В исходный счётчик `geocat-tld` входят 11 фиксированных зон. Покрытие проверено относительно входных правил каждой категории, после штатного отбора зон.

## 🔍 Что изменилось

**`geosite.dat`**: добавлено **0**, удалено **24**.

<details>
<summary><code>geocat-ru</code>: +0 / −21 (было 2114, стало 2093)</summary>

- ➖ <code>domain:alice.yandex.net</code> · семантическая оптимизация, покрыто <code>domain:yandex.net</code>
- ➖ <code>domain:alice.yandex.ru</code> · семантическая оптимизация, покрыто <code>domain:yandex.ru</code>
- ➖ <code>domain:alicepro.yandex.ru</code> · семантическая оптимизация, покрыто <code>domain:yandex.ru</code>
- ➖ <code>domain:bank.yandex.ru</code> · семантическая оптимизация, покрыто <code>domain:yandex.ru</code>
- ➖ <code>domain:emias.mos.ru</code> · семантическая оптимизация, покрыто <code>domain:mos.ru</code>
- ➖ <code>domain:finance.ozon.ru</code> · семантическая оптимизация, покрыто <code>domain:ozon.ru</code>
- ➖ <code>domain:gorzdrav.spb.ru</code> · семантическая оптимизация, покрыто <code>domain:spb.ru</code>
- ➖ <code>domain:kinopoisk-ru.clstorage.net</code> · семантическая оптимизация, покрыто <code>domain:clstorage.net</code>
- ➖ <code>domain:kp.yandex.net</code> · семантическая оптимизация, покрыто <code>domain:yandex.net</code>
- ➖ <code>domain:oms.karelia.ru</code> · семантическая оптимизация, покрыто <code>domain:karelia.ru</code>
- ➖ <code>full:arenda.yandex.ru</code> · семантическая оптимизация, покрыто <code>domain:yandex.ru</code>
- ➖ <code>full:bilet.nspk.ru</code> · семантическая оптимизация, покрыто <code>domain:nspk.ru</code>
- ➖ <code>full:edu.tinkoff.ru</code> · семантическая оптимизация, покрыто <code>domain:tinkoff.ru</code>
- ➖ <code>full:education.tbank.ru</code> · семантическая оптимизация, покрыто <code>domain:tbank.ru</code>
- ➖ <code>full:metro.spb.ru</code> · семантическая оптимизация, покрыто <code>domain:spb.ru</code>
- ➖ <code>full:mos.transport.vtb.ru</code> · семантическая оптимизация, покрыто <code>domain:vtb.ru</code>
- ➖ <code>full:podorozhnik.spb.ru</code> · семантическая оптимизация, покрыто <code>domain:spb.ru</code>
- ➖ <code>full:st-ok-pts.cdn-vk.ru</code> · семантическая оптимизация, покрыто <code>domain:cdn-vk.ru</code>
- ➖ <code>full:st-ok.cdn-vk.ru</code> · семантическая оптимизация, покрыто <code>domain:cdn-vk.ru</code>
- ➖ <code>full:taxi.yandex.ru</code> · семантическая оптимизация, покрыто <code>domain:yandex.ru</code>
- ➖ <code>full:transport.mos.ru</code> · семантическая оптимизация, покрыто <code>domain:mos.ru</code>

</details>

<details>
<summary><code>geocat-tld</code>: +0 / −3 (было 769, стало 766)</summary>

- ➖ <code>domain:alice.yandex.net</code> · семантическая оптимизация, покрыто <code>domain:yandex.net</code>
- ➖ <code>domain:kinopoisk-ru.clstorage.net</code> · семантическая оптимизация, покрыто <code>domain:clstorage.net</code>
- ➖ <code>domain:kp.yandex.net</code> · семантическая оптимизация, покрыто <code>domain:yandex.net</code>

</details>

Изменение типа или атрибутов правила отображается как удаление старой записи и добавление новой.

