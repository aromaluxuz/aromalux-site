# Russian content of aromalux.uz. Facts come from the project files (KP, guide, price list, decisions of 20.11.2026).
# Rules from the owner: no prices per model on the site; no aroma names that use other brands or hotels
# (Hugo Boss, Four Seasons, Dubai Mall, Burj Khalifa, Armani, Vida, Address, Ritz Carlton, Mall of Emirat,
# Versace, Grand Hyatt, Hilton); Gold 007 is left out until the owner decides.

LANG = 'ru'
SITE = 'https://aromalux.uz'

# Analytics and ad tracking. Each code goes on the published site only when its ID is filled in;
# an empty ID means that tag is left out entirely.
#   META_PIXEL_ID: Meta Events Manager -> Data sources -> the pixel's ID (digits only)
#   GA4_ID:        Google Analytics 4 -> Admin -> Data streams -> Measurement ID (G-XXXXXXXXXX)
#   CLARITY_ID:    Microsoft Clarity -> Settings -> Overview -> Project ID
TRACKING = dict(
    META_PIXEL_ID='1180893801565720',
    GA4_ID='G-H7LPSC0TQD',
    CLARITY_ID='zr01d34mfs',
)

# IndexNow: after each upload the site tells Yandex, Bing and other IndexNow engines which pages changed
# (src/indexnow.py, step in .github/workflows/build.yml). The key is public by design: the build puts it
# at /<key>.txt so the engines can check it. Google does not use IndexNow (it reads sitemap.xml).
INDEXNOW_KEY = '81fc9bb17f7aafa923f55ccf88ddc375'

CONTACT = dict(
    phone1='+998 95 774 60 06', phone1_href='+998957746006',
    phone2='+998 94 661 02 02', phone2_href='+998946610202',
    tg='luxaromauz', tg_channel='aromaluxdiffuzer', ig='aromaluxuz', email='info@aromalux.uz',
)

POINTS = [
    dict(id='tashkent', city='Ташкент', addr='Малая кольцевая дорога, 10Б', note='Exclusive Mebel, 2-й этаж',
         hours='Пн–сб 9:00–18:00, вс выходной', lat=41.265518, lon=69.242421,
         street='Малая кольцевая дорога, 10Б', locality='Ташкент', region='Ташкент',
         spec=[('Mo', 'Sa', '09:00', '18:00')], phone='+998957746006'),
    dict(id='samarkand', city='Самарканд', addr='ул. Рудаки, 103', note='магазин Fosfor, 2-й этаж',
         hours='Ежедневно 9:00–22:00', lat=39.681286, lon=66.934022,
         street='ул. Рудаки, 103', locality='Самарканд', region='Самаркандская область',
         spec=[('Mo', 'Su', '09:00', '22:00')], phone='+998946610202'),
]

NAV = [('biznes', 'Для бизнеса'), ('#ceny', 'Цены'), ('#diffuzory', 'Диффузоры'), ('aromaty', 'Ароматы'),
       ('#voprosy', 'Вопросы'), ('#kontakty', 'Контакты')]

# Diffusers: areas from the owner (12.11.2026), other specs from the model cards in the KP.
MODELS = [
    # Smart Slim: owner 26.11.2026 («Smart Slim Silver и Black», «для квадратуры 30-40 м², можно управлять через телефон»).
    # min/max stay None so the quiz keeps recommending Smart 100 for small rooms.
    dict(id='smart-slim', name='Smart Slim', area='30–40 м²', min=None, max=None,
         facts=['Чёрный и серебристый корпус', 'Управление с телефона и с пульта', 'Флакон для масла внутри'],
         gallery=[('smart-slim-black', 'Чёрный корпус'), ('smart-slim-black-kit', 'Чёрный: комплект, флакон и пульт'),
                  ('smart-slim-silver', 'Серебристый корпус'), ('smart-slim-silver-open', 'Серебристый: флакон для масла вынимается'),
                  ('smart-slim-silver-kit', 'Серебристый: комплект с пультом')]),
    dict(id='smart-100', name='Smart 100', area='50–100 м²', min=0, max=100,
         facts=['Кафе, бутик, кабинет, дом', 'От сети или на батарейках', 'Белый и чёрный корпус'],
         gallery=[('main', 'Белый корпус'), ('smart-100-white-open', 'Открытый: флакон для масла внутри'),
                  ('smart-100-white-kit', 'Комплект и коробка'), ('smart-100-black', 'Чёрный корпус'),
                  ('smart-100-black-open', 'Чёрный, открытый'), ('smart-100-black-kit', 'Чёрный: комплект и коробка')]),
    dict(id='pro-200', name='Pro 200', area='200–250 м²', min=101, max=250,
         facts=['Зал кафе, салон, офис', 'Белый и чёрный, на стену или на стол', 'Управление с телефона через приложение'],
         gallery=[('main', 'Чёрный корпус'), ('pro-200-black-open', 'Открытый: панель с экраном и флакон, рядом коробка'),
                  ('pro-200-white', 'Белый корпус'), ('pro-200-white-open', 'Белый, открытый'),
                  ('pro-200-white-kit', 'Комплект и коробка')]),
    dict(id='pro-300', name='Pro 300', area='300–350 м²', min=251, max=350,
         facts=['Ресторан, шоурум, лобби', 'Флакон 450 мл', 'Управление по Wi-Fi и Bluetooth'],
         gallery=[('main', 'Вид спереди'), ('pro-300-angle', 'Вид под углом'), ('pro-300-open', 'Открытый: флакон 450 мл'),
                  ('pro-300-open-2', 'Открытый, панель управления'), ('pro-300-kit', 'Комплект')]),
    dict(id='smart-500', name='Smart 500', area='500–1000 м²', min=351, max=1000,
         facts=['Супермаркет, ТРЦ, отель', 'Бак 800 мл', 'Подключается к вентиляции (HVAC)'],
         gallery=[('main', 'Белый корпус'), ('smart-500-white-open', 'Открытый: бак 800 мл'),
                  ('smart-500-white-kit', 'Комплект: шланг для вентиляции'), ('smart-500-black', 'Чёрный корпус'),
                  ('smart-500-black-open', 'Чёрный, открытый'), ('smart-500-black-kit', 'Чёрный: комплект')]),
    dict(id='pro-hotel', name='Pro Hotel', area='до 1000 м²', min=351, max=1000,
         facts=['Лобби отеля, банкетный зал', 'Бак 800 мл', 'Тихий: до 42 дБ, напольный'],
         gallery=[('main', 'Серебристый корпус'), ('pro-hotel-black', 'Чёрный корпус'),
                  ('pro-hotel-room', 'В интерьере')]),
    dict(id='pro-drive', name='Pro Drive', area='для автомобиля', min=None, max=None,
         facts=['Аромат в салоне машины', 'Для себя и в подарок', 'Масла AROMALUX'],
         gallery=[('pro-drive-side', 'Вид сбоку'), ('pro-drive-top', 'Подсветка и кнопки управления'),
                  ('pro-drive-open', 'Без крышки: флакон с маслом внутри')]),
]

# Six aroma families (guide, page «Карта ароматов»). Only aroma names without other brands.
FAMILIES = [
    dict(id='citrus', name='Цитрусовые и свежие', notes='лимон, бергамот, апельсин, имбирь, эвкалипт',
         effect='бодрость, чистота, энергия', where='фитнес, офисы, клиники, масс-маркет',
         aromas=[('Gold 007', 'имбирь, бергамот, лимон, жасмин'), ('Miami', 'лимон, апельсин, кокос, эвкалипт')]),
    dict(id='leaf', name='Зелёные и чайные', notes='белый и зелёный чай, бамбук, инжир, листья',
         effect='спокойствие, свежесть, «дорого и чисто»', where='отели, спа, офисы, банки',
         aromas=[('White Tea', 'белый чай'), ('Green Bamboo', 'кардамон, кедр, травы, кипарис')]),
    dict(id='flower', name='Цветочные', notes='жасмин, роза, нероли, магнолия, лаванда',
         effect='мягкость, забота, расслабление', where='салоны красоты, женские бутики, клиники',
         aromas=[('Harmoniya', 'бергамот, нероли, жасмин, роза'), ('Aqua Bloom', 'тубероза, жасмин, жимолость, мускус')]),
    dict(id='gourmand', name='Гурманские', notes='кофе, ваниль, карамель, выпечка, шоколад',
         effect='уют, аппетит, тепло', where='кафе, пекарни, супермаркеты, детские магазины',
         aromas=[('Café Nebe', 'кофе, ваниль, карамель'), ('Bakery', 'ваниль, карамель, молоко'),
                 ('Vanilla Cake', 'бисквит, сливочное масло, ваниль'), ('Dubai Chocolate', 'фисташка, молочный шоколад, ваниль')]),
    dict(id='wood', name='Древесные и кожаные', notes='кедр, сандал, ветивер, кожа',
         effect='надёжность, статус, сдержанность', where='офисы, мужские бутики, автосалоны',
         aromas=[('A.Wood', 'сандал, уд, древесные аккорды'), ('U.Leather', 'кожа, дерево, тёплая амбра'),
                 ('Imperator Noir', 'чёрная смородина, ананас, ветивер, дубовый мох')]),
    dict(id='oriental', name='Восточные', notes='уд, амбра, шафран, ладан, мускус',
         effect='роскошь, премиальность', where='люкс-бутики, ювелирные, VIP-зоны',
         aromas=[('Bodrum', 'кардамон, шафран, роза, кедр, лёгкий уд'), ('Dubai', 'цитрусы, шафран, уд, амбра'), ('Arabian Rose', 'роза, уд, амбра'),
                 ('Pleasant Amber', 'амбра, ваниль, мускус'), ('Vanilla Noir', 'цветок апельсина, жасмин, ваниль, сандал')]),
]

# Research shown on the home page. DOIs checked in Crossref on 23.11.2026.
STUDIES = [
    dict(n='3–15%', text='в среднем растут оценки, время в зале и покупки клиентов при приятном аромате. Это сводка 671 результата экспериментов.',
         src='Roschk, Hosseinpour, Journal of Marketing, 2020', doi='10.1177/0022242919881137'),
    dict(n='+20%', text='больше тратили покупатели в магазине с простым, понятным ароматом. Сложная смесь эффекта не дала.',
         src='Herrmann и др., Journal of Retailing, 2013', doi='10.1016/j.jretai.2012.08.002'),
    dict(n='+27%', text='больше времени провели покупатели в супермаркете с ароматом дыни: 14,2 минуты вместо 11,2.',
         src='Leenders и др., Journal of Retailing and Consumer Services, 2019', doi='10.1016/j.jretconser.2016.05.007'),
    dict(n='+21%', text='средний чек в ресторане с ароматом лаванды: 21,1 € вместо 17,5 €. Гости сидели дольше.',
         src='Guéguen, Petr, International Journal of Hospitality Management, 2006', doi='10.1016/j.ijhm.2005.04.007'),
]

STEPS = [
    ('Расскажите о помещении', 'Тип бизнеса, площадь, какие зоны: вход, зал, касса, ресепшн.'),
    ('Пробники бесплатно', 'Дадим до 5 пробников по 1 г: оцените ароматы у себя в зале или кабинете.'),
    ('Диффузор по площади', 'Подберём модель, привезём и установим. Для больших залов подключим к вентиляции.'),
    ('Настройка и масло', 'Настроим интенсивность и график работы. Масло докупаете у нас, когда понадобится.'),
]

# Prices from the owner, 23.11.2026: diffusers from 550 000 sum, depending on the area.
# Large objects with ventilation (HVAC) diffusers: site survey first, then the choice of diffusers.
FOUNDED = 2022
PRICE_FROM = '550 000'
OIL_FROM = '150 000'  # сум за 100 г, owner 23.11.2026

# Branded oil packaging (owner 26.11.2026: «флакон 100-граммовый, 200-граммовый… наши фирменные в упаковке»).
# Photos: clean white-background shots 08–12 from marketplace/uzum-maslo/foto (made from the owner photos
# D:\фото диффузоры\фото дифф\dlya-kartochek\арома масло *.jpg) -> static/gallery-src/oil-*.jpg.
OIL = dict(id='oil', name='Аромамасло AROMALUX',
           facts=['Флаконы 100 г и 200 г', 'Фирменная этикетка и коробка AROMALUX', 'Для диффузоров холодной диффузии'],
           gallery=[('oil-200-box', 'Флакон 200 г в фирменной коробке'), ('oil-100', 'Флакон 100 г'), ('oil-200', 'Флакон 200 г'),
                    ('oil-box', 'Фирменная коробка AROMALUX'), ('oil-box-back', 'Коробка сзади: как применять и хранить')])
PACKAGES = [
    dict(area='до 100 м²', models='Smart 100', for_='кафе, бутик, кабинет, салон',
         price='от 550 000 сум', price_note='цена зависит от площади'),
    dict(area='до 350 м²', models='Pro 200 или Pro 300', for_='ресторан, шоурум, офис, клиника',
         price='по договорённости', price_note='зависит от количества диффузоров и масла'),
    dict(area='от 500 м² и вентиляция', models='Smart 500 или Pro Hotel', for_='отель, супермаркет, ТРЦ, банкетный зал',
         price='после осмотра', price_note='сначала осматриваем объект, затем подбираем диффузоры'),
]
PACKAGE_INCLUDES = ['Диффузор', 'Первое масло', 'Подбор аромата', 'Установка']

FAQ = [
    ('Сколько стоит диффузор?',
     'Диффузоры AROMALUX от 550 000 сум, цена зависит от площади помещения. Для средних и больших объектов цена зависит от количества диффузоров и масла, её обсуждаем. Для объектов с подключением к вентиляции сначала осматриваем объект, затем подбираем диффузоры.'),
    ('Сколько стоит масло?',
     'Масла AROMALUX от 150 000 сум за 100 г, цена зависит от категории аромата. На помещение 100 м² в среднем уходит 50–100 г масла в месяц, точнее зависит от интенсивности и графика работы диффузора.'),
    ('Можно ли попробовать аромат до покупки?',
     'Да. Дадим до 5 пробников по 1 г бесплатно, количество зависит от категории ароматов. Если хотите проверить диффузор у себя на объекте, напишите нам: подберём вариант под ваш проект.'),
    ('Кто будет заправлять диффузор?',
     'Заправить диффузор просто, это занимает пару минут. Клиентам, которые получают диффузор с доставкой, присылаем в Telegram видео: как настроить и как заправить.'),
    ('Это безопасно? Не будет аллергии?',
     'Диффузор ставят в общих зонах: холлы, коридоры, лобби, большие залы. Не ставьте его рядом с местом, где спят дети. Интенсивность настраивается, в клиниках и детских зонах её держат низкой. За всё время работы жалоб на аллергию к нам не поступало.'),
    ('Что выгоднее: купить диффузор или арендовать?',
     'Платите один раз: диффузор ваш, без абонентской платы. Диффузор для кафе, офиса или магазина стоит как 1–2 месяца аренды. Для бизнеса и сетей рассчитаем покупку или аренду, выбираете вы.'),
    ('Какой диффузор нужен на мою площадь?',
     'Smart 100 на 50–100 м², Pro 200 на 200–250 м², Pro 300 на 300–350 м², Smart 500 и Pro Hotel до 1000 м². Для большой площади ставим несколько диффузоров или подключаем Smart 500 к вентиляции.'),
    ('Можно ли подключить диффузор к вентиляции?',
     'Да, Smart 500 подключается к системе вентиляции (HVAC) и ароматизирует до 1000 м².'),
    ('Работаете ли вы с юридическими лицами?',
     'Да. Работаем по договору, мы плательщики НДС: выставляем счёт-фактуру с НДС, оплата перечислением. Реквизиты и коммерческое предложение отправим по запросу.'),
    ('Есть ли доставка по Узбекистану?',
     'Да. По Ташкенту доставляем через Яндекс, в регионы Узбекистана через BTS. Наши точки работают в Ташкенте и Самарканде.'),
    ('Подойдёт ли аромат для кофейни?',
     'Да. Есть аромат кофе: он пахнет как настоящий свежий кофе и перекрывает многие посторонние запахи.'),
    ('Зачем аромат кондитерской, если там и так пахнет выпечкой?',
     'Выпечка пахнет не всегда и не так сильно, как хотелось бы. Кондитерский аромат у входа и витрины будит у гостя аппетит, а вместе с ним и желание купить.'),
    ('Можно ли перебить ароматом запах краски в салоне?',
     'Сильный запах краски мы не советуем перебивать ароматом: голова может заболеть от скрытого запаха краски. Сначала проветрите, чтобы основной запах ушёл, а остаток уже мягко перекроет аромат.'),
    ('Можно ли сделать свой, эксклюзивный аромат?',
     'Да, рассматриваем по индивидуальному заказу: для бутика, отеля или сети. Напишите, какое впечатление должен оставлять ваш аромат.'),
    ('Подойдёт ли диффузор для дома?',
     'Да. Аромат дома поднимает настроение, встречает гостей и делает квартиру уютнее. Для квартиры обычно хватает Smart 100: ставьте его в прихожей, гостиной или коридоре, не у кровати.'),
    ('Можно ли заказать подарочный набор?',
     'Да, подарочные наборы собираем под заказ: для партнёров, сотрудников и к праздникам.'),
    ('Какая гарантия на диффузор?',
     'Гарантия на диффузоры AROMALUX 12 месяцев.'),
    ('Подходит ли масло для увлажнителя или диффузора с палочками?',
     'Нет. Масла AROMALUX сделаны для автоматических диффузоров холодной диффузии. Для ультразвуковых увлажнителей и палочек они не подходят.'),
]

OBJECTS = [
    ('obj-tehnika', 'Магазин бытовой техники', 'Pro 200 у входа в торговый зал'),
    ('obj-restoran', 'Ресторан', 'Аромат в зале и у бара'),
    ('obj-zal', 'Конференц-зал', 'Pro 300 у сцены'),
    ('obj-detskij', 'Детский магазин', 'Мягкий аромат на весь этаж'),
]

# Quiz: business types. moods = which moods fit; tip = zoning advice from the guide; anchor = section on /biznes/.
QUIZ_BIZ = [
    dict(id='hotel', name='Отель', moods=['calm', 'status', 'fresh'], anchor='oteli',
         tip='Лобби через вентиляцию (Smart 500) или Pro Hotel, коридоры Pro 200 или Pro 300. Один фирменный аромат во всех зонах.'),
    dict(id='cafe', name='Кафе и ресторан', moods=['cozy', 'fresh', 'calm'], anchor='kafe',
         tip='Сладкие ноты у входа, витрины и кассы. В зале лёгкий аромат, чтобы не спорить с блюдами.'),
    dict(id='salon', name='Салон и спа', moods=['calm', 'fresh'], anchor='salony',
         tip='Ресепшн и зона ожидания с фирменным ароматом, кабинеты мягче. Не сочетайте громкую музыку и сильный аромат.'),
    dict(id='office', name='Офис и банк', moods=['fresh', 'calm', 'status'], anchor='ofisy',
         tip='В рабочих зонах бодрящие ароматы и низкая интенсивность. Тяжёлые восточные оставьте для VIP-зоны.'),
    dict(id='clinic', name='Клиника', moods=['calm', 'fresh'], anchor='kliniki',
         tip='Только лёгкие ароматы и низкая интенсивность. Без сладких и тяжёлых восточных нот.'),
    dict(id='shop', name='Магазин и ТРЦ', moods=['fresh', 'cozy', 'calm'], anchor='magaziny',
         tip='Большие залы через вентиляцию (Smart 500), у отделов отдельные диффузоры с «тематическим» ароматом.'),
    dict(id='boutique', name='Бутик', moods=['status', 'calm', 'cozy'], anchor='butiki',
         tip='Один фирменный аромат во всех магазинах сети. В примерочных тот же аромат, но слабее.'),
    dict(id='fitness', name='Фитнес', moods=['fresh', 'calm'], anchor='fitnes',
         tip='Ресепшн с фирменным ароматом, тренажёрный зал с цитрусом, раздевалки с морской свежестью.'),
    dict(id='edu', name='Учебный центр', moods=['fresh', 'calm'], anchor='vuzy',
         tip='Бодрящие цитрусовые и травяные ноты в аудиториях, мягкий фирменный аромат в холле.'),
]
QUIZ_MOODS = [
    dict(id='fresh', name='Свежесть и бодрость', aromas=['Gold 007', 'Miami', 'Green Bamboo']),
    dict(id='calm', name='Спокойствие и чистота', aromas=['White Tea', 'Harmoniya', 'Green Bamboo']),
    dict(id='cozy', name='Уют и тепло', aromas=['Café Nebe', 'Bakery', 'Vanilla Cake']),
    dict(id='status', name='Статус и роскошь', aromas=['Bodrum', 'A.Wood', 'Arabian Rose']),
]

# Clients from the owner (logos in D:\фото диффузоры\фото дифф\лого клиентов, 23.11.2026; «Сафия» (Safia, national cake and bakery brand) added by the owner).
# logo = file client-<logo>.webp, or None for a name-only tile; mark=True: icon without a wordmark, shown with the name.
CLIENTS = [  # order: banks and hotels first (expert review 23.11.2026); text tiles are styled as wordmarks; bg = tile colour for logos on a dark field
    dict(name='Узнацбанк (NBU)', logo='nbu'), dict(name='Asakabank', logo='asakabank'),
    dict(name='Hotel Marwa', logo=None, kind='отель'), dict(name='Safia', logo='safia'),
    dict(name='Банковско-финансовая академия', logo='bank-moliya', bg='#092260'),
    dict(name='Resort House', logo='resort-house'), dict(name='BARTONI', logo='bartoni', bg='#000000'),
    dict(name="Ko'hna Chig'atoy, семейный ресторан", logo='kohna-chigatoy'),
    dict(name='Faktura.uz', logo='faktura', mark=True), dict(name='MORO', logo='moro', bg='#78081e'),
    dict(name='Taksim', logo=None, kind='ресторан'), dict(name='EVOS', logo='evos'),
    dict(name='Tashkent Perfect University', logo='tashkent-perfect', bg='#17406c'),
    dict(name='ZEEKR', logo=None, kind='автосалон'), dict(name='TIFT University', logo='tift'),
    dict(name='China House, строительная компания', logo='china-house', bg='#7b0012'),
    dict(name='Ташкентский архитектурно-строительный институт', logo='taqi'),
    dict(name='Toshkent Plast Polimer', logo='tpp'), dict(name='Enrico Marinelli', logo=None),
    dict(name='Master IELTS', logo='master-ielts', bg='#19216c'), dict(name='Cambridge Learning Center', logo='cambridge'),
    dict(name='B.A Holding', logo='ba-holding'), dict(name='MAFF, ламинат и паркет', logo='maff', bg='#080d1b'),
    dict(name='Dr. Shirin Atakhan, стоматология', logo='dr-shirin'), dict(name='NRG BI', logo='nrg-bi'),
    dict(name='Mix Burger', logo='mix-burger'), dict(name='Berra Mode', logo=None), dict(name='Wise School', logo='wise-school'),
    dict(name='RIKS Education', logo='riks'), dict(name='GUDWUD', logo='gudwud'), dict(name='Skillline', logo='skillline'),
]


# Quiz area chips (value = upper bound in m², 1500 = more than 1000).
QUIZ_AREAS = [(50, 'до 50 м²'), (100, 'до 100 м²'), (250, 'до 250 м²'), (350, 'до 350 м²'), (700, 'до 700 м²'), (1000, 'до 1000 м²'), (1500, 'больше 1000 м²')]

# Video reviews from the Telegram channel t.me/aromaluxdiffuzer (owner, 24.11.2026: take reviews from the channel).
# Texts are short retellings of the videos (speech transcribed by Claude), not verbatim quotes.
REVIEWS = [
    dict(post=63, who='Юрий, операционный менеджер отеля',
         text='Благодарю AROMALUX за сотрудничество: за качество продукции, техническую поддержку и обратную связь. Рекомендую.'),
    dict(post=43, who='Ветклиника BIBINOR',
         text='Наши клиенты не выносят неприятного запаха. Команда AROMALUX сама приехала и установила подходящий диффузор.'),
    dict(post=74, who='Покупательница, офис и дом',
         text='Брала диффузор для офиса, а теперь забрала домой: пахнет очень приятно. Время работы настраиваю с телефона.'),
    dict(post=73, who='Блогер @nazarovas_blog',
         text='Мечтала, чтобы дома пахло, как в хороших магазинах. Нашла диффузор AROMALUX: аромат приятный и стойкий.'),
    dict(post=96, who='Покупатель, доставка по Узбекистану',
         text='Получил заказ, настроение отличное: аромат насыщенный и приятный.'),
]
