# New pages of aromalux.uz (09.12.2026, SEO by search intent): diffusers catalog, rental, home and car,
# six industry pages under /biznes/<slug>/, plus shorter titles and descriptions for the existing pages.
# Facts only from content_ru.py, content_biznes_ru.py, content_aromas.py and the owner's decisions
# (online/02-sait-obrazec-i-struktura.md, 20.11.2026): no prices per model, no rental prices on the site,
# rental for commercial objects and chains is calculated individually together with the purchase.
# Uzbek texts are written in the current Latin (oʻ gʻ with U+02BB); build.py converts the Uzbek pages to the new
# Latin (Ö Ğ Ş Ç, law ZRU-1184) when UZ_NEW_LATIN is on.

# ---------- meta of the existing pages (titles up to 60 characters, descriptions up to 160) ----------
META = {
    'ru': dict(
        home=('Ароматизация помещений в Ташкенте: диффузоры | AROMALUX',
              'Ароматизация помещений для бизнеса и дома: диффузоры AROMALUX от 550 000 сум, подбор аромата, '
              'до 5 пробников по 1 г бесплатно, гарантия 12 месяцев.'),
        biznes=('Аромамаркетинг для бизнеса: ароматы по отраслям | AROMALUX',
                'Какие ароматы используют отели, кафе, салоны, офисы, клиники и магазины, что это даёт по данным '
                'исследований и какой диффузор AROMALUX выбрать.'),
        aromaty=('Аромамасло для диффузора в Ташкенте: 19 видов | AROMALUX',
                 'Аромамасла для диффузора в Ташкенте: 19 ароматов для бизнеса и дома, флаконы 100 и 200 г. Ноты, расход, '
                 'пробники бесплатно, доставка по Узбекистану.'),
        samarkand=('Ароматизация помещений в Самарканде | AROMALUX',
                   'AROMALUX в Самарканде: ул. Рудаки, 103 (Fosfor, 2-й этаж), ежедневно 9:00–22:00. Диффузоры от '
                   '550 000 сум, масла от 150 000 сум, до 5 пробников бесплатно.'),
    ),
    'uz': dict(
        home=('Xonalarni aromatlash Toshkentda: diffuzorlar | AROMALUX',
              'Biznes va uy uchun xonalarni aromatlash: AROMALUX diffuzorlari 550 000 soʻmdan, aromat tanlash, '
              '5 tagacha bepul namuna, 12 oy kafolat, Oʻzbekiston boʻylab yetkazish.'),
        biznes=('Biznes uchun aromamarketing: sohalar aromatlari | AROMALUX',
                'Mehmonxona, kafe, salon, ofis, klinika va doʻkonlar qaysi aromatlardan foydalanadi, tadqiqotlarga '
                'koʻra bu nima beradi va qaysi AROMALUX diffuzorini tanlash kerak.'),
        aromaty=('Toshkentda diffuzor uchun aromamoy: 19 tur | AROMALUX',
                 'Toshkentda diffuzor uchun aromamoylar: biznes va uy uchun 19 aromat, 100 va 200 g flakon. Notalar, sarf, '
                 'bepul namunalar, Oʻzbekiston boʻylab yetkazish.'),
        samarkand=('Samarqandda xonalarni aromatlash | AROMALUX',
                   'Samarqanddagi AROMALUX: Rudakiy koʻchasi, 103 (Fosfor, 2-qavat), har kuni 9:00–22:00. '
                   'Diffuzorlar 550 000 soʻmdan, moylar 150 000 soʻmdan, 5 tagacha bepul namuna.'),
    ),
}
HOME_EYEBROW = {'ru': 'Ароматизация помещений в Ташкенте', 'uz': 'Toshkentda xonalarni aromatlash'}
AROMATY_H1 = {'ru': 'Аромамасла для диффузора в Ташкенте', 'uz': 'Toshkentda diffuzor uchun aromamoylar'}

NAV = {
    'ru': [('biznes', 'Для бизнеса'), ('diffuzory', 'Диффузоры'), ('aromaty', 'Ароматы'), ('dom', 'Для дома и авто'),
           ('#ceny', 'Цены'), ('#kontakty', 'Контакты')],
    'uz': [('biznes', 'Biznes uchun'), ('diffuzory', 'Diffuzorlar'), ('aromaty', 'Aromatlar'), ('dom', 'Uy va avto uchun'),
           ('#ceny', 'Narxlar'), ('#kontakty', 'Kontaktlar')],
}

# ---------- /diffuzory/ ----------
DIFFUZORY = {
    'ru': dict(
        title='Аромадиффузоры для помещений в Ташкенте | AROMALUX',
        desc='Аромадиффузоры AROMALUX на 30–1000 м² и для авто: холодная диффузия, подключение к вентиляции, гарантия '
             '12 месяцев. От 550 000 сум, доставка по Узбекистану.',
        crumb='Диффузоры', eyebrow='Диффузоры AROMALUX', h1='Аромадиффузоры для помещений',
        lead='Семь моделей: от Smart Slim на 30–40 м² до Smart 500, который через вентиляцию ароматизирует до 1000 м², '
             'и Pro Drive для машины. Масло распыляется в мелкий туман без нагрева. Диффузоры от 550 000 сум, гарантия '
             '12 месяцев, доставка по Узбекистану.',
        table_h='Сравнение моделей',
        rows={  # model id -> (where, features)
            'smart-slim': ('небольшая комната, кабинет', 'управление с телефона и с пульта; чёрный и серебристый'),
            'smart-100': ('кафе, бутик, кабинет, дом', 'от сети или на батарейках; белый и чёрный'),
            'pro-200': ('зал кафе, салон, офис', 'управление с телефона через приложение; на стену или на стол; белый и чёрный'),
            'pro-300': ('ресторан, шоурум, лобби', 'флакон 450 мл; Wi-Fi и Bluetooth'),
            'smart-500': ('супермаркет, ТРЦ, отель', 'бак 800 мл; подключается к вентиляции (HVAC)'),
            'pro-hotel': ('лобби отеля, банкетный зал', 'бак 800 мл; тихий, до 42 дБ; напольный'),
            'pro-drive': ('салон автомобиля', 'для себя и в подарок; масла AROMALUX'),
        },
        cards_h='Модели и фото',
        choose_h='Как выбрать диффузор',
        choose=[
            ('По площади', 'Считайте площадь зала, где будет звучать аромат, а не всего здания. На большой зал ставим '
                           'несколько диффузоров или подключаем Smart 500 к вентиляции.'),
            ('По месту', 'Pro 200 вешается на стену или ставится на стол, Pro Hotel стоит на полу, Smart 500 '
                         'подключается к вентиляции.'),
            ('По управлению', 'Smart Slim управляется с телефона и с пульта, Pro 200 с телефона через приложение, Pro 300 по Wi-Fi и Bluetooth. '
                              'Интенсивность и график работы настроим при установке.'),
            ('По тишине', 'Для лобби, спа и банкетных залов есть тихий Pro Hotel: до 42 дБ.'),
        ],
        prices_h='Цены',
        rent='Для бизнеса и сетей рассчитаем покупку или аренду, выбираете вы.',
        faq=[
            ('Сколько стоит аромадиффузор?',
             'Диффузоры AROMALUX от 550 000 сум, цена зависит от площади помещения. Для средних и больших объектов цена '
             'зависит от количества диффузоров и масла, а для объектов с вентиляцией считаем после осмотра.'),
            ('Чем диффузор отличается от увлажнителя воздуха?',
             'Диффузор холодной диффузии распыляет масло в мелкий туман без нагрева. Масла AROMALUX сделаны для таких '
             'диффузоров, для ультразвуковых увлажнителей и палочек они не подходят.'),
            ('Можно ли управлять диффузором с телефона?',
             'Да. Smart Slim управляется с телефона и с пульта, Pro 200 с телефона через мобильное приложение, Pro 300 по Wi-Fi и Bluetooth. '
             'Интенсивность и график работы настроим при установке.'),
            ('Есть ли диффузор на батарейках?',
             'Да, Smart 100 бывает в двух вариантах: от сети и на батарейках. Версию на батарейках можно поставить там, где неудобно тянуть провод.'),
            ('Как подключить аромат к вентиляции?',
             'Smart 500 подключается к системе вентиляции (HVAC) и ароматизирует до 1000 м². Сначала осматриваем объект '
             'и вентиляцию, затем подбираем диффузоры и настраиваем интенсивность на месте.'),
            ('Какая гарантия и кто заправляет диффузор?',
             'Гарантия на диффузоры AROMALUX 12 месяцев. Заправить диффузор просто, это занимает пару минут. Тем, кто '
             'получает диффузор с доставкой, присылаем в Telegram видео: как настроить и как заправить.'),
        ],
        tg='Здравствуйте! Хочу подобрать аромадиффузор. Помещение и площадь: ',
    ),
    'uz': dict(
        title='Xonalar uchun aromadiffuzorlar Toshkentda | AROMALUX',
        desc='30–1000 m² xonalar va avtomobil uchun AROMALUX aromadiffuzorlari: sovuq diffuziya, ventilyatsiyaga ulash, '
             '12 oy kafolat, 550 000 soʻmdan.',
        crumb='Diffuzorlar', eyebrow='AROMALUX diffuzorlari', h1='Xonalar uchun aromadiffuzorlar',
        lead='Yettita model: 30–40 m² uchun ixcham Smart Slim dan ventilyatsiya orqali 1000 m² gacha aromatlaydigan Smart 500 '
             'gacha, mashina uchun esa Pro Drive. Moy qizdirilmasdan mayda tumanga purkaladi. Diffuzorlar 550 000 soʻmdan, '
             '12 oy kafolat, Oʻzbekiston boʻylab yetkazib beramiz.',
        table_h='Modellarni solishtirish',
        rows={
            'smart-slim': ('kichik xona, kabinet', 'telefon va pult orqali boshqarish; qora va kumushrang'),
            'smart-100': ('kafe, butik, kabinet, uy', 'elektr tarmogʻidan yoki batareyada; oq va qora'),
            'pro-200': ('kafe zali, salon, ofis', 'telefondan ilova orqali boshqarish; devorga yoki stolga; oq va qora'),
            'pro-300': ('restoran, shourum, lobbi', 'flakon 450 ml; Wi-Fi va Bluetooth'),
            'smart-500': ('supermarket, savdo markazi, mehmonxona', 'bak 800 ml; ventilyatsiyaga (HVAC) ulanadi'),
            'pro-hotel': ('mehmonxona lobbisi, banket zali', 'bak 800 ml; ovozsiz, 42 dB gacha; polga qoʻyiladi'),
            'pro-drive': ('avtomobil saloni', 'oʻzingiz uchun va sovgʻaga; AROMALUX moylari'),
        },
        cards_h='Modellar va suratlar',
        choose_h='Diffuzorni qanday tanlash kerak',
        choose=[
            ('Maydon boʻyicha', 'Butun binoning emas, aromat taraladigan zalning maydonini hisoblang. Katta zalga bir nechta '
                                'diffuzor qoʻyamiz yoki Smart 500 ni ventilyatsiyaga ulaymiz.'),
            ('Joy boʻyicha', 'Pro 200 devorga osiladi yoki stolga qoʻyiladi, Pro Hotel polda turadi, Smart 500 ventilyatsiyaga '
                             'ulanadi.'),
            ('Boshqaruv boʻyicha', 'Smart Slim telefon va pult orqali, Pro 200 telefondan ilova orqali, Pro 300 Wi-Fi va Bluetooth orqali boshqariladi. '
                                   'Intensivlik va ish jadvalini oʻrnatishda sozlaymiz.'),
            ('Shovqin boʻyicha', 'Lobbi, spa va banket zallari uchun ovozsiz Pro Hotel bor: 42 dB gacha.'),
        ],
        prices_h='Narxlar',
        rent='Biznes va tarmoqlar uchun sotib olish yoki ijarani hisoblab beramiz, tanlov sizda.',
        faq=[
            ('Aromadiffuzor qancha turadi?',
             'AROMALUX diffuzorlari 550 000 soʻmdan, narx xona maydoniga bogʻliq. Oʻrta va katta obyektlar uchun narx '
             'diffuzorlar soni va moyga bogʻliq, ventilyatsiyali obyektlar uchun esa koʻrikdan keyin hisoblaymiz.'),
            ('Diffuzor havo namlagichdan nimasi bilan farq qiladi?',
             'Sovuq diffuziya diffuzori moyni qizdirmasdan mayda tumanga purkaydi. AROMALUX moylari shunday diffuzorlar uchun '
             'yaratilgan, ultratovushli namlagichlar va tayoqchalar uchun mos emas.'),
            ('Diffuzorni telefondan boshqarish mumkinmi?',
             'Ha. Smart Slim telefon va pult orqali, Pro 200 telefondan mobil ilova orqali, Pro 300 Wi-Fi va Bluetooth orqali boshqariladi. '
             'Intensivlik va ish jadvalini oʻrnatishda sozlaymiz.'),
            ('Batareyali diffuzor bormi?',
             'Ha, Smart 100 ikki xil boʻladi: elektr tarmogʻidan va batareyada ishlaydigan. Batareyali variantini sim tortish noqulay boʻlgan joyga qoʻyish mumkin.'),
            ('Aromatni ventilyatsiyaga qanday ulash mumkin?',
             'Smart 500 ventilyatsiya tizimiga (HVAC) ulanadi va 1000 m² gacha aromatlaydi. Avval obyekt va ventilyatsiyani '
             'koʻramiz, keyin diffuzorlarni tanlaymiz va intensivlikni joyida sozlaymiz.'),
            ('Kafolat qancha va diffuzorni kim toʻldiradi?',
             'AROMALUX diffuzorlariga 12 oy kafolat. Diffuzorni toʻldirish oson, bir-ikki daqiqa vaqt oladi. Diffuzorni '
             'yetkazib berish orqali olganlarga Telegramda video yuboramiz: qanday sozlash va qanday toʻldirish.'),
        ],
        tg='Assalomu alaykum! Aromadiffuzor tanlamoqchiman. Xona va maydoni: ',
    ),
}

# ---------- /arenda/ (owner 20.11.2026: rental for commercial objects and chains, price individually; 25.12.2026: from 450 000 sum per month per point) ----------
ARENDA = {
    'ru': dict(
        title='Аренда аромадиффузора для бизнеса в Ташкенте | AROMALUX',
        desc='Аренда или покупка аромадиффузора для отеля, ресторана, магазина или сети: посчитаем оба варианта на год '
             'вперёд. Договор, НДС, установка и настройка.',
        crumb='Аренда', eyebrow='Аренда диффузоров', h1='Аренда аромадиффузора для бизнеса',
        lead='Для коммерческих объектов и сетей считаем два варианта: аренду и покупку. Покажем, сколько будет стоить '
             'ароматизация в месяц, сравним оба варианта на год вперёд, а выбираете вы.',
        compare_h='Покупка или аренда',
        cols=('', 'Покупка', 'Аренда'),
        compare=[
            ('Кому подходит', 'кафе, салону, офису, магазину и дому', 'отелям, ресторанам, торговым центрам и сетям'),
            ('Оплата', 'один раз, без абонентской платы', 'ежемесячно, по расчёту для вашего объекта'),
            ('Диффузор', 'ваш', 'наш, на время договора'),
            ('Цена', 'от 550 000 сум, зависит от площади', 'считаем для объекта: площадь, количество диффузоров, масло, срок'),
            ('Договор и НДС', 'да', 'да'),
        ],
        compare_note='Диффузор для кафе, офиса или магазина стоит как 1–2 месяца аренды, поэтому небольшим объектам обычно '
                     'выгоднее купить.',
        calc_h='Что нужно для расчёта',
        calc=['Тип объекта и город', 'Площадь залов и зон: лобби, зал, коридоры, санузлы', 'Есть ли вентиляция',
              'Сколько точек, если у вас сеть', 'Какой аромат нравится или образец аромата'],
        steps_h='Как проходит работа',
        steps=['Заявка и осмотр объекта', 'Расчёт аренды и покупки на год вперёд', 'Пробники и выбор аромата',
               'Договор, установка и настройка'],
        test='Хотите проверить диффузор у себя на объекте? Напишите нам: подберём вариант под ваш проект.',
        faq=[
            ('Сколько стоит аренда аромадиффузора?',
             'Аренда от 450 000 сум в месяц за одну точку. '
             'Цену аренды считаем для каждого объекта: она зависит от площади, количества диффузоров, масла и срока. '
             'Вместе с арендой пришлём расчёт покупки, чтобы вы сравнили.'),
            ('Что выгоднее: купить или арендовать?',
             'Диффузор для кафе, офиса или магазина стоит как 1–2 месяца аренды, а после покупки он ваш, без абонентской '
             'платы. Для больших объектов и сетей сравним оба варианта на год вперёд, выбираете вы.'),
            ('Можно ли арендовать диффузор для дома?',
             'Аренду считаем для бизнеса и сетей. Для дома проще купить: Smart Slim на 30–40 м² или Smart 100 на 50–100 м².'),
            ('Вы работаете по договору?',
             'Да. Работаем по договору, мы плательщики НДС: счёт-фактура с НДС, оплата перечислением. Реквизиты и '
             'коммерческое предложение отправим по запросу.'),
            ('В каких городах вы работаете?',
             'Наши точки в Ташкенте и Самарканде, объекты в этих городах осматриваем на месте. Если вы в другом городе, '
             'напишите нам: обсудим, как сделать расчёт.'),
        ],
        cta='Получить расчёт',
        tg='Здравствуйте! Хочу расчёт аренды и покупки диффузоров. Объект, город и площадь: ',
    ),
    'uz': dict(
        title='Biznes uchun aromadiffuzor ijarasi Toshkentda | AROMALUX',
        desc='Mehmonxona, restoran, doʻkon yoki tarmoq uchun aromadiffuzor ijarasi yoki sotib olish: ikkala variantni bir yilga '
             'hisoblaymiz. Shartnoma, QQS, oʻrnatish.',
        crumb='Ijara', eyebrow='Diffuzorlar ijarasi', h1='Biznes uchun aromadiffuzor ijarasi',
        lead='Tijorat obyektlari va tarmoqlar uchun ikki variantni hisoblaymiz: ijara va sotib olish. Aromatlash oyiga '
             'qanchaga tushishini koʻrsatamiz, ikkala variantni bir yil oldinga solishtiramiz, tanlov esa sizda.',
        compare_h='Sotib olish yoki ijara',
        cols=('', 'Sotib olish', 'Ijara'),
        compare=[
            ('Kimga mos', 'kafe, salon, ofis, doʻkon va uy uchun', 'mehmonxona, restoran, savdo markazlari va tarmoqlar uchun'),
            ('Toʻlov', 'bir marta, abonent toʻlovisiz', 'har oy, obyektingiz uchun hisob-kitob boʻyicha'),
            ('Diffuzor', 'sizniki', 'bizniki, shartnoma muddatiga'),
            ('Narx', '550 000 soʻmdan, maydonga bogʻliq', 'obyekt uchun hisoblaymiz: maydon, diffuzorlar soni, moy, muddat'),
            ('Shartnoma va QQS', 'ha', 'ha'),
        ],
        compare_note='Kafe, ofis yoki doʻkon uchun diffuzor 1–2 oylik ijara narxida, shuning uchun kichik obyektlarga odatda '
                     'sotib olish foydaliroq.',
        calc_h='Hisob-kitob uchun nima kerak',
        calc=['Obyekt turi va shahar', 'Zal va zonalar maydoni: lobbi, zal, yoʻlaklar, sanuzellar', 'Ventilyatsiya bormi',
              'Tarmoq boʻlsa, nechta nuqta', 'Qaysi aromat yoqadi yoki aromat namunasi'],
        steps_h='Ish qanday boradi',
        steps=['Ariza va obyekt koʻrigi', 'Bir yilga ijara va sotib olish hisob-kitobi', 'Namunalar va aromat tanlash',
               'Shartnoma, oʻrnatish va sozlash'],
        test='Diffuzorni oʻz obyektingizda sinab koʻrmoqchimisiz? Bizga yozing: loyihangizga mos variantni tanlaymiz.',
        faq=[
            ('Aromadiffuzor ijarasi qancha turadi?',
             'Ijara bitta nuqta uchun oyiga 450 000 soʻmdan. '
             'Ijara narxini har bir obyekt uchun hisoblaymiz: u maydon, diffuzorlar soni, moy va muddatga bogʻliq. '
             'Solishtirishingiz uchun ijara bilan birga sotib olish hisob-kitobini ham yuboramiz.'),
            ('Qaysi biri foydaliroq: sotib olishmi yoki ijarami?',
             'Kafe, ofis yoki doʻkon uchun diffuzor 1–2 oylik ijara narxida, sotib olgandan keyin esa u sizniki, abonent '
             'toʻlovisiz. Katta obyektlar va tarmoqlar uchun ikkala variantni bir yil oldinga solishtiramiz, tanlov sizda.'),
            ('Uy uchun diffuzorni ijaraga olsa boʻladimi?',
             'Ijarani biznes va tarmoqlar uchun hisoblaymiz. Uy uchun sotib olish osonroq: 30–40 m² ga Smart Slim yoki '
             '50–100 m² ga Smart 100.'),
            ('Shartnoma asosida ishlaysizmi?',
             'Ha. Shartnoma asosida ishlaymiz, biz QQS toʻlovchisimiz: QQSli hisob-faktura, pul oʻtkazish yoʻli bilan toʻlov. '
             'Rekvizitlar va tijorat taklifini soʻrov boʻyicha yuboramiz.'),
            ('Qaysi shaharlarda ishlaysiz?',
             'Nuqtalarimiz Toshkent va Samarqandda, bu shaharlardagi obyektlarni joyida koʻramiz. Boshqa shahardan boʻlsangiz, '
             'bizga yozing: hisob-kitobni qanday qilishni kelishamiz.'),
        ],
        cta='Hisob-kitob olish',
        tg='Assalomu alaykum! Diffuzorlar ijarasi va sotib olish hisob-kitobi kerak. Obyekt, shahar va maydon: ',
    ),
}

# ---------- /dlya-doma-i-avto/ ----------
DOM = {
    'ru': dict(
        title='Ароматизатор для дома и машины в Ташкенте | AROMALUX',
        desc='Ароматизаторы AROMALUX для дома и машины: Smart Slim, Smart 100, Pro 200 и Pro Drive. Масла от '
             '150 000 сум, подарочные наборы, доставка по Узбекистану.',
        crumb='Для дома и авто', eyebrow='Для дома и авто', h1='Ароматизатор для дома и машины',
        lead='Аромадиффузор AROMALUX: автоматический ароматизатор, с которым дома пахнет, как в хорошем отеле. Для квартиры обычно хватает Smart 100, для небольшой '
             'комнаты есть Smart Slim, для машины Pro Drive. Масла AROMALUX в фирменных флаконах 100 и 200 г.',
        home_h='Ароматизаторы для дома и квартиры', home_models=['smart-slim', 'smart-100', 'pro-200'],
        where_h='Где поставить диффузор дома',
        where=[('Прихожая', 'аромат встречает вас и гостей'), ('Гостиная и коридор', 'аромат расходится по квартире'),
               ('Не у кровати', 'и не рядом с местом, где спят дети'),
               ('Настройка', 'интенсивность и время работы настраиваются, у Smart Slim с телефона')],
        aromas_h='Ароматы для дома', home_aromas=['Dubai Chocolate', 'Vanilla Cake', 'Bakery', 'Miami', 'Green Bamboo', 'Vanilla Noir'],
        car_h='Ароматизатор для машины',
        car='Диффузор Pro Drive ставится в салон автомобиля и работает на маслах AROMALUX. Его берут для себя и в подарок. '
            'Для машины подойдут Imperator Noir и U.Leather с запахом кожи и дерева, как в салоне новой машины.',
        car_models=['pro-drive'], car_aromas=['Imperator Noir', 'U.Leather'],
        gift_h='В подарок',
        gift='Подарочные наборы собираем под заказ: для близких, партнёров, сотрудников и к праздникам. Напишите, кому и '
             'к какому поводу, подберём аромат.',
        faq=[
            ('Чем аромадиффузор отличается от обычного ароматизатора для дома?',
             'Диффузор распыляет аромамасло сам, по графику, и интенсивность можно настроить. Палочки пахнут постоянно, а '
             'спрей нужно распылять каждый раз вручную.'),
            ('Какой ароматизатор выбрать для машины?',
             'Для машины у нас есть диффузор Pro Drive. Он работает на маслах AROMALUX, поэтому аромат можно сменить: '
             'например, Imperator Noir или U.Leather с запахом кожи и дерева.'),
            ('Какой диффузор выбрать для квартиры?',
             'Для квартиры обычно хватает Smart 100 на 50–100 м². Для небольшой комнаты есть Smart Slim на 30–40 м², им '
             'можно управлять с телефона и с пульта. В большой гостиной или в доме подойдёт Pro 200.'),
            ('Это безопасно для детей?',
             'Не ставьте диффузор рядом с местом, где спят дети, и держите низкую интенсивность. За всё время работы жалоб '
             'на аллергию к нам не поступало.'),
            ('Подходит ли масло для увлажнителя или диффузора с палочками?',
             'Нет. Масла AROMALUX сделаны для автоматических диффузоров холодной диффузии. Для ультразвуковых увлажнителей '
             'и палочек они не подходят.'),
            ('Сколько стоит масло и на сколько его хватает?',
             'Масла AROMALUX от 150 000 сум за 100 г, цена зависит от категории аромата. На 100 м² в среднем уходит '
             '50–100 г в месяц, точнее зависит от интенсивности и графика работы.'),
            ('Как получить диффузор, если я не в Ташкенте?',
             'По Ташкенту доставляем через Яндекс, в регионы Узбекистана через BTS. Видео о том, как настроить и заправить '
             'диффузор, пришлём в Telegram.'),
        ],
        tg='Здравствуйте! Хочу диффузор для дома. Площадь комнаты или квартиры: ',
        tg_car='Здравствуйте! Хочу диффузор Pro Drive для машины. Сколько он стоит?',
        tg_gift='Здравствуйте! Хочу подарочный набор AROMALUX. Кому и к какому поводу: ',
    ),
    'uz': dict(
        title='Uy va mashina uchun aromatizator Toshkentda | AROMALUX',
        desc='Uy va mashina uchun AROMALUX aromatizatorlari: Smart Slim, Smart 100, Pro 200 va Pro Drive. Moylar '
             '150 000 soʻmdan, sovgʻa toʻplamlari.',
        crumb='Uy va avto uchun', eyebrow='Uy va avto uchun', h1='Uy va mashina uchun aromatizator',
        lead='AROMALUX aromadiffuzori avtomatik aromatizator: u bilan uyingizda yaxshi mehmonxonadagidek yoqimli hid boʻladi. Kvartiraga odatda Smart 100 yetadi, '
             'kichik xona uchun Smart Slim, mashina uchun Pro Drive bor. AROMALUX moylari 100 va 200 g li brendli flakonlarda.',
        home_h='Uy va kvartira uchun aromatizatorlar', home_models=['smart-slim', 'smart-100', 'pro-200'],
        where_h='Uyda diffuzorni qayerga qoʻyish kerak',
        where=[('Dahliz', 'aromat sizni va mehmonlarni kutib oladi'), ('Mehmonlar xonasi va yoʻlak', 'aromat kvartira boʻylab tarqaladi'),
               ('Karavot yonida emas', 'va bolalar uxlaydigan joy yonida ham emas'),
               ('Sozlash', 'intensivlik va ish vaqti sozlanadi, Smart Slim da telefondan')],
        aromas_h='Uy uchun aromatlar', home_aromas=['Dubai Chocolate', 'Vanilla Cake', 'Bakery', 'Miami', 'Green Bamboo', 'Vanilla Noir'],
        car_h='Mashina uchun aromatizator',
        car='Pro Drive diffuzori avtomobil saloniga qoʻyiladi va AROMALUX moylarida ishlaydi. Uni oʻzi uchun ham, sovgʻaga ham olishadi. '
            'Mashina uchun Imperator Noir va yangi mashina salonidagidek charm va yogʻoch hidli U.Leather mos keladi.',
        car_models=['pro-drive'], car_aromas=['Imperator Noir', 'U.Leather'],
        gift_h='Sovgʻaga',
        gift='Sovgʻa toʻplamlarini buyurtma asosida yigʻamiz: yaqinlar, hamkorlar, xodimlar uchun va bayramlarga. Kimga va '
             'qaysi munosabat bilan ekanini yozing, aromat tanlab beramiz.',
        faq=[
            ('Aromadiffuzor uy uchun oddiy aromatizatordan nimasi bilan farq qiladi?',
             'Diffuzor aromamoyni jadval boʻyicha oʻzi purkaydi, intensivligini sozlash mumkin. Tayoqchalar doim hid taratadi, '
             'spreyni esa har safar qoʻlda sepish kerak.'),
            ('Mashina uchun qaysi aromatizatorni tanlash kerak?',
             'Mashina uchun bizda Pro Drive diffuzori bor. U AROMALUX moylarida ishlaydi, shuning uchun aromatni almashtirish '
             'mumkin: masalan, Imperator Noir yoki charm va yogʻoch hidli U.Leather.'),
            ('Kvartira uchun qaysi diffuzorni tanlash kerak?',
             'Kvartiraga odatda 50–100 m² uchun Smart 100 yetadi. Kichik xona uchun 30–40 m² ga Smart Slim bor, uni telefon '
             'va pult orqali boshqarish mumkin. Katta mehmonlar xonasi yoki hovli uyga Pro 200 mos keladi.'),
            ('Bolalar uchun xavfsizmi?',
             'Diffuzorni bolalar uxlaydigan joy yoniga qoʻymang va intensivlikni past tuting. Ishlagan butun vaqtimiz davomida '
             'bizga allergiya boʻyicha shikoyat kelmagan.'),
            ('Moy namlagich yoki tayoqchali diffuzorga mos keladimi?',
             'Yoʻq. AROMALUX moylari sovuq diffuziyali avtomatik diffuzorlar uchun yaratilgan. Ultratovushli namlagichlar va '
             'tayoqchalar uchun ular mos emas.'),
            ('Moy qancha turadi va qanchaga yetadi?',
             'AROMALUX moylari 100 g uchun 150 000 soʻmdan, narx aromat toifasiga bogʻliq. 100 m² ga oyiga oʻrtacha 50–100 g '
             'ketadi, aniqrogʻi intensivlik va ish jadvaliga bogʻliq.'),
            ('Toshkentda boʻlmasam, diffuzorni qanday olaman?',
             'Toshkent boʻylab Yandex orqali, Oʻzbekiston viloyatlariga BTS orqali yetkazib beramiz. Diffuzorni qanday sozlash va '
             'toʻldirish haqidagi videoni Telegramda yuboramiz.'),
        ],
        tg='Assalomu alaykum! Uy uchun diffuzor kerak. Xona yoki kvartira maydoni: ',
        tg_car='Assalomu alaykum! Mashina uchun Pro Drive diffuzori kerak. U qancha turadi?',
        tg_gift='Assalomu alaykum! AROMALUX sovgʻa toʻplami kerak. Kimga va qaysi munosabat bilan: ',
    ),
}

# ---------- industry pages /biznes/<slug>/ (slug = anchor id on /biznes/) ----------
# zones: (zone, task, aromas, diffusers). objects: photos from content_ru.OBJECTS. review: post id in content_ru.REVIEWS.
IND_ORDER = ['oteli', 'kafe', 'salony', 'ofisy', 'kliniki', 'magaziny']
IND = {
    'ru': {
        'oteli': dict(
            title='Ароматизация отеля в Ташкенте: аромат лобби | AROMALUX',
            desc='Фирменный аромат для лобби, коридоров и банкетного зала: Smart 500 через вентиляцию до 1000 м², тихий '
                 'Pro Hotel, ароматы белого чая и амбры. Договор и НДС.',
            h1='Ароматизация отелей',
            lead='Фирменный аромат отеля гость ждёт в лобби и коридорах, а не в номерах. В лобби ставим Smart 500 через '
                 'вентиляцию или тихий Pro Hotel, в коридорах Pro 200 и Pro 300, а интенсивность настраиваем на месте.',
            zones=[('Лобби и ресепшн', 'первое впечатление, фирменный аромат', ['White Tea', 'Harmoniya'], 'Smart 500 через вентиляцию или Pro Hotel'),
                   ('Коридоры и лифтовые холлы', 'тот же аромат, только мягче', ['White Tea', 'Pleasant Amber'], 'Pro 200 или Pro 300'),
                   ('Ресторан и бар', 'лёгкий аромат, который не спорит с блюдами', ['White Tea'], 'Pro 200'),
                   ('Банкетный зал', 'ощущение праздника', ['Harmoniya', 'Pleasant Amber', 'Arabian Rose'], 'Pro Hotel')],
            faq=[('Можно ли подключить аромат к вентиляции отеля?',
                  'Да. Smart 500 подключается к системе вентиляции (HVAC) и ароматизирует до 1000 м². В вентиляции легко '
                  'перестараться, поэтому сначала осматриваем объект, а интенсивность настраиваем на месте.'),
                 ('Какой аромат выбрать для лобби?',
                  'В мировой практике отели выбирают белый чай, бергамот, белые цветы, сандал и мускус. У нас это White Tea, '
                  'Harmoniya, Pleasant Amber и A.Wood. Дадим до 5 пробников по 1 г, чтобы вы оценили их в лобби.'),
                 ('Можно ли сделать свой аромат для отеля?',
                  'Да, эксклюзивный аромат рассматриваем по индивидуальному заказу. Есть образец, который вам нравится? '
                  'Передайте его нам: если такой аромат у нас есть, сразу предоставим, если нет, закажем пробники под ваш проект.'),
                 ('Вы работаете по договору с НДС?',
                  'Да. Работаем по договору, мы плательщики НДС: счёт-фактура с НДС, оплата перечислением. Для отелей и сетей '
                  'считаем покупку или аренду, выбираете вы.')],
            clients=['Hotel Marwa', 'Resort House'], review=63, objects=[]),
        'kafe': dict(
            title='Ароматизация кафе и ресторанов в Ташкенте | AROMALUX',
            desc='Аромат кофе и выпечки у входа и витрины, лёгкий аромат в зале. Диффузоры Smart 100 и Pro 200 от 550 000 '
                 'сум, до 5 пробников по 1 г бесплатно, установка.',
            h1='Ароматизация кафе и ресторанов',
            lead='В кафе аромат работает у входа, витрины и кассы: кофе, ваниль и выпечка будят аппетит и зовут зайти. В зале '
                 'нужен лёгкий аромат, чтобы не спорить с блюдами. Для кафе до 100 м² хватает Smart 100, для зала побольше Pro 200.',
            zones=[('Вход и витрина', 'зовёт с улицы, будит аппетит', ['Café Nebe', 'Bakery', 'Dubai Chocolate'], 'Smart 100'),
                   ('Касса и десерты', 'сладкие ноты рядом с витриной', ['Bakery', 'Vanilla Cake'], 'Smart 100'),
                   ('Зал', 'лёгкий непищевой аромат', ['White Tea'], 'Pro 200, в ресторане Pro 300')],
            faq=[('Подойдёт ли аромат для кофейни?',
                  'Да. Есть аромат кофе Café Nebe: он пахнет как настоящий свежий кофе и перекрывает многие посторонние запахи.'),
                 ('Зачем аромат кондитерской, если там и так пахнет выпечкой?',
                  'Выпечка пахнет не всегда и не так сильно, как хотелось бы. Кондитерский аромат у входа и витрины будит у '
                  'гостя аппетит, а вместе с ним и желание купить.'),
                 ('Не будет ли аромат спорить с запахом еды?',
                  'Сладкие «пищевые» ноты ставим у входа, витрины и кассы, а в зале держим лёгкий непищевой аромат, например '
                  'White Tea. Интенсивность настраиваем под площадь и поток гостей.'),
                 ('Какой диффузор нужен для кафе?',
                  'Для кафе до 100 м² хватает Smart 100, от 550 000 сум. Для зала 200–250 м² подойдёт Pro 200, для ресторана '
                  '300–350 м² Pro 300.')],
            clients=['EVOS', 'Safia', 'Mix Burger', 'Taksim', "Ko'hna Chig'atoy, семейный ресторан"], review=None,
            objects=['obj-restoran']),
        'salony': dict(
            title='Ароматизация салона красоты и спа | AROMALUX',
            desc='Аромат для ресепшна, зоны ожидания и кабинетов: успокаивает гостя и мягко перекрывает остаток запаха краски. '
                 'Smart 100 и Pro 200, пробники бесплатно.',
            h1='Ароматизация салона красоты и спа',
            lead='В салоне аромат успокаивает гостя перед процедурой и даёт ощущение чистоты и заботы. Фирменный аромат ставим '
                 'на ресепшне и в зоне ожидания, в кабинетах и спа делаем его мягче. Для небольшого салона хватает Smart 100.',
            zones=[('Ресепшн и зона ожидания', 'фирменный аромат, спокойствие перед процедурой', ['Harmoniya', 'White Tea'], 'Smart 100 или Pro 200'),
                   ('Зал мастеров', 'мягко перекрыть остаток запаха краски и лака после проветривания', ['White Tea', 'Harmoniya'], 'Pro 200'),
                   ('Массаж и спа', 'тише и спокойнее', ['Green Bamboo', 'White Tea'], 'Smart 100')],
            faq=[('Можно ли перебить ароматом запах краски?',
                  'Сильный запах краски мы не советуем перебивать ароматом: голова может заболеть от скрытого запаха краски. '
                  'Сначала проветрите, чтобы основной запах ушёл, а остаток уже мягко перекроет аромат.'),
                 ('Какой аромат выбрать для салона красоты?',
                  'В мировой практике салоны выбирают лаванду, нероли, жасмин, белый чай и лёгкий цитрус. У нас это Harmoniya, '
                  'White Tea и Green Bamboo для спа. Дадим до 5 пробников по 1 г бесплатно.'),
                 ('Можно ли включать аромат вместе с музыкой?',
                  'Можно, но без перегрузки: спокойный аромат со спокойной музыкой. Громкая музыка вместе с сильным ароматом '
                  'утомляет, а не радует.'),
                 ('Сколько стоит диффузор для салона?',
                  'Диффузоры от 550 000 сум, цена зависит от площади. Для салона до 100 м² обычно хватает Smart 100.')],
            clients=[], review=None, objects=[]),
        'ofisy': dict(
            title='Ароматизация офиса и банка в Ташкенте | AROMALUX',
            desc='Бодрящий аромат в рабочих зонах и аромат доверия на ресепшене. Pro 200, Pro 300 и Smart 500 для open space, '
                 'договор, счёт-фактура с НДС.',
            h1='Ароматизация офиса и банка',
            lead='В офисе аромат поддерживает тонус сотрудников, а клиенту на ресепшене даёт ощущение порядка и надёжности. '
                 'В рабочих зонах ставим бодрящие ароматы на низкой интенсивности, тяжёлые восточные оставляем для лаунжа и VIP-зоны.',
            zones=[('Ресепшн и переговорные', 'доверие, ресепшн запоминается', ['A.Wood', 'White Tea'], 'Pro 200'),
                   ('Рабочие зоны и open space', 'бодрость при низкой интенсивности', ['Gold 007', 'Green Bamboo'], 'Pro 300 или Smart 500'),
                   ('Операционный зал банка', 'спокойствие и чистота', ['White Tea', 'Green Bamboo'], 'Pro 300'),
                   ('Лаунж и VIP-зона', 'статус и тепло', ['Dubai', 'Arabian Rose'], 'Pro 200')],
            faq=[('Не будет ли аромат мешать сотрудникам?',
                  'В рабочих зонах держим низкую интенсивность и бодрящие ароматы, а график работы диффузора настраиваем под '
                  'рабочий день. Навязчивый запах раздражает, поэтому аромат должен быть фоном.'),
                 ('Какой аромат выбрать для офиса?',
                  'В мировой практике офисы выбирают лимон, розмарин, мяту, белый чай и кедр. У нас это Gold 007, Green Bamboo, '
                  'White Tea и A.Wood для ресепшна.'),
                 ('Вы работаете с юрлицами и банками?',
                  'Да. Работаем по договору, мы плательщики НДС: счёт-фактура с НДС, оплата перечислением. Реквизиты и '
                  'коммерческое предложение отправим по запросу.'),
                 ('Как ароматизировать большой open space?',
                  'Ставим несколько диффузоров Pro 300 или подключаем Smart 500 к вентиляции: он ароматизирует до 1000 м². '
                  'Для больших офисов сначала осматриваем помещение.')],
            clients=['Узнацбанк (NBU)', 'Asakabank', 'Faktura.uz', 'B.A Holding'], review=None, objects=['obj-zal']),
        'kliniki': dict(
            title='Ароматизация клиники и стоматологии | AROMALUX',
            desc='Лёгкий аромат в зоне ожидания снижает тревогу пациентов и перекрывает «больничный» запах. Мягкие ароматы, '
                 'низкая интенсивность, Smart 100 и Pro 200.',
            h1='Ароматизация клиники и стоматологии',
            lead='В клинике аромат успокаивает пациента ещё в зоне ожидания и перекрывает «больничный» запах. Здесь подходят '
                 'только лёгкие, мягкие ароматы на низкой интенсивности, без сладких и тяжёлых восточных нот.',
            zones=[('Зона ожидания', 'снизить тревогу перед приёмом', ['Harmoniya', 'Gold 007'], 'Smart 100 или Pro 200'),
                   ('Ресепшн и коридоры', 'перекрыть «больничный» запах', ['White Tea'], 'Pro 200'),
                   ('Кабинеты', 'только лёгкий аромат на низкой интенсивности', ['White Tea'], 'Smart 100')],
            faq=[('Это безопасно для пациентов? Не будет аллергии?',
                  'Диффузор ставим в общих зонах: холлы, коридоры, зона ожидания. В клиниках интенсивность держим низкой. За '
                  'всё время работы жалоб на аллергию к нам не поступало.'),
                 ('Какие ароматы не подходят клинике?',
                  'Сладкие и тяжёлые восточные. Тяжёлый восточный аромат в клинике работает против бизнеса, поэтому выбираем '
                  'лёгкие цитрусовые, цветочные и чайные ноты.'),
                 ('Поможет ли аромат в ветеринарной клинике?',
                  'Да. Для ветклиники BIBINOR мы сами приехали и установили подходящий диффузор: клиенты клиники не выносят '
                  'неприятного запаха.'),
                 ('Сколько стоит ароматизация клиники?',
                  'Диффузоры от 550 000 сум, цена зависит от площади. Для клиники с несколькими зонами посчитаем количество '
                  'диффузоров и масло.')],
            clients=['Dr. Shirin Atakhan, стоматология'], review=43, objects=[]),
        'magaziny': dict(
            title='Ароматизатор для магазина и ТРЦ в Ташкенте | AROMALUX',
            desc='Ароматизаторы для магазина, супермаркета и ТРЦ: аромат через вентиляцию и отдельно у отделов. Smart 500 '
                 'до 1000 м², Pro 300, осмотр объекта.',
            h1='Ароматизация магазина, супермаркета и ТРЦ',
            lead='В магазине приятный аромат поднимает настроение, и покупатели дольше ходят по залу. Небольшому магазину хватает одного ароматизатора у входа. Большой зал '
                 'ароматизируем через вентиляцию Smart 500, у отделов ставим отдельные диффузоры с «тематическим» ароматом. '
                 'Для больших объектов сначала осматриваем помещение.',
            zones=[('Торговый зал и атриум', 'настроение и больше времени в магазине', ['Harmoniya', 'Miami'], 'Smart 500 через вентиляцию'),
                   ('Вход, фрукты и овощи', 'свежесть с первых шагов', ['Miami'], 'Pro 300'),
                   ('Пекарня и кофейный отдел', 'тематический аромат зовёт к отделу', ['Bakery', 'Café Nebe'], 'Smart 100 или Pro 200'),
                   ('Небольшой магазин', 'аромат у входа в торговый зал', [], 'Pro 200')],
            faq=[('Какой ароматизатор поставить в небольшой магазин?',
                  'Обычно хватает одного диффузора Pro 200 у входа в торговый зал, он рассчитан на площадь до 250 м². '
                  'Интенсивность и время работы настраиваются под часы магазина.'),
                 ('Как ароматизировать супермаркет или ТРЦ?',
                  'Большие залы ароматизируем через вентиляцию: Smart 500 подключается к системе HVAC и работает до 1000 м². '
                  'У отделов ставим отдельные диффузоры. Сначала осматриваем объект, затем подбираем диффузоры.'),
                 ('Можно ли поставить разные ароматы в разных отделах?',
                  'Да. У пекарни Bakery, у кофейного отдела Café Nebe, у входа и фруктов свежий Miami. Чтобы ароматы не '
                  'смешивались, зоны и интенсивность настраиваем на месте.'),
                 ('Сколько стоит ароматизация большого магазина?',
                  'Цену называем после осмотра: она зависит от количества диффузоров и масла, для больших объёмов особые условия. '
                  'Для сетей посчитаем покупку и аренду на год вперёд.'),
                 ('Где уже стоят ваши диффузоры?',
                  'Например, в магазине бытовой техники Pro 200 стоит у входа в торговый зал, а в детском магазине мягкий '
                  'аромат на весь этаж.')],
            clients=['MAFF, ламинат и паркет'], review=None, objects=['obj-tehnika', 'obj-detskij']),
    },
    'uz': {
        'oteli': dict(
            title='Mehmonxonani aromatlash Toshkentda: lobbi aromati | AROMALUX',
            desc='Lobbi, yoʻlaklar va banket zali uchun firma aromati: ventilyatsiya orqali 1000 m² gacha Smart 500, ovozsiz '
                 'Pro Hotel, oq choy va amber aromatlari. Shartnoma va QQS.',
            h1='Mehmonxonalarni aromatlash',
            lead='Mehmon mehmonxonaning firma aromatini xonalarda emas, lobbi va yoʻlaklarda kutadi. Lobbiga ventilyatsiya '
                 'orqali Smart 500 yoki ovozsiz Pro Hotel, yoʻlaklarga Pro 200 va Pro 300 qoʻyamiz, intensivlikni esa joyida sozlaymiz.',
            zones=[('Lobbi va resepshn', 'birinchi taassurot, firma aromati', ['White Tea', 'Harmoniya'], 'ventilyatsiya orqali Smart 500 yoki Pro Hotel'),
                   ('Yoʻlaklar va lift xollari', 'oʻsha aromat, faqat yumshoqroq', ['White Tea', 'Pleasant Amber'], 'Pro 200 yoki Pro 300'),
                   ('Restoran va bar', 'taomlar bilan bahslashmaydigan yengil aromat', ['White Tea'], 'Pro 200'),
                   ('Banket zali', 'bayram hissi', ['Harmoniya', 'Pleasant Amber', 'Arabian Rose'], 'Pro Hotel')],
            faq=[('Aromatni mehmonxona ventilyatsiyasiga ulash mumkinmi?',
                  'Ha. Smart 500 ventilyatsiya tizimiga (HVAC) ulanadi va 1000 m² gacha aromatlaydi. Ventilyatsiyada oshirib '
                  'yuborish oson, shuning uchun avval obyektni koʻramiz, intensivlikni esa joyida sozlaymiz.'),
                 ('Lobbi uchun qaysi aromatni tanlash kerak?',
                  'Jahon amaliyotida mehmonxonalar oq choy, bergamot, oq gullar, sandal va mushkni tanlaydi. Bizda bular White Tea, '
                  'Harmoniya, Pleasant Amber va A.Wood. Lobbida baholab koʻrishingiz uchun 5 tagacha 1 g li namuna beramiz.'),
                 ('Mehmonxona uchun oʻz aromatini yaratish mumkinmi?',
                  'Ha, eksklyuziv aromatni individual buyurtma asosida koʻrib chiqamiz. Sizga yoqqan namuna bormi? Bizga bering: '
                  'bunday aromat bizda boʻlsa, darhol taqdim etamiz, boʻlmasa, loyihangiz uchun namunalar buyurtma qilamiz.'),
                 ('QQS bilan shartnoma asosida ishlaysizmi?',
                  'Ha. Shartnoma asosida ishlaymiz, biz QQS toʻlovchisimiz: QQSli hisob-faktura, pul oʻtkazish yoʻli bilan toʻlov. '
                  'Mehmonxona va tarmoqlar uchun sotib olish yoki ijarani hisoblaymiz, tanlov sizda.')],
            clients=['Hotel Marwa', 'Resort House'], review=63, objects=[]),
        'kafe': dict(
            title='Kafe va restoranlarni aromatlash Toshkentda | AROMALUX',
            desc='Kirish va vitrina yonida qahva va pishiriq aromati, zalda yengil aromat. Smart 100 va Pro 200 diffuzorlari '
                 '550 000 soʻmdan, 5 tagacha 1 g li bepul namuna, oʻrnatish.',
            h1='Kafe va restoranlarni aromatlash',
            lead='Kafeda aromat kirish, vitrina va kassa yonida ishlaydi: qahva, vanil va pishiriq ishtahani uygʻotadi va ichkariga '
                 'chorlaydi. Zalda taomlar bilan bahslashmasligi uchun yengil aromat kerak. 100 m² gacha kafega Smart 100, '
                 'kattaroq zalga Pro 200 yetadi.',
            zones=[('Kirish va vitrina', 'koʻchadan chorlaydi, ishtahani uygʻotadi', ['Café Nebe', 'Bakery', 'Dubai Chocolate'], 'Smart 100'),
                   ('Kassa va desertlar', 'vitrina yonida shirin notalar', ['Bakery', 'Vanilla Cake'], 'Smart 100'),
                   ('Zal', 'taomga oʻxshamaydigan yengil aromat', ['White Tea'], 'Pro 200, restoranda Pro 300')],
            faq=[('Qahvaxona uchun aromat mos keladimi?',
                  'Ha. Café Nebe qahva aromati bor: u haqiqiy yangi qahvadek hid beradi va koʻplab begona hidlarni bosadi.'),
                 ('Qandolatxonada baribir pishiriq hidi bor, aromat nima uchun kerak?',
                  'Pishiriq har doim ham va istalgandek kuchli hid bermaydi. Kirish va vitrina yonidagi qandolat aromati mehmonning '
                  'ishtahasini, u bilan birga esa sotib olish istagini uygʻotadi.'),
                 ('Aromat taom hidi bilan bahslashmaydimi?',
                  'Shirin «taomli» notalarni kirish, vitrina va kassa yoniga qoʻyamiz, zalda esa yengil aromat, masalan White Tea. '
                  'Intensivlikni maydon va mehmonlar oqimiga qarab sozlaymiz.'),
                 ('Kafe uchun qaysi diffuzor kerak?',
                  '100 m² gacha kafega 550 000 soʻmdan Smart 100 yetadi. 200–250 m² zalga Pro 200, 300–350 m² restoranga Pro 300 '
                  'mos keladi.')],
            clients=['EVOS', 'Safia', 'Mix Burger', 'Taksim', "Ko'hna Chig'atoy, oilaviy restoran"], review=None,
            objects=['obj-restoran']),
        'salony': dict(
            title='Goʻzallik saloni va spa uchun aromat | AROMALUX',
            desc='Resepshn, kutish zonasi va kabinetlar uchun aromat: mehmonni tinchlantiradi va qolgan boʻyoq hidini yumshatadi. '
                 'Smart 100 va Pro 200, bepul namunalar.',
            h1='Goʻzallik saloni va spani aromatlash',
            lead='Salonda aromat mehmonni muolaja oldidan tinchlantiradi va tozalik hamda gʻamxoʻrlik hissini beradi. Firma '
                 'aromatini resepshn va kutish zonasiga qoʻyamiz, kabinetlar va spada yumshoqroq qilamiz. Kichik salonga Smart 100 yetadi.',
            zones=[('Resepshn va kutish zonasi', 'firma aromati, muolaja oldidan xotirjamlik', ['Harmoniya', 'White Tea'], 'Smart 100 yoki Pro 200'),
                   ('Ustalar zali', 'shamollatilgach, qolgan boʻyoq va lak hidini yumshatish', ['White Tea', 'Harmoniya'], 'Pro 200'),
                   ('Massaj va spa', 'sokinroq va xotirjamroq', ['Green Bamboo', 'White Tea'], 'Smart 100')],
            faq=[('Boʻyoq hidini aromat bilan bosish mumkinmi?',
                  'Kuchli boʻyoq hidini aromat bilan bosishni maslahat bermaymiz: yashirin boʻyoq hididan bosh ogʻrishi mumkin. '
                  'Avval asosiy hid ketishi uchun shamollating, qolganini aromat yumshoq bosadi.'),
                 ('Goʻzallik saloni uchun qaysi aromatni tanlash kerak?',
                  'Jahon amaliyotida salonlar lavanda, neroli, yasmin, oq choy va yengil sitrusni tanlaydi. Bizda bular Harmoniya, '
                  'White Tea va spa uchun Green Bamboo. 5 tagacha 1 g li namunani bepul beramiz.'),
                 ('Aromatni musiqa bilan birga yoqsa boʻladimi?',
                  'Boʻladi, lekin haddan oshirmasdan: xotirjam musiqa bilan xotirjam aromat. Baland musiqa va kuchli aromat birga '
                  'quvontirmaydi, charchatadi.'),
                 ('Salon uchun diffuzor qancha turadi?',
                  'Diffuzorlar 550 000 soʻmdan, narx maydonga bogʻliq. 100 m² gacha salonga odatda Smart 100 yetadi.')],
            clients=[], review=None, objects=[]),
        'ofisy': dict(
            title='Ofis va bankni aromatlash Toshkentda | AROMALUX',
            desc='Ish zonalarida tetiklashtiruvchi aromat, resepshnda ishonch aromati. Open space uchun Pro 200, Pro 300 va '
                 'Smart 500, shartnoma, QQSli hisob-faktura.',
            h1='Ofis va bankni aromatlash',
            lead='Ofisda aromat xodimlarning tetikligini saqlaydi, resepshndagi mijozga esa tartib va ishonch hissini beradi. '
                 'Ish zonalariga past intensivlikda tetiklashtiruvchi aromatlar qoʻyamiz, ogʻir sharqona aromatlarni lounge va '
                 'VIP zonaga qoldiramiz.',
            zones=[('Resepshn va muzokara xonalari', 'ishonch, resepshn esda qoladi', ['A.Wood', 'White Tea'], 'Pro 200'),
                   ('Ish zonalari va open space', 'past intensivlikda tetiklik', ['Gold 007', 'Green Bamboo'], 'Pro 300 yoki Smart 500'),
                   ('Bankning operatsion zali', 'xotirjamlik va tozalik', ['White Tea', 'Green Bamboo'], 'Pro 300'),
                   ('Lounge va VIP zona', 'maqom va iliqlik', ['Dubai', 'Arabian Rose'], 'Pro 200')],
            faq=[('Aromat xodimlarga xalaqit bermaydimi?',
                  'Ish zonalarida intensivlikni past va aromatlarni tetiklashtiruvchi qilib ushlaymiz, diffuzor jadvalini ish kuniga '
                  'moslaymiz. Surbet hid jonga tegadi, shuning uchun aromat fon boʻlishi kerak.'),
                 ('Ofis uchun qaysi aromatni tanlash kerak?',
                  'Jahon amaliyotida ofislar limon, rozmarin, yalpiz, oq choy va kedrni tanlaydi. Bizda bular Gold 007, Green Bamboo, '
                  'White Tea va resepshn uchun A.Wood.'),
                 ('Yuridik shaxslar va banklar bilan ishlaysizmi?',
                  'Ha. Shartnoma asosida ishlaymiz, biz QQS toʻlovchisimiz: QQSli hisob-faktura, pul oʻtkazish yoʻli bilan toʻlov. '
                  'Rekvizitlar va tijorat taklifini soʻrov boʻyicha yuboramiz.'),
                 ('Katta open space ni qanday aromatlash mumkin?',
                  'Bir nechta Pro 300 diffuzorini qoʻyamiz yoki Smart 500 ni ventilyatsiyaga ulaymiz: u 1000 m² gacha aromatlaydi. '
                  'Katta ofislarda avval xonani koʻramiz.')],
            clients=['Milliy bank (NBU)', 'Asakabank', 'Faktura.uz', 'B.A Holding'], review=None, objects=['obj-zal']),
        'kliniki': dict(
            title='Klinika va stomatologiyani aromatlash | AROMALUX',
            desc='Kutish zonasidagi yengil aromat bemorlar xavotirini kamaytiradi va «kasalxona» hidini bosadi. Yumshoq aromatlar, '
                 'past intensivlik, Smart 100 va Pro 200.',
            h1='Klinika va stomatologiyani aromatlash',
            lead='Klinikada aromat bemorni kutish zonasidayoq tinchlantiradi va «kasalxona» hidini bosadi. Bu yerda faqat yengil, '
                 'yumshoq, past intensivlikdagi aromatlar mos keladi, shirin va ogʻir sharqona notalarsiz.',
            zones=[('Kutish zonasi', 'qabul oldidan xavotirni kamaytirish', ['Harmoniya', 'Gold 007'], 'Smart 100 yoki Pro 200'),
                   ('Resepshn va yoʻlaklar', '«kasalxona» hidini bosish', ['White Tea'], 'Pro 200'),
                   ('Kabinetlar', 'faqat past intensivlikdagi yengil aromat', ['White Tea'], 'Smart 100')],
            faq=[('Bemorlar uchun xavfsizmi? Allergiya boʻlmaydimi?',
                  'Diffuzorni umumiy zonalarga qoʻyamiz: xollar, yoʻlaklar, kutish zonasi. Klinikalarda intensivlikni past tutamiz. '
                  'Ishlagan butun vaqtimiz davomida bizga allergiya boʻyicha shikoyat kelmagan.'),
                 ('Qaysi aromatlar klinikaga mos emas?',
                  'Shirin va ogʻir sharqona aromatlar. Klinikadagi ogʻir sharqona aromat biznesga qarshi ishlaydi, shuning uchun '
                  'yengil sitrus, gulli va choyli notalarni tanlaymiz.'),
                 ('Veterinariya klinikasida aromat yordam beradimi?',
                  'Ha. BIBINOR veterinariya klinikasiga oʻzimiz borib, mos diffuzor oʻrnatdik: klinika mijozlari yoqimsiz hidni '
                  'yoqtirmaydi.'),
                 ('Klinikani aromatlash qancha turadi?',
                  'Diffuzorlar 550 000 soʻmdan, narx maydonga bogʻliq. Bir nechta zonali klinika uchun diffuzorlar soni va moyni '
                  'hisoblab beramiz.')],
            clients=['Dr. Shirin Atakhan, stomatologiya'], review=43, objects=[]),
        'magaziny': dict(
            title='Doʻkon uchun aromatizator Toshkentda | AROMALUX',
            desc='Doʻkon, supermarket va savdo markazi uchun aromatizatorlar: ventilyatsiya orqali va boʻlimlar yonida. '
                 '1000 m² gacha Smart 500, Pro 300, obyekt koʻrigi.',
            h1='Doʻkon, supermarket va savdo markazini aromatlash',
            lead='Doʻkonda yoqimli aromat kayfiyatni koʻtaradi, xaridorlar zalda uzoqroq yuradi. Kichik doʻkonga kirishdagi bitta aromatizator yetadi. Katta zalni ventilyatsiya orqali '
                 'Smart 500 bilan aromatlaymiz, boʻlimlar yoniga «mavzuli» aromatli alohida diffuzorlar qoʻyamiz. Katta obyektlarda '
                 'avval xonani koʻramiz.',
            zones=[('Savdo zali va atrium', 'kayfiyat va doʻkonda koʻproq vaqt', ['Harmoniya', 'Miami'], 'ventilyatsiya orqali Smart 500'),
                   ('Kirish, mevalar va sabzavotlar', 'birinchi qadamdan yangilik', ['Miami'], 'Pro 300'),
                   ('Novvoyxona va qahva boʻlimi', 'mavzuli aromat boʻlimga chorlaydi', ['Bakery', 'Café Nebe'], 'Smart 100 yoki Pro 200'),
                   ('Kichik doʻkon', 'savdo zaliga kirishda aromat', [], 'Pro 200')],
            faq=[('Kichik doʻkonga qaysi aromatizatorni qoʻyish kerak?',
                  'Odatda savdo zaliga kirishda bitta Pro 200 diffuzori yetadi, u 250 m² gacha maydonga moʻljallangan. '
                  'Intensivlik va ish vaqti doʻkon ish soatlariga qarab sozlanadi.'),
                 ('Supermarket yoki savdo markazini qanday aromatlash mumkin?',
                  'Katta zallarni ventilyatsiya orqali aromatlaymiz: Smart 500 HVAC tizimiga ulanadi va 1000 m² gacha ishlaydi. '
                  'Boʻlimlar yoniga alohida diffuzorlar qoʻyamiz. Avval obyektni koʻramiz, keyin diffuzorlarni tanlaymiz.'),
                 ('Turli boʻlimlarda turli aromatlar qoʻysa boʻladimi?',
                  'Ha. Novvoyxona yonida Bakery, qahva boʻlimida Café Nebe, kirish va mevalar yonida yangi Miami. Aromatlar '
                  'aralashmasligi uchun zonalar va intensivlikni joyida sozlaymiz.'),
                 ('Katta doʻkonni aromatlash qancha turadi?',
                  'Narxni koʻrikdan keyin aytamiz: u diffuzorlar soni va moyga bogʻliq, katta hajmlar uchun maxsus shartlar. '
                  'Tarmoqlar uchun sotib olish va ijarani bir yil oldinga hisoblaymiz.'),
                 ('Diffuzorlaringiz qayerlarda turibdi?',
                  'Masalan, maishiy texnika doʻkonida Pro 200 savdo zaliga kirishda turibdi, bolalar doʻkonida esa butun qavatda '
                  'yumshoq aromat.')],
            clients=['MAFF, laminat va parket'], review=None, objects=['obj-tehnika', 'obj-detskij']),
    },
}

# Labels of the new templates (RU key -> UZ). Merged into content_uz.T by build.py.
T_EXTRA = {
    'Главная': 'Bosh sahifa', 'Навигация по разделам': 'Boʻlimlar boʻyicha navigatsiya',
    'Модель': 'Model', 'Площадь': 'Maydon', 'Где ставят': 'Qayerga qoʻyiladi', 'Особенности': 'Xususiyatlari',
    'Частые вопросы': 'Koʻp beriladigan savollar', 'Подобрать диффузор': 'Diffuzor tanlash',
    'Об аренде диффузоров': 'Diffuzorlar ijarasi haqida', 'Каталог ароматов': 'Aromatlar katalogi',
    'Масла AROMALUX от %s сум за 100 г. На 100 м² в среднем уходит 50–100 г в месяц.':
        'AROMALUX moylari 100 g uchun %s soʻmdan. 100 m² ga oyiga oʻrtacha 50–100 g ketadi.',
    'Зоны и ароматы': 'Zonalar va aromatlar', 'Зона': 'Zona', 'Задача': 'Vazifa', 'Ароматы': 'Aromatlar',
    'Диффузор': 'Diffuzor', 'подберём по пробникам': 'namunalar boʻyicha tanlaymiz',
    'Наши клиенты в этой сфере': 'Bu sohadagi mijozlarimiz', 'Отзыв клиента': 'Mijoz fikri',
    'Исследование': 'Tadqiqot', 'Другие отрасли': 'Boshqa sohalar', 'Все отрасли и исследования': 'Barcha sohalar va tadqiqotlar',
    'Подобрать аромат для бизнеса': 'Biznes uchun aromat tanlash', 'Узнать цену': 'Narxni bilish',
    'Смотрите также': 'Shuningdek qarang', 'Диффузоры': 'Diffuzorlar', 'Аренда диффузоров': 'Diffuzorlar ijarasi',
    'Для дома и авто': 'Uy va avto uchun', 'Разделы': 'Boʻlimlar', 'Для бизнеса': 'Biznes uchun',
    'Все модели, сравнение и вопросы': 'Barcha modellar, solishtirish va savollar',
    'Подробнее: %s, зоны и вопросы': 'Batafsil: %s, zonalar va savollar',
    'Мировая практика и исследования': 'Jahon amaliyoti va tadqiqotlar',
    'Подробнее': 'Batafsil',
    'Смотреть видеоотзыв': 'Mijoz fikrini videoda koʻrish',
    'Ароматы, зоны и диффузоры →': 'Aromatlar, zonalar va diffuzorlar →',
    'Узнать цену Pro Drive': 'Pro Drive narxini bilish', 'Заказать подарочный набор': 'Sovgʻa toʻplamiga buyurtma',
    'Наши объекты': 'Obyektlarimiz', 'Подобрать для дома': 'Uy uchun tanlash',
    'Посмотреть диффузоры': 'Diffuzorlarni koʻrish', 'Аренда для бизнеса': 'Biznes uchun ijara',
    'Подходят для': 'Qayerga mos', 'Ароматы по отраслям': 'Sohalar boʻyicha aromatlar',
    'Какие ароматы и диффузоры ставить в отеле, кафе, салоне, офисе, клинике или магазине.':
        'Mehmonxona, kafe, salon, ofis, klinika yoki doʻkonga qaysi aromat va diffuzorlarni qoʻyish kerak.',
    'Масла для автоматических диффузоров, без воды и спирта. От %s сум за 100 г, на 100 м² уходит примерно 50–100 г в месяц. Дадим до 5 пробников по 1 г бесплатно.':
        'Avtomatik diffuzorlar uchun moylar, suv va spirtsiz. 100 g uchun %s soʻmdan, 100 m² ga oyiga taxminan 50–100 g ketadi. 5 tagacha 1 g li namunani bepul beramiz.',
    'Для чего': 'Nima uchun', 'Позвонить': 'Qoʻngʻiroq qilish', 'Написать в Telegram': 'Telegramga yozish',
    'Ароматизация отелей': 'Mehmonxonalarni aromatlash',
    'Цены и пакеты': 'Narxlar va paketlar',
    'Подробнее для бизнеса': 'Biznes uchun batafsil',
    'Статьи': 'Maqolalar', 'Коротко': 'Qisqacha', 'Читать': 'Oʻqish', 'Полезно знать': 'Bilish foydali', 'Читать статью': 'Maqolani oʻqish', 'Главная статья': 'Asosiy maqola', 'Статьи AROMALUX': 'AROMALUX maqolalari',
    '%d мин чтения': '%d daqiqa oʻqish',
}

# Cards of related pages: page id -> (title, text).
SEE = {
    'ru': {'diffuzory': ('Диффузоры', 'Модели на 30–1000 м², сравнение и цены'),
           'aromaty': ('Каталог ароматов', '19 аромамасел AROMALUX: ноты и где подходят'),
           'arenda': ('Аренда диффузоров', 'Покупка или аренда для бизнеса и сетей'),
           'dom': ('Для дома и авто', 'Smart Slim, Smart 100, Pro 200 и Pro Drive'),
           'biznes': ('Для бизнеса', 'Ароматы по отраслям и исследования'),
           'proekt': ('Индивидуальный проект', 'Для больших объектов, сетей и вентиляции'),
           'stati': ('Статьи', 'Как выбрать диффузор и аромат: советы и расчёты')},
    'uz': {'diffuzory': ('Diffuzorlar', '30–1000 m² uchun modellar, solishtirish va narxlar'),
           'aromaty': ('Aromatlar katalogi', '19 ta AROMALUX aromamoyi: notalar va qayerga mos'),
           'arenda': ('Diffuzorlar ijarasi', 'Biznes va tarmoqlar uchun sotib olish yoki ijara'),
           'dom': ('Uy va avto uchun', 'Smart Slim, Smart 100, Pro 200 va Pro Drive'),
           'biznes': ('Biznes uchun', 'Sohalar boʻyicha aromatlar va tadqiqotlar'),
           'proekt': ('Individual loyiha', 'Katta obyektlar, tarmoqlar va ventilyatsiya uchun'),
           'stati': ('Maqolalar', 'Diffuzor va aromatni qanday tanlash: maslahatlar va hisob-kitoblar')},
}


# ---------- /stati/ (14.12.2026): хаб статей. Сами статьи: src/stati/*.py ----------
STATI_HUB = {
    'ru': dict(title='Статьи об ароматизации помещений | AROMALUX',
               desc='Как выбрать диффузор и аромат, сколько масла нужно, советы для отелей, кафе, салонов, офисов и дома. '
                    'Статьи AROMALUX на русском и узбекском.',
               crumb='Статьи', eyebrow='Статьи AROMALUX', h1='Статьи об ароматизации помещений',
               lead='Отвечаем на вопросы, которые нам задают чаще всего: как выбрать диффузор и аромат, сколько это стоит '
                    'и как ароматизировать отель, кафе, салон, офис или дом.'),
    'uz': dict(title='Xonalarni aromatlash haqida maqolalar | AROMALUX',
               desc='Diffuzor va aromatni qanday tanlash, qancha moy kerak, mehmonxona, kafe, salon, ofis va uy uchun '
                    'maslahatlar. AROMALUX maqolalari rus va oʻzbek tillarida.',
               crumb='Maqolalar', eyebrow='AROMALUX maqolalari', h1='Xonalarni aromatlash haqida maqolalar',
               lead='Bizga eng koʻp beriladigan savollarga javob beramiz: diffuzor va aromatni qanday tanlash, bu qancha turadi '
                    'va mehmonxona, kafe, salon, ofis yoki uyni qanday aromatlash.'),
}
