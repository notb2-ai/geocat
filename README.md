# GeoCat 🐈

Компактные базы GeoSite и GeoIP для v2rayNG и два набора правил для sing-box на основе RunetFreedom.

Выбранные категории сохранены без изменения содержимого.

**[Проверить домены](https://notb2-ai.github.io/geocat/)** · **[Статус обновлений](STATUS.md)**




[![Last Update](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2Fnotb2-ai%2Fgeocat%2Fmain%2Fmetadata%2Fstatus.json&query=%24.checked_at_moscow&label=Last%20Update&color=blue)](https://github.com/notb2-ai/geocat/blob/main/STATUS.md)
[![Last Trigger](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fapi.github.com%2Frepos%2Fnotb2-ai%2Fgeocat%2Factions%2Fworkflows%2Fbuild.yml%2Fruns%3Fper_page%3D1&query=%24.workflow_runs%5B0%5D.event&label=Last%20Trigger&color=blue)](STATUS.md)

[![GeoSite](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2Fnotb2-ai%2Fgeocat%2Fmain%2Fmetadata%2Fgeosite.dat.json&query=%24.rule_count&label=GeoSite&suffix=%20rules&color=blue)](https://github.com/notb2-ai/geocat/blob/main/metadata/geosite.dat.json)
[![GeoCat RU](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2Fnotb2-ai%2Fgeocat%2Fmain%2Fmetadata%2Fgeosite.dat.json&query=%24.category_counts%5B%22geocat-ru%22%5D&label=GeoCat%20RU&suffix=%20rules&color=blue)](https://github.com/notb2-ai/geocat/blob/main/metadata/geosite.dat.json)
[![GeoCat TLD](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2Fnotb2-ai%2Fgeocat%2Fmain%2Fmetadata%2Fgeosite.dat.json&query=%24.category_counts%5B%22geocat-tld%22%5D&label=GeoCat%20TLD&suffix=%20rules&color=blue)](https://github.com/notb2-ai/geocat/blob/main/metadata/geosite.dat.json)
[![GeoIP](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2Fnotb2-ai%2Fgeocat%2Fmain%2Fmetadata%2Fgeoip.dat.json&query=%24.rule_count&label=GeoIP&suffix=%20CIDR&color=blue)](https://github.com/notb2-ai/geocat/blob/main/metadata/geoip.dat.json)
[![GeoSite Size](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2Fnotb2-ai%2Fgeocat%2Fmain%2Fmetadata%2Fgeosite.dat.json&query=%24.output_bytes&label=GeoSite%20Size&suffix=%20B&color=blue)](https://github.com/notb2-ai/geocat/blob/main/geosite.dat)
[![GeoIP Size](https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2Fnotb2-ai%2Fgeocat%2Fmain%2Fmetadata%2Fgeoip.dat.json&query=%24.output_bytes&label=GeoIP%20Size&suffix=%20B&color=blue)](https://github.com/notb2-ai/geocat/blob/main/geoip.dat)







## Скачать

**[geosite.dat](https://raw.githubusercontent.com/notb2-ai/geocat/main/geosite.dat)**

```text
https://raw.githubusercontent.com/notb2-ai/geocat/main/geosite.dat
```

**[geoip.dat](https://raw.githubusercontent.com/notb2-ai/geocat/main/geoip.dat)**

```text
https://raw.githubusercontent.com/notb2-ai/geocat/main/geoip.dat
```

## Подключить в v2rayNG

1. Открой **Asset files → + → URL**.
2. Добавь ссылки выше с именами **geosite.dat** и **geoip.dat**.
3. Нажми **☁️**, дождись загрузки и переподключи VPN.

Если источники уже добавлены, достаточно заменить их URL. Штатный **geoip-only-cn-private.dat** оставь без изменений.

## Подключить в sing-box

Каждый SRS собирается из одноимённой категории в `geosite.dat`. [Состав категорий](#категории-в-маршрутах)

**Основной GeoCat · [geocat-ru.srs](https://raw.githubusercontent.com/notb2-ai/geocat/main/sing-box/geocat-ru.srs)**

```text
https://raw.githubusercontent.com/notb2-ai/geocat/main/sing-box/geocat-ru.srs
```

**GeoCat с покрытием 11 зон · [geocat-tld.srs](https://raw.githubusercontent.com/notb2-ai/geocat/main/sing-box/geocat-tld.srs)**

```text
https://raw.githubusercontent.com/notb2-ai/geocat/main/sing-box/geocat-tld.srs
```

Добавь набор в `route.rule_set`, а правила из примера — в `route.rules` перед общим правилом отправки трафика в прокси. Оба правила используют существующий выход с тегом `direct`.

Правило `ip_is_private` отправляет трафик к непубличным IP-адресам напрямую. Оно встроено в sing-box и работает без скачивания GeoIP-базы.

```json
{
  "route": {
    "rule_set": [
      {
        "type": "remote",
        "tag": "geocat-ru",
        "format": "binary",
        "url": "https://raw.githubusercontent.com/notb2-ai/geocat/main/sing-box/geocat-ru.srs",
        "update_interval": "12h"
      }
    ],
    "rules": [
      {
        "ip_is_private": true,
        "action": "route",
        "outbound": "direct"
      },
      {
        "rule_set": "geocat-ru",
        "action": "route",
        "outbound": "direct"
      }
    ]
  }
}
```

В примере используется `geocat-ru`. Чтобы выбрать `geocat-tld`, замени `url` записи в `route.rule_set`. Если поменяешь и `tag` на `geocat-tld`, обнови ссылки на этот тег в `route.rules` и, если они есть, в `dns.rules`.

С `update_interval: "12h"` sing-box проверяет обновления набора каждые 12 часов. GitHub Actions публикует свежую версию по своему расписанию. [Документация sing-box](https://sing-box.sagernet.org/configuration/rule-set/)

## Обновления

GitHub Actions проверяет новые базы ежедневно в 16:10 МСК. Возможны задержки запуска на GitHub. Файлы `.dat` и `.srs` собираются в одном запуске, а изменения публикуются одним коммитом. Дата последней успешной проверки баз указана в [статусе](STATUS.md).


## Состав баз

<!-- categories:start -->
<details>
<summary>GeoSite — категорий: 33 — показать список</summary>

```text
ru-available-only-inside
category-bank-ru
category-ecommerce-ru
category-retail-ru
category-entertainment-ru
yandex
mailru-group
category-ai-ru
category-medicine-ru
category-travel-ru
megafon
mts-ru
rostelecom
t2-ru
category-forums-ru
category-tech-media-ru
category-education-ru
category-media-ru
regru
nic-ru
2gis
cdek
kontur
bitrix
sber
headhunter
skyeng
timeweb
selectel
beget
myoffice-ru
geocat-ru
geocat-tld
```

</details>

<details>
<summary>GeoIP — категорий: 2 — показать список</summary>

```text
private
ru
```

</details>

<details>
<summary>Ручные домены geocat-ru — 77</summary>

```text
dom.ru
beeline.ru
pachca.com
qplus.ru
tengri-retreat.ru
tinkoff.com
wildberries.com
skyeng.net
amediateka.com
rambler.com
afisha.com
drom.com
hh.com
superjob.com
skillbox.com
geekbrains.com
superjob.ru
netmonet.co
mironline.ru
privetmir.ru
vamprivet.ru
cbrpay.ru
mir-platform.ru
cloudtips.ru
vtb.tips
2tip.ru
tipsta.ru
spasibomir.ru
tips.tips
kleek.ru
eatandsplit.com
paymo.ru
saby.ru
sbtips.ru
payanyway.ru
cloudpayments.ru
robokassa.ru
robokassa.com
unitpay.ru
unitpay.money
uniteller.ru
paykeeper.ru
paymaster.ru
payselection.com
payture.com
platron.ru
assist.ru
paysecure.ru
payonline.ru
payonlinesystem.com
payonline-sbp.ru
paygine.ru
paygine.com
methodpay.ru
mandarin.io
prodamus.ru
payform.ru
arsenalpay.ru
intellectmoney.ru
ckassa.ru
impay.ru
invoicebox.ru
mixplat.ru
cdekpay.ru
life-pay.ru
gateline.ru
lava.ru
w1.money
podeli.ru
platichastyami.ru
plait.ru
mokka.ru
paylate.ru
rigla.ru
101hotels.com
banki.ru
finuslugi.ru
```

</details>
<!-- categories:end -->

Состав хранится в [списке GeoSite](config/geosite-categories.txt) и [списке GeoIP](config/geoip-categories.txt). Категории сохраняются при обновлении.

### Категории в маршрутах

В поле **Domain** можно выбрать один из двух наборов GeoCat или указать отдельную исходную категорию.

**Основной GeoCat** объединяет доменные правила из выбранных категорий GeoSite и ручного списка. Оригинальные категории доступны отдельно в `geosite.dat` со всеми исходными атрибутами RunetFreedom.

Оба агрегата GeoCat предназначены для маршрутизации целиком. В агрегатах атрибуты удаляются, поэтому для выборок по `@attribute` используй исходные категории.

```text
geosite:geocat-ru
```

**GeoCat с покрытием зон** включает все домены в 11 фиксированных зонах и исходные доменные правила агрегата, покрытие которых этими зонами не доказано. Точные домены и доменные суффиксы, уже покрытые этими зонами, исключаются из `geocat-tld`, в том числе из ручного списка.

```text
geosite:geocat-tld
```

Фиксированные зоны — `.ru`, `.su`, `.рф`, `.moscow`, `.москва`, `.tatar`, `.онлайн`, `.сайт`, `.орг`, `.дети` и `.рус`. Обе категории и оба SRS обновляются в одном запуске.

При каждой пересборке GeoCat удаляет атрибуты из агрегатов и объединяет дубликаты. Суффикс исключает дочернее правило, когда его покрытие доказано по границам доменных меток. SRS собираются непосредственно из итогового DAT. Сборщик проверяет единое нефильтрованное покрытие DAT и SRS и декомпилирует оба SRS. Для ASCII-имён Full и RootDomain с заглавными буквами SRS использует нижний регистр, как при сопоставлении в Xray. DAT сохраняет исходное написание. Статистика доступна в [отчёте](STATUS.md).

Направления direct/proxy/block задаются в клиенте. Все категории, используемые его правилами, должны присутствовать в соответствующей базе.

## Источники

Данные: [RunetFreedom](https://github.com/runetfreedom/russia-v2ray-rules-dat). Генератор GeoSite: [russia-blocked-geosite](https://github.com/runetfreedom/russia-blocked-geosite).

GeoCat — независимый проект, не официальная сборка RunetFreedom. Лицензия репозитория — [GPL-3.0](LICENSE); условия отдельных исходных списков смотри у их авторов.
