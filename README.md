# Сайт aromalux.uz

- `src/` исходники: тексты (`content_ru.py`, `content_biznes_ru.py`), шаблоны, стили, скрипт, картинки.
- Сборка: `cd src && python3 build.py prod` → папка `dist/`. Черновик для просмотра: `python3 build.py preview <папка>`.
- `aromalux-site.zip` содержимое `dist/` для загрузки на Sprinthost.

## Как залить на Sprinthost (для человека, который загружает)
1. Сделать резервную копию текущего сайта (скачать файлы из папки сайта).
2. Распаковать архив и загрузить всё содержимое в корневую папку домена aromalux.uz (обычно `aromalux.uz/public_html`), включая скрытый файл `.htaccess`.
3. Проверить: https://aromalux.uz/ и https://aromalux.uz/biznes/ открываются, работает https.
4. В Google Search Console и Яндекс Вебмастере отправить https://aromalux.uz/sitemap.xml.

Статус 23.11.2026: черновик на согласовании у владельца, на хостинг пока не заливать.

## Языки (23.11.2026)
- Русский: / и /biznes/. Узбекский (латиница): /uz/ и /uz/biznes/. Переключатель языка в шапке, hreflang ru/uz/x-default в страницах и в sitemap.xml.
- Тексты: src/content_ru.py, src/content_biznes_ru.py (русский), src/content_uz.py (с словарём T для строк шаблонов и сайта), src/content_biznes_uz.py.

## Структура после доработки SEO (09.12.2026)
- 26 страниц: главная (Ташкент), /biznes/ (хаб отраслей), 6 страниц отраслей /biznes/oteli|kafe|salony|ofisy|kliniki|magaziny/,
  /diffuzory/, /aromaty/, /arenda/, /dlya-doma-i-avto/, /samarkand/ и те же страницы на узбекском под /uz/.
- Тексты новых страниц, title и description: src/content_pages.py. Шаблоны: diffuzory.html, arenda.html, dom.html, otrasl.html
  и общие части _crumbs, _faq, _models, _industry, _packages, _seealso.
- Узбекский текст пишется в шаблонах обычной латиницей, а при сборке переводится в новую латиницу (src/latin.py, ЗРУ-1184):
  Ö, Ğ, Ş, Ç. Названия брендов, ароматов и клиентов не меняются (список KEEP в latin.py). Выключатель: UZ_NEW_LATIN в build.py.
- Сборка сама проверяет длину title (до 60) и description (до 160), один H1 на странице и собирает sitemap.xml.

## Аналитика и рекламные метки (09.12.2026)
- Где включать: `src/build.py`, словарь `TRACKING`. Пустое значение = метка на сайт не ставится. Метки только на опубликованном сайте (prod), в черновике их нет.
  - `meta_pixel`: пиксель Meta «AROMALUXUZ» 2209093026578871 (рекламный кабинет «Mijozlar 2»). Уже включён.
  - `ga4`: Google Analytics 4 (G-…), `gads` и `gads_contact`: Google Ads (AW-… и AW-…/метка конверсии), `ym`: номер счётчика Яндекс Метрики (с Вебвизором).
  - Эти номера не секретные. Токен Conversions API сюда не класть никогда.
- События (src/static/site.js, в конце):
  | Что сделал посетитель | Meta | GA4 | Метрика (цель) |
  |---|---|---|---|
  | открыл любую страницу | PageView | page_view (сам) | (сам) |
  | открыл не главную страницу (диффузоры, ароматы, аренда, отрасли…) | ViewContent | (сам) | — |
  | первый выбор в квизе «подбор аромата» | QuizStart | quiz_start | quizstart |
  | нажал «Получить пробники» в квизе (уходит в Telegram с ответами) | Lead | generate_lead, place=quiz | lead |
  | нажал Telegram, телефон, Instagram или e-mail | Contact (content_name = telegram/phone/…, content_category = место кнопки) | generate_lead | contact_telegram, contact_phone… |
- У событий Meta есть eventID: если позже подключим Conversions API с сервера, одно и то же событие не посчитается дважды.
- Ссылки на видеоотзывы в Telegram-канале не считаются контактом.
