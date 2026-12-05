# GeoCat — статус обновлений

Последняя успешная проверка: **05.12.2026 22:33:10 МСК**.

| Файл | Статус |
|---|---|
| geosite.dat | 🆕 Обновлён |
| geoip.dat | ✅ Проверен — изменений нет |

**Последнее изменение правил:** [05.12.2026 22:33:10 МСК · GeoSite −200](https://github.com/notb2-ai/geocat/actions/runs/47560230531)

## Оптимизация агрегатов GeoSite

| Категория | Вход | После | Записей с очищенными атрибутами | Атрибутов удалено | Дубликаты | Покрыты TLD | До семантической дедупликации | Удалено RootDomain | Удалено Full | Сохранены по метаданным или формату | Сокращение | Покрытие |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `geocat-ru` | 2181 | 1948 | 166 | 215 | 67 | 0 | 2114 | 49 | 117 | 0 | 10.68% | Эквивалентно |
| `geocat-tld` | 2192 | 711 | 166 | 215 | 67 | 1356 | 769 | 18 | 40 | 0 | 67.56% | Эквивалентно |

В исходный счётчик `geocat-tld` входят 11 фиксированных зон. Покрытие проверено относительно полного нефильтрованного входа каждой категории.

## 🔍 Что изменилось

**`geosite.dat`**: добавлено **0**, удалено **200**.

<details>
<summary><code>geocat-ru</code>: +0 / −145 (было 2093, стало 1948)</summary>

- <code>domain:adfox.ru [attrs: ads=bool:True]</code> · атрибуты удалены у 1 зап.
- <code>domain:admetrica.ru [attrs: ads=bool:True]</code> · атрибуты удалены у 1 зап.
- <code>domain:adsadvisor.io [attrs: ads=bool:True]</code> · атрибуты удалены у 1 зап.
- <code>domain:apptracer.ru [attrs: ads=bool:True, telemetry=bool:True]</code> · атрибуты удалены у 1 зап.
- <code>domain:cxhub.ru [attrs: ads=bool:True]</code> · атрибуты удалены у 1 зап.
- <code>domain:myadx.net [attrs: ads=bool:True]</code> · атрибуты удалены у 1 зап.
- <code>domain:neon.click [attrs: ads=bool:True]</code> · атрибуты удалены у 1 зап.
- <code>domain:sbermarketing.ru [attrs: ads=bool:True]</code> · атрибуты удалены у 1 зап.
- <code>domain:trace-flow.ru [attrs: ads=bool:True]</code> · атрибуты удалены у 1 зап.
- <code>domain:vk-analytics.ru [attrs: ads=bool:True]</code> · атрибуты удалены у 1 зап.
- <code>domain:webvisor.com [attrs: ads=bool:True, telemetry=bool:True]</code> · атрибуты удалены у 1 зап.
- <code>domain:webvisor.org [attrs: ads=bool:True, telemetry=bool:True]</code> · атрибуты удалены у 1 зап.
- <code>domain:yads.tech [attrs: ads=bool:True]</code> · атрибуты удалены у 1 зап.
- <code>domain:yandex-ad.cn [attrs: cn=bool:True]</code> · атрибуты удалены у 1 зап.
- <code>domain:yandex-metrica.ru [attrs: ads=bool:True, telemetry=bool:True]</code> · атрибуты удалены у 1 зап.
- <code>domain:yandexmetrica.com [attrs: ads=bool:True, telemetry=bool:True]</code> · атрибуты удалены у 1 зап.
- <code>domain:yango-ads.com [attrs: ads=bool:True]</code> · атрибуты удалены у 1 зап.
- <code>full:report.ap.yandex-net.ru [attrs: ads=bool:True]</code> · атрибуты удалены у 1 зап.
- ➖ <code>domain:a.mts.ru [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:mts.ru</code> после очистки атрибутов
- ➖ <code>domain:ad.mail.ru [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:mail.ru</code> после очистки атрибутов
- ➖ <code>domain:adfox.yandex.ru [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:yandex.ru</code> после очистки атрибутов
- ➖ <code>domain:ads.sber.ru [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:sber.ru</code> после очистки атрибутов
- ➖ <code>domain:ads.viqeo.tv [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:viqeo.tv</code> после очистки атрибутов
- ➖ <code>domain:ads.yandex [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:yandex</code> после очистки атрибутов
- ➖ <code>domain:ads.yandex.ru [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:yandex.ru</code> после очистки атрибутов
- ➖ <code>domain:adv.vk.com [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:vk.com</code> после очистки атрибутов
- ➖ <code>domain:adv.yandex.com [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:yandex.com</code> после очистки атрибутов
- ➖ <code>domain:adv.yandex.ru [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:yandex.ru</code> после очистки атрибутов
- ➖ <code>domain:alt-ad.mail.ru [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:mail.ru</code> после очистки атрибутов
- ➖ <code>domain:an.yandex.ru [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:yandex.ru</code> после очистки атрибутов
- ➖ <code>domain:analytics.vk.com [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:vk.com</code> после очистки атрибутов
- ➖ <code>domain:appmetrica.yandex.com [attrs: ads=bool:True, telemetry=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:yandex.com</code> после очистки атрибутов
- ➖ <code>domain:appmetrica.yandex.net [attrs: ads=bool:True, telemetry=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:yandex.net</code> после очистки атрибутов
- ➖ <code>domain:appmetrica.yandex.ru [attrs: ads=bool:True, telemetry=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:yandex.ru</code> после очистки атрибутов
- ➖ <code>domain:appmetrica.yango.com [attrs: ads=bool:True, telemetry=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:yango.com</code> после очистки атрибутов
- ➖ <code>domain:bs.yandex.ru [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:yandex.ru</code> после очистки атрибутов
- ➖ <code>domain:clck.yandex.ru [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:yandex.ru</code> после очистки атрибутов
- ➖ <code>domain:clickstream.sberbank.ru [attrs: ads=bool:True, telemetry=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:sberbank.ru</code> после очистки атрибутов
- ➖ <code>domain:counter.yandex.ru [attrs: ads=bool:True, telemetry=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:yandex.ru</code> после очистки атрибутов
- ➖ <code>domain:log.dzen.ru [attrs: ads=bool:True, telemetry=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:dzen.ru</code> после очистки атрибутов
- ➖ <code>domain:mc.yandex.ru [attrs: ads=bool:True, telemetry=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:yandex.ru</code> после очистки атрибутов
- ➖ <code>domain:metrics.viqeo.tv [attrs: ads=bool:True, telemetry=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:viqeo.tv</code> после очистки атрибутов
- ➖ <code>domain:metrika.yandex.com [attrs: ads=bool:True, telemetry=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:yandex.com</code> после очистки атрибутов
- ➖ <code>domain:metrika.yandex.net [attrs: ads=bool:True, telemetry=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:yandex.net</code> после очистки атрибутов
- ➖ <code>domain:metrika.yandex.ru [attrs: ads=bool:True, telemetry=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:yandex.ru</code> после очистки атрибутов
- ➖ <code>domain:ms.dzen.ru [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:dzen.ru</code> после очистки атрибутов
- ➖ <code>domain:ms.vk.com [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:vk.com</code> после очистки атрибутов
- ➖ <code>domain:ms.vk.ru [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:vk.ru</code> после очистки атрибутов
- ➖ <code>domain:obs.mts.ru [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:mts.ru</code> после очистки атрибутов
- ➖ <code>domain:r.mail.ru [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:mail.ru</code> после очистки атрибутов
- ➖ <code>domain:radar.imgsmail.ru [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:imgsmail.ru</code> после очистки атрибутов
- ➖ <code>domain:relap.mail.ru [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:mail.ru</code> после очистки атрибутов
- ➖ <code>domain:target.my.com [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:my.com</code> после очистки атрибутов
- ➖ <code>domain:target.vk.ru [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:vk.ru</code> после очистки атрибутов
- ➖ <code>domain:top-fwz1.mail.ru [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:mail.ru</code> после очистки атрибутов
- ➖ <code>domain:tracker-api.my.com [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:my.com</code> после очистки атрибутов
- ➖ <code>domain:tracker.my.com [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:my.com</code> после очистки атрибутов
- ➖ <code>full:1l-hit.mail.ru [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:mail.ru</code> после очистки атрибутов
- ➖ <code>full:1l-hit.vkplay.ru [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:vkplay.ru</code> после очистки атрибутов
- ➖ <code>full:ad.ozone.ru [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:ozone.ru</code> после очистки атрибутов
- ➖ <code>full:ad4.mail.ru [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:mail.ru</code> после очистки атрибутов
- ➖ <code>full:adblogger.vk.com [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:vk.com</code> после очистки атрибутов
- ➖ <code>full:adblogger.vk.ru [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:vk.ru</code> после очистки атрибутов
- ➖ <code>full:adfstat.yandex.ru [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:yandex.ru</code> после очистки атрибутов
- ➖ <code>full:ads-gate.wildberries.ru [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:wildberries.ru</code> после очистки атрибутов
- ➖ <code>full:ads-integration.rustore.ru [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:rustore.ru</code> после очистки атрибутов
- ➖ <code>full:ads-media.wildberries.ru [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:wildberries.ru</code> после очистки атрибутов
- ➖ <code>full:ads.dahlmessenger.com [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:dahlmessenger.com</code> после очистки атрибутов
- ➖ <code>full:ads.icq.com [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:icq.com</code> после очистки атрибутов
- ➖ <code>full:ads.rustore.ru [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:rustore.ru</code> после очистки атрибутов
- ➖ <code>full:ads.vk.com [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:vk.com</code> после очистки атрибутов
- ➖ <code>full:ads.vk.ru [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:vk.ru</code> после очистки атрибутов
- ➖ <code>full:ads.wildberries.ru [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:wildberries.ru</code> после очистки атрибутов
- ➖ <code>full:ads.x5.ru [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:x5.ru</code> после очистки атрибутов
- ➖ <code>full:ads.x5media.ru [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:x5media.ru</code> после очистки атрибутов
- ➖ <code>full:ads.yandex.com [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:yandex.com</code> после очистки атрибутов
- ➖ <code>full:ads.yango.com [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:yango.com</code> после очистки атрибутов
- ➖ <code>full:adsapp.dahlmessenger.com [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:dahlmessenger.com</code> после очистки атрибутов
- ➖ <code>full:adsapp.stage.telega.info [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:telega.info</code> после очистки атрибутов
- ➖ <code>full:adsapp.telega.info [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:telega.info</code> после очистки атрибутов
- ➖ <code>full:adsdk.yandex.ru [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:yandex.ru</code> после очистки атрибутов
- ➖ <code>full:adv.ozon.ru [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:ozon.ru</code> после очистки атрибутов
- ➖ <code>full:adv.rustore.ru [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:rustore.ru</code> после очистки атрибутов
- ➖ <code>full:adv.vk.ru [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:vk.ru</code> после очистки атрибутов
- ➖ <code>full:advert-api-sandbox.wb.ru [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:wb.ru</code> после очистки атрибутов
- ➖ <code>full:advert-api-sandbox.wildberries.ru [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:wildberries.ru</code> после очистки атрибутов
- ➖ <code>full:advert-api.wb.ru [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:wb.ru</code> после очистки атрибутов
- ➖ <code>full:advert-api.wildberries.ru [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:wildberries.ru</code> после очистки атрибутов
- ➖ <code>full:advert-media-api.wb.ru [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:wb.ru</code> после очистки атрибутов
- ➖ <code>full:advert-media-api.wildberries.ru [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:wildberries.ru</code> после очистки атрибутов
- ➖ <code>full:advk.vk.ru [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:vk.ru</code> после очистки атрибутов
- ➖ <code>full:agency-adv.ozon.ru [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:ozon.ru</code> после очистки атрибутов
- ➖ <code>full:alt-r.my.com [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:my.com</code> после очистки атрибутов
- ➖ <code>full:amc.yandex.ru [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:yandex.ru</code> после очистки атрибутов
- ➖ <code>full:an.mail.ru [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:mail.ru</code> после очистки атрибутов
- ➖ <code>full:analytics-adv.ozon.ru [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:ozon.ru</code> после очистки атрибутов
- ➖ <code>full:analytics-stage.wildberries.ru [attrs: ads=bool:True, telemetry=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:wildberries.ru</code> после очистки атрибутов
- ➖ <code>full:analytics.mobile.yandex.net [attrs: ads=bool:True, telemetry=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:yandex.net</code> после очистки атрибутов
- ➖ <code>full:analytics.vk.ru [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:vk.ru</code> после очистки атрибутов
- ➖ <code>full:analytics.wildberries.ru [attrs: ads=bool:True, telemetry=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:wildberries.ru</code> после очистки атрибутов
- ➖ <code>full:b2.mail.ru [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:mail.ru</code> после очистки атрибутов
- ➖ <code>full:beginners-adv.ozon.ru [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:ozon.ru</code> после очистки атрибутов
- ➖ <code>full:bs.mail.ru [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:mail.ru</code> после очистки атрибутов
- ➖ <code>full:clck.yandex.com [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:yandex.com</code> после очистки атрибутов
- ➖ <code>full:clck.yandex.net [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:yandex.net</code> после очистки атрибутов
- ➖ <code>full:clck.yango.com [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:yango.com</code> после очистки атрибутов
- ➖ <code>full:click.rustore.ru [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:rustore.ru</code> после очистки атрибутов
- ➖ <code>full:error-tracking.megamarket.tech [attrs: ads=bool:True, telemetry=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:megamarket.tech</code> после очистки атрибутов
- ➖ <code>full:google-analytics-suite.ozon.ru [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:ozon.ru</code> после очистки атрибутов
- ➖ <code>full:informer.yandex.ru [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:yandex.ru</code> после очистки атрибутов
- ➖ <code>full:log.strm.yandex.ru [attrs: ads=bool:True, telemetry=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:yandex.ru</code> после очистки атрибутов
- ➖ <code>full:loyalnost-adv.ozon.ru [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:ozon.ru</code> после очистки атрибутов
- ➖ <code>full:marketing-info.wildberries.ru [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:wildberries.ru</code> после очистки атрибутов
- ➖ <code>full:marketplace-sentry.wb.ru [attrs: ads=bool:True, telemetry=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:wb.ru</code> после очистки атрибутов
- ➖ <code>full:mc.yandex.com [attrs: ads=bool:True, telemetry=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:yandex.com</code> после очистки атрибутов
- ➖ <code>full:mc.yandex.net [attrs: ads=bool:True, telemetry=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:yandex.net</code> после очистки атрибутов
- ➖ <code>full:mc.yango.com [attrs: ads=bool:True, telemetry=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:yango.com</code> после очистки атрибутов
- ➖ <code>full:metrics.21-school.ru [attrs: ads=bool:True, telemetry=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:21-school.ru</code> после очистки атрибутов
- ➖ <code>full:metrika.kontur.ru [attrs: ads=bool:True, telemetry=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:kontur.ru</code> после очистки атрибутов
- ➖ <code>full:new-adv.ozon.ru [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:ozon.ru</code> после очистки атрибутов
- ➖ <code>full:pixel.rustore.ru [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:rustore.ru</code> после очистки атрибутов
- ➖ <code>full:pixel.yandex.com [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:yandex.com</code> после очистки атрибутов
- ➖ <code>full:prodvizhenie-adv.ozon.ru [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:ozon.ru</code> после очистки атрибутов
- ➖ <code>full:questions-adv.ozon.ru [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:ozon.ru</code> после очистки атрибутов
- ➖ <code>full:r0.mail.ru [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:mail.ru</code> после очистки атрибутов
- ➖ <code>full:r0.mradx.net [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:mradx.net</code> после очистки атрибутов
- ➖ <code>full:r1.mail.ru [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:mail.ru</code> после очистки атрибутов
- ➖ <code>full:reklama.mail.ru [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:mail.ru</code> после очистки атрибутов
- ➖ <code>full:rs.mail.ru [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:mail.ru</code> после очистки атрибутов
- ➖ <code>full:sentry-ng.g.smailru.net [attrs: ads=bool:True, telemetry=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:smailru.net</code> после очистки атрибутов
- ➖ <code>full:sentry.dev-my.com [attrs: ads=bool:True, telemetry=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:dev-my.com</code> после очистки атрибутов
- ➖ <code>full:sentry.dev-my.games [attrs: ads=bool:True, telemetry=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:dev-my.games</code> после очистки атрибутов
- ➖ <code>full:sentry.iptv.rt.ru [attrs: ads=bool:True, telemetry=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:rt.ru</code> после очистки атрибутов
- ➖ <code>full:sentry.kontur.host [attrs: ads=bool:True, telemetry=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:kontur.host</code> после очистки атрибутов
- ➖ <code>full:sentry.ozon.ru [attrs: ads=bool:True, telemetry=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:ozon.ru</code> после очистки атрибутов
- ➖ <code>full:sentry.rustore.ru [attrs: ads=bool:True, telemetry=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:rustore.ru</code> после очистки атрибутов
- ➖ <code>full:sentry.sberauto.com [attrs: ads=bool:True, telemetry=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:sberauto.com</code> после очистки атрибутов
- ➖ <code>full:sentry.viqeo.tv [attrs: ads=bool:True, telemetry=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:viqeo.tv</code> после очистки атрибутов
- ➖ <code>full:sentry.wb.ru [attrs: ads=bool:True, telemetry=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:wb.ru</code> после очистки атрибутов
- ➖ <code>full:sentry.x5.ru [attrs: ads=bool:True, telemetry=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:x5.ru</code> после очистки атрибутов
- ➖ <code>full:srch-telemeter10.g.smailru.net [attrs: ads=bool:True, telemetry=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:smailru.net</code> после очистки атрибутов
- ➖ <code>full:stacks.vk-portal.net [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:vk-portal.net</code> после очистки атрибутов
- ➖ <code>full:stats.avito.ru [attrs: ads=bool:True, telemetry=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:avito.ru</code> после очистки атрибутов
- ➖ <code>full:stats.dahlmessenger.com [attrs: ads=bool:True, telemetry=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:dahlmessenger.com</code> после очистки атрибутов
- ➖ <code>full:stats.dev.telega.info [attrs: ads=bool:True, telemetry=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:telega.info</code> после очистки атрибутов
- ➖ <code>full:stats.rustore.ru [attrs: ads=bool:True, telemetry=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:rustore.ru</code> после очистки атрибутов
- ➖ <code>full:stats.telega.info [attrs: ads=bool:True, telemetry=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:telega.info</code> после очистки атрибутов
- ➖ <code>full:stats.vk-portal.net [attrs: ads=bool:True, telemetry=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:vk-portal.net</code> после очистки атрибутов
- ➖ <code>full:t.mail.ru [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:mail.ru</code> после очистки атрибутов
- ➖ <code>full:target.vk.com [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:vk.com</code> после очистки атрибутов
- ➖ <code>full:top-staging.mail.ru [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:mail.ru</code> после очистки атрибутов
- ➖ <code>full:tracing-http.megamarket.tech [attrs: ads=bool:True, telemetry=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:megamarket.tech</code> после очистки атрибутов
- ➖ <code>full:visor.sberbank.ru [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:sberbank.ru</code> после очистки атрибутов
- ➖ <code>full:web-analytics.wildberries.ru [attrs: ads=bool:True, telemetry=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:wildberries.ru</code> после очистки атрибутов
- ➖ <code>full:whiteline.mail.ru [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:mail.ru</code> после очистки атрибутов
- ➖ <code>full:xapi.ozon.by [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:ozon.by</code> после очистки атрибутов
- ➖ <code>full:xapi.ozon.com [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:ozon.com</code> после очистки атрибутов
- ➖ <code>full:xapi.ozon.com.by [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:ozon.com.by</code> после очистки атрибутов
- ➖ <code>full:xapi.ozon.com.kz [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:ozon.com.kz</code> после очистки атрибутов
- ➖ <code>full:xapi.ozon.kz [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:ozon.kz</code> после очистки атрибутов
- ➖ <code>full:xapi.ozon.ru [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:ozon.ru</code> после очистки атрибутов
- ➖ <code>full:xapi.ozonru.me [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:ozonru.me</code> после очистки атрибутов
- ➖ <code>full:xray.mail.ru [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:mail.ru</code> после очистки атрибутов

</details>

<details>
<summary><code>geocat-tld</code>: +0 / −55 (было 766, стало 711)</summary>

- <code>domain:adsadvisor.io [attrs: ads=bool:True]</code> · атрибуты удалены у 1 зап.
- <code>domain:myadx.net [attrs: ads=bool:True]</code> · атрибуты удалены у 1 зап.
- <code>domain:neon.click [attrs: ads=bool:True]</code> · атрибуты удалены у 1 зап.
- <code>domain:webvisor.com [attrs: ads=bool:True, telemetry=bool:True]</code> · атрибуты удалены у 1 зап.
- <code>domain:webvisor.org [attrs: ads=bool:True, telemetry=bool:True]</code> · атрибуты удалены у 1 зап.
- <code>domain:yads.tech [attrs: ads=bool:True]</code> · атрибуты удалены у 1 зап.
- <code>domain:yandex-ad.cn [attrs: cn=bool:True]</code> · атрибуты удалены у 1 зап.
- <code>domain:yandexmetrica.com [attrs: ads=bool:True, telemetry=bool:True]</code> · атрибуты удалены у 1 зап.
- <code>domain:yango-ads.com [attrs: ads=bool:True]</code> · атрибуты удалены у 1 зап.
- ➖ <code>domain:ads.viqeo.tv [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:viqeo.tv</code> после очистки атрибутов
- ➖ <code>domain:ads.yandex [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:yandex</code> после очистки атрибутов
- ➖ <code>domain:adv.vk.com [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:vk.com</code> после очистки атрибутов
- ➖ <code>domain:adv.yandex.com [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:yandex.com</code> после очистки атрибутов
- ➖ <code>domain:analytics.vk.com [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:vk.com</code> после очистки атрибутов
- ➖ <code>domain:appmetrica.yandex.com [attrs: ads=bool:True, telemetry=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:yandex.com</code> после очистки атрибутов
- ➖ <code>domain:appmetrica.yandex.net [attrs: ads=bool:True, telemetry=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:yandex.net</code> после очистки атрибутов
- ➖ <code>domain:appmetrica.yango.com [attrs: ads=bool:True, telemetry=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:yango.com</code> после очистки атрибутов
- ➖ <code>domain:metrics.viqeo.tv [attrs: ads=bool:True, telemetry=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:viqeo.tv</code> после очистки атрибутов
- ➖ <code>domain:metrika.yandex.com [attrs: ads=bool:True, telemetry=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:yandex.com</code> после очистки атрибутов
- ➖ <code>domain:metrika.yandex.net [attrs: ads=bool:True, telemetry=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:yandex.net</code> после очистки атрибутов
- ➖ <code>domain:ms.vk.com [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:vk.com</code> после очистки атрибутов
- ➖ <code>domain:target.my.com [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:my.com</code> после очистки атрибутов
- ➖ <code>domain:tracker-api.my.com [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:my.com</code> после очистки атрибутов
- ➖ <code>domain:tracker.my.com [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:my.com</code> после очистки атрибутов
- ➖ <code>full:adblogger.vk.com [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:vk.com</code> после очистки атрибутов
- ➖ <code>full:ads.dahlmessenger.com [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:dahlmessenger.com</code> после очистки атрибутов
- ➖ <code>full:ads.icq.com [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:icq.com</code> после очистки атрибутов
- ➖ <code>full:ads.vk.com [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:vk.com</code> после очистки атрибутов
- ➖ <code>full:ads.yandex.com [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:yandex.com</code> после очистки атрибутов
- ➖ <code>full:ads.yango.com [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:yango.com</code> после очистки атрибутов
- ➖ <code>full:adsapp.dahlmessenger.com [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:dahlmessenger.com</code> после очистки атрибутов
- ➖ <code>full:adsapp.stage.telega.info [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:telega.info</code> после очистки атрибутов
- ➖ <code>full:adsapp.telega.info [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:telega.info</code> после очистки атрибутов
- ➖ <code>full:alt-r.my.com [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:my.com</code> после очистки атрибутов
- ➖ <code>full:analytics.mobile.yandex.net [attrs: ads=bool:True, telemetry=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:yandex.net</code> после очистки атрибутов
- ➖ <code>full:clck.yandex.com [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:yandex.com</code> после очистки атрибутов
- ➖ <code>full:clck.yandex.net [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:yandex.net</code> после очистки атрибутов
- ➖ <code>full:clck.yango.com [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:yango.com</code> после очистки атрибутов
- ➖ <code>full:error-tracking.megamarket.tech [attrs: ads=bool:True, telemetry=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:megamarket.tech</code> после очистки атрибутов
- ➖ <code>full:mc.yandex.com [attrs: ads=bool:True, telemetry=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:yandex.com</code> после очистки атрибутов
- ➖ <code>full:mc.yandex.net [attrs: ads=bool:True, telemetry=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:yandex.net</code> после очистки атрибутов
- ➖ <code>full:mc.yango.com [attrs: ads=bool:True, telemetry=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:yango.com</code> после очистки атрибутов
- ➖ <code>full:pixel.yandex.com [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:yandex.com</code> после очистки атрибутов
- ➖ <code>full:r0.mradx.net [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:mradx.net</code> после очистки атрибутов
- ➖ <code>full:sentry-ng.g.smailru.net [attrs: ads=bool:True, telemetry=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:smailru.net</code> после очистки атрибутов
- ➖ <code>full:sentry.dev-my.com [attrs: ads=bool:True, telemetry=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:dev-my.com</code> после очистки атрибутов
- ➖ <code>full:sentry.dev-my.games [attrs: ads=bool:True, telemetry=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:dev-my.games</code> после очистки атрибутов
- ➖ <code>full:sentry.kontur.host [attrs: ads=bool:True, telemetry=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:kontur.host</code> после очистки атрибутов
- ➖ <code>full:sentry.sberauto.com [attrs: ads=bool:True, telemetry=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:sberauto.com</code> после очистки атрибутов
- ➖ <code>full:sentry.viqeo.tv [attrs: ads=bool:True, telemetry=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:viqeo.tv</code> после очистки атрибутов
- ➖ <code>full:srch-telemeter10.g.smailru.net [attrs: ads=bool:True, telemetry=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:smailru.net</code> после очистки атрибутов
- ➖ <code>full:stacks.vk-portal.net [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:vk-portal.net</code> после очистки атрибутов
- ➖ <code>full:stats.dahlmessenger.com [attrs: ads=bool:True, telemetry=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:dahlmessenger.com</code> после очистки атрибутов
- ➖ <code>full:stats.dev.telega.info [attrs: ads=bool:True, telemetry=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:telega.info</code> после очистки атрибутов
- ➖ <code>full:stats.telega.info [attrs: ads=bool:True, telemetry=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:telega.info</code> после очистки атрибутов
- ➖ <code>full:stats.vk-portal.net [attrs: ads=bool:True, telemetry=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:vk-portal.net</code> после очистки атрибутов
- ➖ <code>full:target.vk.com [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:vk.com</code> после очистки атрибутов
- ➖ <code>full:tracing-http.megamarket.tech [attrs: ads=bool:True, telemetry=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:megamarket.tech</code> после очистки атрибутов
- ➖ <code>full:xapi.ozon.by [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:ozon.by</code> после очистки атрибутов
- ➖ <code>full:xapi.ozon.com [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:ozon.com</code> после очистки атрибутов
- ➖ <code>full:xapi.ozon.com.by [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:ozon.com.by</code> после очистки атрибутов
- ➖ <code>full:xapi.ozon.com.kz [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:ozon.com.kz</code> после очистки атрибутов
- ➖ <code>full:xapi.ozon.kz [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:ozon.kz</code> после очистки атрибутов
- ➖ <code>full:xapi.ozonru.me [attrs: ads=bool:True]</code> · семантическая оптимизация, покрыто <code>domain:ozonru.me</code> после очистки атрибутов

</details>

Изменения типа и изменения атрибутов исходных категорий отображаются как удаление старой записи и добавление новой.

<!-- sing-box-report -->

## Проверенные DAT и SRS

| Категория | Записей DAT | Записей SRS v2 | SRS, байт | Покрытие |
|---|---:|---:|---:|---|
| `geocat-ru` | 1948 | 1948 | 12652 | Эквивалентно |
| `geocat-tld` | 711 | 711 | 5356 | Эквивалентно |

Общий `geosite.dat` — 87,121 байт. SHA-256 DAT и SRS указаны в [метаданных](metadata/geosite.dat.json).
