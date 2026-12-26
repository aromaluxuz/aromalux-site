"""Статья 1 из плана (src/stati/README.md): как выбрать аромадиффузор для помещения.

Факты только из файлов сайта (content_ru.py, content_uz.py, content_pages.py): площади моделей, цены «от»,
расход масла, гарантия, пробники, доставка. Ссылки [текст](id_страницы#якорь) превращаются в ссылки сайта.
"""

ARTICLE = {
    'slug': 'kak-vybrat-aromadiffuzor',
    'date': '2026-12-14',
    'keywords': {
        'ru': ['как выбрать аромадиффузор', 'аромадиффузор для помещения', 'диффузор для ароматизации помещений',
               'какой диффузор нужен на 100 м2', 'диффузор холодной диффузии'],
        'uz': ['aromadiffuzor qanday tanlanadi', 'xona uchun aromadiffuzor', 'xonani aromatlash diffuzori'],
    },
    'see': ['diffuzory', 'aromaty', 'arenda'],
    'ru': dict(
        title='Как выбрать аромадиффузор для помещения | AROMALUX',
        desc='Как подобрать аромадиффузор по площади, типу и обслуживанию: модели на 30–1000 м², расход масла, '
             'частые ошибки и ответы. Советы AROMALUX, Ташкент.',
        crumb='Как выбрать аромадиффузор',
        h1='Как выбрать аромадиффузор для помещения',
        lead='Чтобы аромат был ровным и не раздражал, диффузор подбирают по площади, типу помещения и тому, как его '
             'удобно обслуживать. Разбираем по шагам: таблица моделей, расчёт масла и ошибки, которых лучше избежать.',
        short=[
            'Считайте площадь зоны, которую нужно наполнить ароматом, а не всего здания.',
            'До 100 м² хватает одного компактного диффузора, на 200–350 м² нужен Pro 200 или Pro 300, '
            'на 500–1000 м² Smart 500 через вентиляцию или Pro Hotel.',
            'Для бизнеса подходит диффузор холодной диффузии: масло распыляется без воды и нагрева, '
            'интенсивность и график работы настраиваются.',
            'Масла уходит в среднем 50–100 г в месяц на 100 м².',
            'Перед покупкой проверьте аромат по пробникам: до 5 бесплатно, по 1 г.',
        ],
        body=[
            ('h2', 'Шаг 1. Посчитайте площадь, которую нужно ароматизировать'),
            ('p', 'Считайте не всю площадь здания, а зону, где бывают гости: зал, ресепшн, лобби, торговый зал. '
                  'Склад, кухня и подсобки обычно в расчёт не входят.'),
            ('p', 'Если зоны разделены стенами и дверями, аромат сам между ними не распределится. Лучше поставить '
                  'небольшой диффузор в каждую зону, чем один мощный на всё помещение. Для высоких потолков, '
                  'как в лобби или торговом центре, берите модель с запасом по площади или подключайте аромат к вентиляции.'),
            ('h2', 'Шаг 2. Выберите тип диффузора'),
            ('table', dict(cols=['Тип', 'Как работает', 'Кому подходит'], rows=[
                ['Холодная диффузия', 'Масло распыляется в мелкий туман без воды и нагрева', 'Бизнес, средние и большие помещения, дом'],
                ['Через вентиляцию (HVAC)', 'Диффузор подключают к системе вентиляции', 'Отели, торговые центры, супермаркеты от 500 м²'],
                ['Ультразвуковой увлажнитель', 'Несколько капель масла добавляют в воду', 'Небольшая комната, без точной настройки'],
                ['Палочки', 'Аромат испаряется с палочек из флакона', 'Полка, ванная; площадь и интенсивность не настраиваются'],
            ])),
            ('p', 'Все диффузоры AROMALUX работают по принципу холодной диффузии, а Smart 500 подключается к вентиляции. '
                  'Масла AROMALUX сделаны для таких диффузоров: в увлажнитель или для палочек их не используют.'),
            ('h2', 'Шаг 3. Подберите модель по площади'),
            ('table', dict(cols=['Площадь', 'Модель', 'Где ставят'], rows=[
                ['30–40 м²', '[Smart Slim](diffuzory#smart-slim)', 'Небольшая комната, кабинет'],
                ['50–100 м²', '[Smart 100](diffuzory#smart-100)', 'Кафе, бутик, кабинет, дом'],
                ['200–250 м²', '[Pro 200](diffuzory#pro-200)', 'Зал кафе, салон, офис'],
                ['300–350 м²', '[Pro 300](diffuzory#pro-300)', 'Ресторан, шоурум, лобби'],
                ['500–1000 м²', '[Smart 500](diffuzory#smart-500)', 'Супермаркет, торговый центр, отель, через вентиляцию'],
                ['до 1000 м²', '[Pro Hotel](diffuzory#pro-hotel)', 'Лобби отеля, банкетный зал; тихий, до 42 дБ'],
                ['Автомобиль', '[Pro Drive](diffuzory#pro-drive)', 'Салон машины, для себя и в подарок'],
            ])),
            ('p', 'Площади указаны для одного диффузора. Фото, характеристики и сравнение всех моделей на странице '
                  '[Аромадиффузоры](diffuzory).'),
            ('h2', 'Шаг 4. Проверьте управление и обслуживание'),
            ('ul', [
                '**Управление.** Smart Slim настраивается с телефона и с пульта, Pro 200 через мобильное приложение, '
                'Pro 300 по Wi-Fi и Bluetooth. Удобно, когда график работы можно поменять, не подходя к диффузору.',
                '**Интенсивность и график.** Аромат включают на часы работы, а в клиниках и детских зонах держат низкую интенсивность.',
                '**Питание.** Smart 100 бывает от сети и на батарейках: удобно там, где неудобно тянуть провод.',
                '**Заправка.** Занимает пару минут. Клиентам с доставкой присылаем в Telegram видео, как настроить и заправить.',
                '**Гарантия.** На диффузоры AROMALUX 12 месяцев.',
            ]),
            ('h2', 'Шаг 5. Посчитайте масло и бюджет'),
            ('p', 'На помещение 100 м² уходит в среднем 50–100 г масла в месяц: точнее зависит от интенсивности и графика. '
                  'Флакона 200 г на такой зал хватает примерно на 2–4 месяца. Масла AROMALUX стоят от 150 000 сум за 100 г, '
                  'выбрать аромат можно в [каталоге ароматов](aromaty).'),
            ('p', 'Диффузоры AROMALUX от 550 000 сум, цена зависит от площади. Для больших объектов и вентиляции цену '
                  'считаем после осмотра. Для бизнеса и сетей рассчитаем и покупку, и [аренду](arenda): диффузор для кафе, '
                  'офиса или магазина стоит как 1–2 месяца аренды.'),
            ('h2', 'Частые ошибки при выборе'),
            ('ul', [
                'Один мощный диффузор на несколько комнат: рядом пахнет слишком сильно, в дальней комнате почти не пахнет.',
                'Максимальная интенсивность с первого дня. Начните с низкой и прибавляйте, пока аромат не станет заметным, но мягким.',
                'Диффузор рядом с местом, где спят дети. Ставьте его в общих зонах: холл, коридор, лобби, большой зал.',
                'Масло не для того устройства: масла для холодной диффузии не льют в увлажнитель.',
                'Попытка перебить ароматом сильный запах краски. Сначала проветрите, а остаток мягко перекроет аромат.',
                'Выбор аромата по описанию. Запах лучше проверить у себя в помещении по пробникам.',
            ]),
            ('tip', 'Напишите нам в Telegram площадь и тип помещения: подберём модель и аромат, дадим до 5 пробников по 1 г бесплатно. '
                    'По Ташкенту доставляем через Яндекс, в регионы Узбекистана через BTS.'),
        ],
        faq=[
            ('Какой диффузор нужен на 100 м²?',
             'Smart 100: он рассчитан на 50–100 м². Если зал вытянутый или разделён перегородками, лучше два небольших '
             'диффузора по зонам.'),
            ('Можно ли поставить один диффузор на весь офис?',
             'Если кабинеты разделены стенами и дверями, нет. Диффузоры ставят в общих зонах: ресепшн, коридор, '
             'переговорная. Для большого офиса можно подключить Smart 500 к вентиляции.'),
            ('Сколько стоит аромадиффузор в Ташкенте?',
             'Диффузоры AROMALUX от 550 000 сум, цена зависит от площади. Для средних и больших объектов цену обсуждаем, '
             'для объектов с вентиляцией сначала осматриваем помещение.'),
            ('Подойдут ли масла AROMALUX для увлажнителя?',
             'Нет. Масла AROMALUX сделаны для автоматических диффузоров холодной диффузии. Для ультразвуковых '
             'увлажнителей и палочек они не подходят.'),
        ],
        cta_h='Подберём диффузор под ваше помещение',
        cta='Подобрать диффузор',
        tg='Здравствуйте! Хочу подобрать аромадиффузор. Помещение и площадь: ',
    ),
    'uz': dict(
        title='Xona uchun aromadiffuzorni qanday tanlash | AROMALUX',
        desc='Aromadiffuzorni maydon, tur va xizmat koʻrsatish boʻyicha tanlash: 30–1000 m² uchun modellar, moy sarfi, '
             'koʻp uchraydigan xatolar va javoblar. AROMALUX maslahatlari.',
        crumb='Aromadiffuzorni qanday tanlash',
        h1='Xona uchun aromadiffuzorni qanday tanlash kerak',
        lead='Aromat bir tekis boʻlishi va bezovta qilmasligi uchun diffuzor maydon, xona turi va unga xizmat koʻrsatish '
             'qulayligiga qarab tanlanadi. Qadamma-qadam koʻrib chiqamiz: modellar jadvali, moy hisobi va yoʻl qoʻymaslik '
             'kerak boʻlgan xatolar.',
        short=[
            'Butun bino emas, aromat kerak boʻlgan zona maydonini hisoblang.',
            '100 m² gacha bitta ixcham diffuzor yetadi, 200–350 m² uchun Pro 200 yoki Pro 300 kerak, '
            '500–1000 m² uchun ventilyatsiya orqali Smart 500 yoki Pro Hotel.',
            'Biznes uchun sovuq diffuziya diffuzori mos: moy suvsiz va qizdirilmasdan purkaladi, '
            'intensivlik va ish jadvali sozlanadi.',
            '100 m² ga oyiga oʻrtacha 50–100 g moy ketadi.',
            'Sotib olishdan oldin aromatni namunalar bilan tekshiring: 5 tagacha bepul, har biri 1 g.',
        ],
        body=[
            ('h2', '1-qadam. Aromatlash kerak boʻlgan maydonni hisoblang'),
            ('p', 'Butun bino maydonini emas, mehmonlar boʻladigan zonani hisoblang: zal, resepshn, lobbi, savdo zali. '
                  'Ombor, oshxona va yordamchi xonalar odatda hisobga kirmaydi.'),
            ('p', 'Agar zonalar devor va eshiklar bilan ajratilgan boʻlsa, aromat ular orasida oʻzi tarqalmaydi. Butun xonaga '
                  'bitta kuchli diffuzor qoʻygandan koʻra, har bir zonaga kichik diffuzor qoʻygan maʼqul. Lobbi yoki savdo '
                  'markazidagi kabi baland shiftlar uchun maydoni zaxira bilan model oling yoki aromatni ventilyatsiyaga ulang.'),
            ('h2', '2-qadam. Diffuzor turini tanlang'),
            ('table', dict(cols=['Tur', 'Qanday ishlaydi', 'Kimga mos'], rows=[
                ['Sovuq diffuziya', 'Moy suvsiz va qizdirilmasdan mayda tumanga purkaladi', 'Biznes, oʻrta va katta xonalar, uy'],
                ['Ventilyatsiya orqali (HVAC)', 'Diffuzor ventilyatsiya tizimiga ulanadi', 'Mehmonxonalar, savdo markazlari, 500 m² dan supermarketlar'],
                ['Ultratovushli namlagich', 'Bir necha tomchi moy suvga qoʻshiladi', 'Kichik xona, aniq sozlashsiz'],
                ['Tayoqchalar', 'Aromat flakondagi tayoqchalardan bugʻlanadi', 'Javon, vannaxona; maydon va intensivlik sozlanmaydi'],
            ])),
            ('p', 'AROMALUX diffuzorlarining barchasi sovuq diffuziya asosida ishlaydi, Smart 500 esa ventilyatsiyaga ulanadi. '
                  'AROMALUX moylari aynan shunday diffuzorlar uchun yaratilgan: ular namlagichga yoki tayoqchalar uchun ishlatilmaydi.'),
            ('h2', '3-qadam. Maydonga qarab model tanlang'),
            ('table', dict(cols=['Maydon', 'Model', 'Qayerga qoʻyiladi'], rows=[
                ['30–40 m²', '[Smart Slim](diffuzory#smart-slim)', 'Kichik xona, kabinet'],
                ['50–100 m²', '[Smart 100](diffuzory#smart-100)', 'Kafe, butik, kabinet, uy'],
                ['200–250 m²', '[Pro 200](diffuzory#pro-200)', 'Kafe zali, salon, ofis'],
                ['300–350 m²', '[Pro 300](diffuzory#pro-300)', 'Restoran, shourum, lobbi'],
                ['500–1000 m²', '[Smart 500](diffuzory#smart-500)', 'Supermarket, savdo markazi, mehmonxona, ventilyatsiya orqali'],
                ['1000 m² gacha', '[Pro Hotel](diffuzory#pro-hotel)', 'Mehmonxona lobbisi, banket zali; ovozsiz, 42 dB gacha'],
                ['Avtomobil', '[Pro Drive](diffuzory#pro-drive)', 'Mashina saloni, oʻzingiz uchun va sovgʻaga'],
            ])),
            ('p', 'Maydonlar bitta diffuzor uchun koʻrsatilgan. Barcha modellarning rasmlari, xususiyatlari va solishtirish '
                  '[Aromadiffuzorlar](diffuzory) sahifasida.'),
            ('h2', '4-qadam. Boshqaruv va xizmat koʻrsatishni tekshiring'),
            ('ul', [
                '**Boshqaruv.** Smart Slim telefon va pult orqali, Pro 200 mobil ilova orqali, Pro 300 Wi-Fi va Bluetooth '
                'orqali sozlanadi. Ish jadvalini diffuzor yoniga bormasdan oʻzgartirish qulay.',
                '**Intensivlik va jadval.** Aromat ish soatlariga yoqiladi, klinikalar va bolalar zonalarida intensivlik past qilib qoʻyiladi.',
                '**Quvvat.** Smart 100 elektr tarmogʻidan yoki batareyada ishlaydi: sim tortish noqulay joylarda qulay.',
                '**Toʻldirish.** Bir-ikki daqiqa oladi. Yetkazib berish orqali olgan mijozlarga Telegramda sozlash va '
                'toʻldirish videosini yuboramiz.',
                '**Kafolat.** AROMALUX diffuzorlariga 12 oy.',
            ]),
            ('h2', '5-qadam. Moy va byudjetni hisoblang'),
            ('p', '100 m² xonaga oyiga oʻrtacha 50–100 g moy ketadi: aniq miqdor intensivlik va jadvalga bogʻliq. '
                  'Bunday zalga 200 g flakon taxminan 2–4 oyga yetadi. AROMALUX moylari 100 g uchun 150 000 soʻmdan, '
                  'aromatni [aromatlar katalogi](aromaty)dan tanlash mumkin.'),
            ('p', 'AROMALUX diffuzorlari 550 000 soʻmdan, narx maydonga bogʻliq. Katta obyektlar va ventilyatsiya uchun narxni '
                  'obyektni koʻrgandan keyin hisoblaymiz. Biznes va tarmoqlar uchun sotib olishni ham, [ijarani](arenda) ham '
                  'hisoblab beramiz: kafe, ofis yoki doʻkon uchun diffuzor 1–2 oylik ijara narxiga teng.'),
            ('h2', 'Tanlashda koʻp uchraydigan xatolar'),
            ('ul', [
                'Bir nechta xonaga bitta kuchli diffuzor: yaqinida juda kuchli hid, uzoqdagi xonada deyarli sezilmaydi.',
                'Birinchi kundan maksimal intensivlik. Pastdan boshlang va aromat sezilarli, lekin yumshoq boʻlguncha oshiring.',
                'Diffuzorni bolalar uxlaydigan joy yoniga qoʻyish. Uni umumiy zonalarga qoʻying: xoll, yoʻlak, lobbi, katta zal.',
                'Moy boshqa qurilma uchun: sovuq diffuziya moylari namlagichga quyilmaydi.',
                'Kuchli boʻyoq hidini aromat bilan bosishga urinish. Avval shamollating, qolgan hidni aromat yumshoq yopadi.',
                'Aromatni taʼrifiga qarab tanlash. Hidni oʻz xonangizda namunalar bilan tekshirgan maʼqul.',
            ]),
            ('tip', 'Telegramda xona maydoni va turini yozing: model va aromatni tanlaymiz, 5 tagacha 1 g li namunani bepul beramiz. '
                    'Toshkent boʻylab Yandex orqali, Oʻzbekiston viloyatlariga BTS orqali yetkazamiz.'),
        ],
        faq=[
            ('100 m² uchun qaysi diffuzor kerak?',
             'Smart 100: u 50–100 m² ga moʻljallangan. Agar zal choʻziq yoki toʻsiqlar bilan ajratilgan boʻlsa, '
             'zonalar boʻyicha ikkita kichik diffuzor qoʻygan maʼqul.'),
            ('Butun ofisga bitta diffuzor qoʻysa boʻladimi?',
             'Agar kabinetlar devor va eshiklar bilan ajratilgan boʻlsa, yoʻq. Diffuzorlar umumiy zonalarga qoʻyiladi: '
             'resepshn, yoʻlak, muzokaralar xonasi. Katta ofis uchun Smart 500 ni ventilyatsiyaga ulash mumkin.'),
            ('Toshkentda aromadiffuzor qancha turadi?',
             'AROMALUX diffuzorlari 550 000 soʻmdan, narx maydonga bogʻliq. Oʻrta va katta obyektlar uchun narxni '
             'kelishamiz, ventilyatsiyali obyektlarda avval xonani koʻramiz.'),
            ('AROMALUX moylari namlagich uchun mos keladimi?',
             'Yoʻq. AROMALUX moylari sovuq diffuziyali avtomatik diffuzorlar uchun yaratilgan. Ultratovushli '
             'namlagichlar va tayoqchalar uchun mos emas.'),
        ],
        cta_h='Xonangizga mos diffuzorni tanlaymiz',
        cta='Diffuzor tanlash',
        tg='Assalomu alaykum! Aromadiffuzor tanlamoqchiman. Xona va maydon: ',
    ),
}
