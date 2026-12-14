# Сайт aromalux.uz

**Готовый сайт в обычном HTML (для загрузки на хостинг): [скачать архив](https://github.com/aromaluxuz/aromalux-site/archive/refs/heads/html.zip)** · [посмотреть файлы](https://github.com/aromaluxuz/aromalux-site/tree/html)

В этой ветке (main) лежат исходники для редактирования, загружать их на хостинг не нужно.

## Для программиста: как загрузить (Python на хостинге НЕ нужен)
Готовый сайт — это обычные статические файлы: HTML, CSS, JS, картинки, шрифты, видео. Ни Python, ни PHP, ни базы данных на сервере не нужно.
Python используется только у нас, чтобы собрать эти файлы, как «редактор».
1. Скачайте архив: aromalux-site.zip (присылаем) или во вкладке Actions репозитория → последний запуск → Artifacts → aromalux-site.
2. Распакуйте и загрузите ВСЁ содержимое в корень домена (public_html), включая скрытый `.htaccess`.
3. Подойдёт любой хостинг. На Apache `.htaccess` сам включит https и адрес без www; на nginx эти два перенаправления настройте в конфиге.
4. Проверка: открываются https://aromalux.uz/, /uz/, /diffuzory/, /biznes/oteli/, /sitemap.xml.

- `src/` исходники: тексты (`content_ru.py`, `content_biznes_ru.py`), шаблоны, стили, скрипт, картинки.
- Сборка: `cd src && python3 build.py prod` → папка `dist/`. Черновик для просмотра: `python3 build.py preview <папка>`.
- `aromalux-site.zip` содержимое `dist/` для загрузки на Sprinthost.

## Автозагрузка на хостинг (настраивает программист один раз)
После каждого изменения GitHub сам собирает сайт и может сам загрузить его на хостинг по FTP.
Владелец репозитория (или программист с доступом collaborator) добавляет в Settings → Secrets and variables → Actions → New repository secret:
- `FTP_SERVER` (адрес FTP-сервера хостинга), `FTP_USERNAME`, `FTP_PASSWORD`;
- необязательно `FTP_DIR`: папка сайта на сервере, по умолчанию `public_html/` (с косой чертой в конце).
Подключение по FTPS (FTP с шифрованием). Пока секретов нет, загрузка просто пропускается.
Пароли вводит сам владелец или программист, в коде и в чатах их не храним.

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

## Статьи (14.12.2026)
- Раздел /stati/ и /uz/stati/: хаб и по странице на статью, разметка BlogPosting + FAQPage + хлебные крошки, sitemap, llms.txt, ссылка в подвале.
- Статья = файл `src/stati/<slug>.py` со словарём ARTICLE (RU и UZ). Файлы, начинающиеся с «_», не публикуются (черновики).
- Настройки, правила и план тем на 24 недели: `src/stati/README.md`.
