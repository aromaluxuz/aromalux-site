# Как загрузить сайт aromalux.uz на Sprinthost

Файл: **aromalux-site.zip** (лежит рядом с этой инструкцией). Внутри готовый сайт: 26 страниц (13 на русском и 13 на узбекском), картинки, шрифты,
`.htaccess`, `robots.txt`, `sitemap.xml`, `llms.txt`. База данных и PHP не нужны, это простые HTML-файлы.

## Перед загрузкой
1. Войти в панель Sprinthost: https://cp.sprinthost.ru (логин и пароль даёт владелец).
2. **Проверить SSL.** В разделе SSL-сертификатов для aromalux.uz должен быть включён сертификат (Let's Encrypt).
   Сайт сам перенаправляет на https://, без сертификата он не откроется.
3. **Сохранить старый сайт.** В файловом менеджере открыть папку сайта aromalux.uz (обычно `domains/aromalux.uz/public_html`),
   выделить всё и скачать архивом или переложить в папку `old-site-2026-11` вне `public_html`.
   Почту это не затрагивает: она хранится отдельно.

## Загрузка
4. Очистить папку `public_html` (после резервной копии).
5. Загрузить в неё `aromalux-site.zip` и распаковать там же (в файловом менеджере: правой кнопкой, «Распаковать»).
6. Проверить, что `index.html`, `.htaccess` и папки `assets`, `biznes`, `aromaty`, `diffuzory`, `arenda`, `dlya-doma-i-avto`, `samarkand`, `uz` лежат **прямо в `public_html`**,
   а не во вложенной папке. Если оказались во вложенной, перенести их на уровень выше.
   Файл `.htaccess` скрытый: в файловом менеджере может понадобиться «показывать скрытые файлы».
7. Удалить сам zip-файл из `public_html`.

## Проверка после загрузки
Открыть в браузере (и на телефоне):
- https://aromalux.uz/ и https://aromalux.uz/uz/
- https://aromalux.uz/biznes/ , https://aromalux.uz/aromaty/ , https://aromalux.uz/samarkand/
- https://aromalux.uz/diffuzory/ , https://aromalux.uz/arenda/ , https://aromalux.uz/dlya-doma-i-avto/ , https://aromalux.uz/biznes/oteli/
- http://aromalux.uz и https://www.aromalux.uz должны сами перейти на https://aromalux.uz/
- https://aromalux.uz/sitemap.xml открывается

Если вместо сайта ошибка 500, переименуйте `.htaccess` в `htaccess-off` и напишите нам: значит, хостинг не принял какое-то правило.

## После загрузки (сделаем мы)
- Отправить sitemap в Google Search Console и Яндекс Вебмастер.
- Проверить разметку для Google и ИИ-поиска на живом сайте.

## Если сайт загружает программист на свой сервер
Это обычные статические HTML-файлы, без PHP и базы данных. Всё содержимое архива положить в корень домена aromalux.uz,
включая скрытый `.htaccess`. На Apache он сам включает переход на https и на адрес без www. На nginx `.htaccess` не работает:
тогда эти два перенаправления (http → https, www → без www) нужно настроить в конфигурации сервера, и нужен SSL-сертификат для домена.
