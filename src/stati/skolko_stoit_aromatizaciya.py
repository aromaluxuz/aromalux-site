"""Статья 2 из плана (src/stati/README.md): сколько стоит ароматизация помещения в Ташкенте.

Факты только из файлов сайта: content_ru.py (PACKAGES, PACKAGE_INCLUDES, PRICE_FROM, OIL_FROM, FAQ),
content_pages.py (ARENDA). Расчёт масла в месяц выведен из «от 150 000 сум за 100 г» и «50–100 г на 100 м² в месяц».
"""

ARTICLE = {
    'slug': 'skolko-stoit-aromatizaciya',
    'date': '2026-12-21',
    'keywords': {
        'ru': ['сколько стоит ароматизация помещения', 'ароматизация помещений цена', 'аромамаркетинг цена Ташкент',
               'стоимость ароматизации', 'цена аромадиффузора'],
        'uz': ['xonani aromatlash narxi', 'aromamarketing narxi Toshkent', 'aromadiffuzor narxi'],
    },
    'see': ['diffuzory', 'arenda', 'aromaty'],
    'ru': dict(
        title='Сколько стоит ароматизация помещения в Ташкенте | AROMALUX',
        desc='Из чего складывается цена ароматизации: диффузор от 550 000 сум, масло от 150 000 сум за 100 г, расход на '
             '100 м² в месяц, покупка или аренда. Пример расчёта.',
        crumb='Сколько стоит ароматизация',
        h1='Сколько стоит ароматизация помещения в Ташкенте',
        lead='Цена ароматизации складывается из двух частей: диффузора, который покупают один раз, и масла, которое '
             'расходуется каждый месяц. Разбираем, сколько стоит каждая часть, как прикинуть бюджет на месяц и когда '
             'выгоднее аренда.',
        short=[
            'Диффузоры AROMALUX от 550 000 сум, цена зависит от площади.',
            'Масло от 150 000 сум за 100 г, на помещение 100 м² уходит в среднем 50–100 г в месяц.',
            'В комплект входят диффузор, первое масло, подбор аромата и установка.',
            'Для объектов до 350 м² цену обсуждаем, от 500 м² и с вентиляцией считаем после осмотра.',
            'При покупке абонентской платы нет: дальше вы покупаете только масло.',
        ],
        body=[
            ('h2', 'Из чего складывается цена'),
            ('ul', [
                '**Диффузор.** Платите один раз, и он ваш. Модель подбирают по площади: от компактных на 30–40 м² '
                'до диффузоров на 1000 м², которые подключают к вентиляции.',
                '**Масло.** Это постоянная часть бюджета. Сколько его уходит, зависит от площади, интенсивности '
                'и графика работы диффузора.',
                '**Подбор аромата и установка.** Входят в комплект вместе с диффузором и первым маслом.',
                '**Осмотр объекта.** Нужен для больших площадей и подключения к вентиляции: без него точную цену не посчитать.',
            ]),
            ('h2', 'Цены по площади'),
            ('table', dict(cols=['Площадь', 'Модели', 'Цена'], rows=[
                ['до 100 м²', '[Smart 100](diffuzory#smart-100)', 'от 550 000 сум, зависит от площади'],
                ['до 350 м²', '[Pro 200](diffuzory#pro-200) или [Pro 300](diffuzory#pro-300)',
                 'по договорённости: зависит от количества диффузоров и масла'],
                ['от 500 м² и вентиляция', '[Smart 500](diffuzory#smart-500) или [Pro Hotel](diffuzory#pro-hotel)',
                 'после осмотра объекта'],
            ])),
            ('p', 'Кафе, бутик, кабинет или салон до 100 м² обычно закрывает один Smart 100. Ресторану, шоуруму, офису '
                  'или клинике до 350 м² нужен Pro 200 или Pro 300, иногда несколько диффузоров по зонам. Для отеля, '
                  'супермаркета, торгового центра или банкетного зала сначала смотрим объект, затем подбираем диффузоры. '
                  'Все модели и их площади на странице [Аромадиффузоры](diffuzory), пакеты с ценами на '
                  '[главной странице](home#ceny).'),
            ('h2', 'Сколько стоит масло в месяц'),
            ('p', 'Масла AROMALUX стоят от 150 000 сум за 100 г, цена зависит от категории аромата. На помещение 100 м² '
                  'в среднем уходит 50–100 г масла в месяц: при мягкой интенсивности и коротком графике ближе к 50 г, '
                  'при насыщенном аромате весь рабочий день ближе к 100 г.'),
            ('p', 'Получается ориентир: для зала 100 м² масло обойдётся от 75 000 до 150 000 сум в месяц, если брать '
                  'аромат по цене от 150 000 сум за 100 г. Ароматы другой категории стоят дороже. Выбрать аромат и '
                  'посмотреть флаконы 100 г и 200 г можно в [каталоге ароматов](aromaty).'),
            ('h2', 'Пример: бюджет для кафе на 100 м²'),
            ('table', dict(cols=['Что', 'Когда платите', 'Сколько'], rows=[
                ['Диффузор Smart 100 с первым маслом, подбором аромата и установкой', 'один раз', 'от 550 000 сум'],
                ['Масло', 'каждый месяц', 'от 75 000 до 150 000 сум'],
                ['Абонентская плата', 'нет', '0 сум'],
            ])),
            ('p', 'Это ориентир по минимальным ценам. Точную сумму считаем для вашего помещения: она зависит от модели, '
                  'аромата и того, сколько часов в день работает диффузор.'),
            ('h2', 'Покупка или аренда'),
            ('table', dict(cols=['', 'Покупка', 'Аренда'], rows=[
                ['Кому подходит', 'Кафе, салону, офису, магазину и дому', 'Отелям, ресторанам, торговым центрам и сетям'],
                ['Оплата', 'Один раз, без абонентской платы', 'Ежемесячно, по расчёту для вашего объекта'],
                ['Диффузор', 'Ваш', 'Наш, на время договора'],
                ['Цена', 'От 550 000 сум, зависит от площади', 'Считаем по площади, количеству диффузоров, маслу и сроку'],
            ])),
            ('p', 'Диффузор для кафе, офиса или магазина стоит как 1–2 месяца аренды, поэтому небольшим объектам обычно '
                  'выгоднее купить. Для больших объектов и сетей считаем оба варианта на год вперёд, выбираете вы. '
                  'Подробнее на странице [Аренда диффузоров](arenda).'),
            ('h2', 'Как получить точную цену'),
            ('p', 'Напишите нам, и мы посчитаем ароматизацию для вашего объекта. Для расчёта пригодится:'),
            ('ol', [
                'Тип объекта и город.',
                'Площадь залов и зон: лобби, зал, коридоры, санузлы.',
                'Есть ли вентиляция.',
                'Сколько точек, если у вас сеть.',
                'Какой аромат нравится, или образец аромата.',
            ]),
            ('p', 'Работаем по договору, мы плательщики НДС: выставляем счёт-фактуру с НДС, оплата перечислением.'),
            ('tip', 'Перед покупкой можно проверить аромат: дадим до 5 пробников бесплатно. По Ташкенту доставляем через '
                    'Яндекс, в регионы Узбекистана через BTS, точки работают в Ташкенте и Самарканде.'),
        ],
        faq=[
            ('Сколько стоит ароматизация кафе на 100 м²?',
             'Диффузор Smart 100 от 550 000 сум, в комплект входят первое масло, подбор аромата и установка. Дальше '
             'только масло: на 100 м² уходит 50–100 г в месяц, масло от 150 000 сум за 100 г.'),
            ('Есть ли абонентская плата?',
             'При покупке нет: вы платите за диффузор один раз, дальше покупаете только масло. При аренде оплата '
             'ежемесячная, по расчёту для вашего объекта.'),
            ('Сколько стоит аренда аромадиффузора?',
             'Цену аренды считаем для каждого объекта: она зависит от площади, количества диффузоров, масла и срока. '
             'Вместе с арендой пришлём расчёт покупки, чтобы вы сравнили.'),
            ('Можно ли оплатить по договору с НДС?',
             'Да. Работаем по договору, мы плательщики НДС: счёт-фактура с НДС, оплата перечислением. Реквизиты и '
             'коммерческое предложение отправим по запросу.'),
        ],
        cta_h='Посчитаем ароматизацию для вашего объекта',
        cta='Получить расчёт',
        tg='Здравствуйте! Хочу узнать стоимость ароматизации. Объект, город и площадь: ',
    ),
    'uz': dict(
        title='Toshkentda xonani aromatlash qancha turadi | AROMALUX',
        desc='Aromatlash narxi nimadan iborat: diffuzor 550 000 soʻmdan, moy 100 g uchun 150 000 soʻmdan, 100 m² ga '
             'oylik sarf, sotib olish yoki ijara. Hisob-kitob namunasi.',
        crumb='Aromatlash qancha turadi',
        h1='Toshkentda xonani aromatlash qancha turadi',
        lead='Aromatlash narxi ikki qismdan iborat: bir marta sotib olinadigan diffuzor va har oy sarflanadigan moy. '
             'Har bir qism qancha turishini, oylik byudjetni qanday chamalashni va ijara qachon foydaliroq ekanini '
             'koʻrib chiqamiz.',
        short=[
            'AROMALUX diffuzorlari 550 000 soʻmdan, narx maydonga bogʻliq.',
            'Moy 100 g uchun 150 000 soʻmdan, 100 m² xonaga oyiga oʻrtacha 50–100 g ketadi.',
            'Toʻplamga diffuzor, birinchi moy, aromat tanlash va oʻrnatish kiradi.',
            '350 m² gacha obyektlar uchun narxni kelishamiz, 500 m² dan va ventilyatsiyali obyektlarda koʻrikdan keyin hisoblaymiz.',
            'Sotib olganda abonent toʻlovi yoʻq: keyin faqat moy sotib olasiz.',
        ],
        body=[
            ('h2', 'Narx nimadan iborat'),
            ('ul', [
                '**Diffuzor.** Bir marta toʻlaysiz va u sizniki. Model maydonga qarab tanlanadi: 30–40 m² uchun ixcham '
                'modellardan ventilyatsiyaga ulanadigan 1000 m² li diffuzorlargacha.',
                '**Moy.** Bu byudjetning doimiy qismi. Qancha ketishi maydon, intensivlik va diffuzorning ish jadvaliga bogʻliq.',
                '**Aromat tanlash va oʻrnatish.** Diffuzor va birinchi moy bilan birga toʻplamga kiradi.',
                '**Obyektni koʻrish.** Katta maydonlar va ventilyatsiyaga ulash uchun kerak: busiz aniq narxni hisoblab boʻlmaydi.',
            ]),
            ('h2', 'Maydon boʻyicha narxlar'),
            ('table', dict(cols=['Maydon', 'Modellar', 'Narx'], rows=[
                ['100 m² gacha', '[Smart 100](diffuzory#smart-100)', '550 000 soʻmdan, maydonga bogʻliq'],
                ['350 m² gacha', '[Pro 200](diffuzory#pro-200) yoki [Pro 300](diffuzory#pro-300)',
                 'kelishuv asosida: diffuzor va moy soniga bogʻliq'],
                ['500 m² dan va ventilyatsiya', '[Smart 500](diffuzory#smart-500) yoki [Pro Hotel](diffuzory#pro-hotel)',
                 'obyektni koʻrgandan keyin'],
            ])),
            ('p', '100 m² gacha kafe, butik, kabinet yoki salonga odatda bitta Smart 100 yetadi. 350 m² gacha restoran, '
                  'shourum, ofis yoki klinikaga Pro 200 yoki Pro 300 kerak, baʼzan zonalar boʻyicha bir nechta diffuzor. '
                  'Mehmonxona, supermarket, savdo markazi yoki banket zali uchun avval obyektni koʻramiz, keyin '
                  'diffuzorlarni tanlaymiz. Barcha modellar va ularning maydonlari [Aromadiffuzorlar](diffuzory) '
                  'sahifasida, narxli paketlar [bosh sahifada](home#ceny).'),
            ('h2', 'Oyiga moy qancha turadi'),
            ('p', 'AROMALUX moylari 100 g uchun 150 000 soʻmdan, narx aromat toifasiga bogʻliq. 100 m² xonaga oyiga '
                  'oʻrtacha 50–100 g moy ketadi: yumshoq intensivlik va qisqa jadvalda 50 g ga yaqin, butun ish kuni '
                  'toʻyingan aromatda 100 g ga yaqin.'),
            ('p', 'Taxminiy hisob: 100 m² zal uchun moy oyiga 75 000 dan 150 000 soʻmgacha tushadi, agar aromat 100 g '
                  'uchun 150 000 soʻmdan boʻlsa. Boshqa toifadagi aromatlar qimmatroq. Aromatni tanlash va 100 g hamda '
                  '200 g flakonlarni koʻrish uchun [aromatlar katalogi](aromaty)ga oʻting.'),
            ('h2', 'Namuna: 100 m² kafe uchun byudjet'),
            ('table', dict(cols=['Nima', 'Qachon toʻlaysiz', 'Qancha'], rows=[
                ['Birinchi moy, aromat tanlash va oʻrnatish bilan Smart 100 diffuzori', 'bir marta', '550 000 soʻmdan'],
                ['Moy', 'har oy', '75 000 dan 150 000 soʻmgacha'],
                ['Abonent toʻlovi', 'yoʻq', '0 soʻm'],
            ])),
            ('p', 'Bu eng past narxlar boʻyicha taxminiy hisob. Aniq summani xonangiz uchun hisoblaymiz: u model, aromat '
                  'va diffuzor kuniga necha soat ishlashiga bogʻliq.'),
            ('h2', 'Sotib olish yoki ijara'),
            ('table', dict(cols=['', 'Sotib olish', 'Ijara'], rows=[
                ['Kimga mos', 'Kafe, salon, ofis, doʻkon va uy', 'Mehmonxonalar, restoranlar, savdo markazlari va tarmoqlar'],
                ['Toʻlov', 'Bir marta, abonent toʻlovisiz', 'Har oy, obyektingiz uchun hisob boʻyicha'],
                ['Diffuzor', 'Sizniki', 'Bizniki, shartnoma muddatiga'],
                ['Narx', '550 000 soʻmdan, maydonga bogʻliq', 'Maydon, diffuzorlar soni, moy va muddat boʻyicha hisoblaymiz'],
            ])),
            ('p', 'Kafe, ofis yoki doʻkon uchun diffuzor 1–2 oylik ijara narxiga teng, shuning uchun kichik obyektlarga '
                  'odatda sotib olish foydaliroq. Katta obyektlar va tarmoqlar uchun ikkala variantni bir yil oldinga '
                  'hisoblaymiz, siz tanlaysiz. Batafsil [Diffuzorlar ijarasi](arenda) sahifasida.'),
            ('h2', 'Aniq narxni qanday bilish mumkin'),
            ('p', 'Bizga yozing, obyektingiz uchun aromatlashni hisoblab beramiz. Hisob uchun kerak boʻladi:'),
            ('ol', [
                'Obyekt turi va shahar.',
                'Zallar va zonalar maydoni: lobbi, zal, yoʻlaklar, hojatxonalar.',
                'Ventilyatsiya bormi.',
                'Tarmoq boʻlsa, nechta nuqta.',
                'Qaysi aromat yoqadi yoki aromat namunasi.',
            ]),
            ('p', 'Shartnoma asosida ishlaymiz, biz QQS toʻlovchisimiz: QQS bilan hisob-faktura beramiz, toʻlov pul oʻtkazish orqali.'),
            ('tip', 'Sotib olishdan oldin aromatni sinab koʻrish mumkin: 5 tagacha namunani bepul beramiz. Toshkent boʻylab '
                    'Yandex orqali, Oʻzbekiston viloyatlariga BTS orqali yetkazamiz, doʻkonlarimiz Toshkent va Samarqandda.'),
        ],
        faq=[
            ('100 m² kafeni aromatlash qancha turadi?',
             'Smart 100 diffuzori 550 000 soʻmdan, toʻplamga birinchi moy, aromat tanlash va oʻrnatish kiradi. Keyin '
             'faqat moy: 100 m² ga oyiga 50–100 g ketadi, moy 100 g uchun 150 000 soʻmdan.'),
            ('Abonent toʻlovi bormi?',
             'Sotib olganda yoʻq: diffuzor uchun bir marta toʻlaysiz, keyin faqat moy sotib olasiz. Ijarada toʻlov har oy, '
             'obyektingiz uchun hisob boʻyicha.'),
            ('Aromadiffuzor ijarasi qancha turadi?',
             'Ijara narxini har bir obyekt uchun hisoblaymiz: u maydon, diffuzorlar soni, moy va muddatga bogʻliq. '
             'Ijara bilan birga sotib olish hisobini ham yuboramiz, solishtirasiz.'),
            ('Shartnoma va QQS bilan toʻlash mumkinmi?',
             'Ha. Shartnoma asosida ishlaymiz, biz QQS toʻlovchisimiz: QQS bilan hisob-faktura, toʻlov pul oʻtkazish '
             'orqali. Rekvizitlar va tijorat taklifini soʻrov boʻyicha yuboramiz.'),
        ],
        cta_h='Obyektingiz uchun aromatlashni hisoblaymiz',
        cta='Hisob olish',
        tg='Assalomu alaykum! Aromatlash narxini bilmoqchiman. Obyekt, shahar va maydon: ',
    ),
}
