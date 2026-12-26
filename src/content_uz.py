# Uzbek (Latin) content of aromalux.uz/uz/. Same facts as content_ru.py; only the texts are translated.
# Letters: oʻ gʻ with U+02BB, tutuq belgisi ʼ with U+02BC.
from content_ru import (SITE, CONTACT, FOUNDED, PRICE_FROM, OIL_FROM, STUDIES as _STUDIES_RU,  # noqa: F401
                        MODELS as _MODELS_RU, FAMILIES as _FAM_RU, POINTS as _POINTS_RU, CLIENTS as _CLIENTS_RU,
                        QUIZ_BIZ as _QB_RU, QUIZ_MOODS as _QM_RU, QUIZ_AREAS as _QA_RU, OBJECTS as _OBJ_RU,
                        OIL as _OIL_RU)

LANG = 'uz'

_POINT_TXT = {
    'tashkent': dict(city='Toshkent', addr='Kichik halqa yoʻli, 10B', note='Exclusive Mebel, 2-qavat',
                     hours='Du–Sh 9:00–18:00, yakshanba dam olish kuni'),
    'samarkand': dict(city='Samarqand', addr='Rudakiy koʻchasi, 103', note='Fosfor doʻkoni, 2-qavat',
                      hours='Har kuni 9:00–22:00'),
}
POINTS = [dict(p, **_POINT_TXT[p['id']]) for p in _POINTS_RU]

NAV = [('biznes', 'Biznes uchun'), ('#ceny', 'Narxlar'), ('#diffuzory', 'Diffuzorlar'), ('aromaty', 'Aromatlar'),
       ('#voprosy', 'Savollar'), ('#kontakty', 'Kontaktlar')]

_MODEL_TXT = {
    'smart-100': ('50–100 m²', ['Kafe, butik, kabinet, uy', 'Elektr tarmogʻidan yoki batareyada', 'Oq va qora korpus']),
    'pro-200': ('200–250 m²', ['Kafe zali, salon, ofis', 'Oq va qora, devorga yoki stolga', 'Telefondan ilova orqali boshqarish']),
    'pro-300': ('300–350 m²', ['Restoran, shourum, lobbi', 'Flakon 450 ml', 'Wi-Fi va Bluetooth orqali boshqaruv']),
    'smart-500': ('500–1000 m²', ['Supermarket, savdo markazi, mehmonxona', 'Bak 800 ml', 'Ventilyatsiyaga (HVAC) ulanadi']),
    'pro-hotel': ('1000 m² gacha', ['Mehmonxona lobbisi, banket zali', 'Bak 800 ml', 'Ovozsiz: 42 dB gacha, polga qoʻyiladi']),
    'smart-slim': ('30–40 m²', ['Qora va kumushrang korpus', 'Telefon va pult orqali boshqarish', 'Ichida moy flakoni']),
    'pro-drive': ('avtomobil uchun', ['Mashina salonida aromat', 'Oʻzingiz uchun va sovgʻaga', 'AROMALUX moylari']),
}
MODELS = [dict(m, area=_MODEL_TXT[m['id']][0], facts=_MODEL_TXT[m['id']][1]) for m in _MODELS_RU]
OIL = dict(_OIL_RU, name='AROMALUX aroma moyi',
           facts=['100 g va 200 g flakonlar', 'AROMALUX brendli yorligʻi va qutisi', 'Sovuq diffuziya diffuzorlari uchun'])

FAMILIES = [
    dict(id='citrus', name='Sitrusli va yangi', notes='limon, bergamot, apelsin, zanjabil, evkalipt',
         effect='tetiklik, tozalik, energiya', where='fitnes, ofislar, klinikalar, ommaviy savdo',
         aromas=[('Gold 007', 'zanjabil, bergamot, limon, yasmin'), ('Miami', 'limon, apelsin, kokos, evkalipt')]),
    dict(id='leaf', name='Yashil va choyli', notes='oq va yashil choy, bambuk, anjir, barglar',
         effect='xotirjamlik, yangilik, «qimmat va toza»', where='mehmonxonalar, spa, ofislar, banklar',
         aromas=[('White Tea', 'oq choy'), ('Green Bamboo', 'kardamon, sadr, oʻtlar, sarv')]),
    dict(id='flower', name='Gulli', notes='yasmin, atirgul, neroli, magnoliya, lavanda',
         effect='yumshoqlik, gʻamxoʻrlik, dam olish', where='goʻzallik salonlari, ayollar butiklari, klinikalar',
         aromas=[('Harmoniya', 'bergamot, neroli, yasmin, atirgul'), ('Aqua Bloom', 'tuberoza, yasmin, shilvi, mushk')]),
    dict(id='gourmand', name='Gurmanli', notes='qahva, vanil, karamel, pishiriq, shokolad',
         effect='qulaylik, ishtaha, iliqlik', where='kafelar, novvoyxonalar, supermarketlar, bolalar doʻkonlari',
         aromas=[('Café Nebe', 'qahva, vanil, karamel'), ('Bakery', 'vanil, karamel, sut'),
                 ('Vanilla Cake', 'biskvit, sariyogʻ, vanil'), ('Dubai Chocolate', 'pista, sutli shokolad, vanil')]),
    dict(id='wood', name='Yogʻochli va charmli', notes='kedr, sandal, vetiver, charm',
         effect='ishonchlilik, maqom, vazminlik', where='ofislar, erkaklar butiklari, avtosalonlar',
         aromas=[('A.Wood', 'sandal, ud, yogʻoch akkordlari'), ('U.Leather', 'charm, yogʻoch, iliq ambra'),
                 ('Imperator Noir', 'qora smorodina, ananas, vetiver, eman moxi')]),
    dict(id='oriental', name='Sharqona', notes='ud, ambra, zaʼfaron, kundur, mushk',
         effect='hashamat, premium his', where='lyuks butiklar, zargarlik doʻkonlari, VIP zonalar',
         aromas=[('Bodrum', 'kardamon, zaʼfaron, atirgul, sadr, yengil ud'), ('Dubai', 'sitruslar, zaʼfaron, ud, ambra'), ('Arabian Rose', 'atirgul, ud, ambra'),
                 ('Pleasant Amber', 'ambra, vanil, mushk'), ('Vanilla Noir', 'apelsin guli, yasmin, vanil, sandal')]),
]

_STUDY_TXT = [
    'oʻrtacha oshadi: yoqimli aromatda mijozlarning bahosi, zalda boʻlish vaqti va xaridlari. Bu 671 ta tajriba natijasining umumlashmasi.',
    'koʻproq pul sarfladi xaridorlar oddiy, tushunarli aromatli doʻkonda. Murakkab aralashma natija bermadi.',
    'koʻproq vaqt oʻtkazdi xaridorlar qovun aromatli supermarketda: 11,2 daqiqa oʻrniga 14,2 daqiqa.',
    'lavanda aromatli restoranda oʻrtacha chek oshdi: 17,5 € oʻrniga 21,1 €. Mehmonlar uzoqroq oʻtirishdi.',
]
STUDIES = [dict(s, text=t, src=s['src'].replace(' и др.', ' va boshq.')) for s, t in zip(_STUDIES_RU, _STUDY_TXT)]

STEPS = [
    ('Xonangiz haqida aytib bering', 'Biznes turi, maydon va zonalar: kirish, zal, kassa, resepshn.'),
    ('Namunalar bepul', '5 tagacha 1 g li namuna beramiz: aromatlarni oʻz zalingiz yoki kabinetingizda sinab koʻring.'),
    ('Maydonga mos diffuzor', 'Modelni tanlaymiz, olib kelib oʻrnatamiz. Katta zallar uchun ventilyatsiyaga ulaymiz.'),
    ('Sozlash va moy', 'Intensivlik va ish jadvalini sozlaymiz. Moyni kerak boʻlganda bizdan sotib olasiz.'),
]

PACKAGES = [
    dict(area='100 m² gacha', models='Smart 100', for_='kafe, butik, kabinet, salon',
         price='550 000 soʻmdan', price_note='narx maydonga bogʻliq'),
    dict(area='350 m² gacha', models='Pro 200 yoki Pro 300', for_='restoran, shourum, ofis, klinika',
         price='kelishuv asosida', price_note='diffuzor va moy soniga bogʻliq'),
    dict(area='500 m² dan va ventilyatsiya', models='Smart 500 yoki Pro Hotel', for_='mehmonxona, supermarket, savdo markazi, banket zali',
         price='koʻrikdan keyin', price_note='avval obyektni koʻramiz, keyin diffuzorlarni tanlaymiz'),
]
PACKAGE_INCLUDES = ['Diffuzor', 'Birinchi moy', 'Aromat tanlash', 'Oʻrnatish']

FAQ = [
    ('Diffuzor qancha turadi?',
     'AROMALUX diffuzorlari 550 000 soʻmdan, narx xona maydoniga bogʻliq. Oʻrta va katta obyektlar uchun narx diffuzor va moy soniga bogʻliq, uni kelishamiz. Ventilyatsiyaga ulanadigan obyektlarda avval obyektni koʻramiz, keyin diffuzorlarni tanlaymiz.'),
    ('Moy qancha turadi?',
     'AROMALUX moylari 100 g uchun 150 000 soʻmdan, narx aromat toifasiga bogʻliq. 100 m² xonaga oyiga oʻrtacha 50–100 g moy ketadi, aniq miqdor intensivlik va diffuzorning ish jadvaliga bogʻliq.'),
    ('Sotib olishdan oldin aromatni sinab koʻrsa boʻladimi?',
     'Ha. 5 tagacha 1 g li namunani bepul beramiz, soni aromat toifasiga bogʻliq. Diffuzorni oʻz obyektingizda sinab koʻrmoqchi boʻlsangiz, bizga yozing: loyihangizga mos variant topamiz.'),
    ('Diffuzorni kim toʻldiradi?',
     'Diffuzorni toʻldirish oson, bir-ikki daqiqa oladi. Diffuzorni yetkazib berish orqali olgan mijozlarga Telegramda video yuboramiz: qanday sozlash va qanday toʻldirish.'),
    ('Bu xavfsizmi? Allergiya boʻlmaydimi?',
     'Diffuzor umumiy zonalarga qoʻyiladi: xollar, yoʻlaklar, lobbi, katta zallar. Uni bolalar uxlaydigan joy yoniga qoʻymang. Intensivlik sozlanadi, klinikalar va bolalar zonalarida u past qilib qoʻyiladi. Ishlagan vaqtimiz davomida bizga allergiya boʻyicha shikoyat kelmagan.'),
    ('Qaysi biri foydaliroq: diffuzorni sotib olishmi yoki ijaragami?',
     'Bir marta toʻlaysiz: diffuzor sizniki, abonent toʻlovisiz. Kafe, ofis yoki doʻkon uchun diffuzor 1–2 oylik ijara narxiga teng. Biznes va tarmoqlar uchun sotib olish yoki ijarani hisoblab beramiz, siz tanlaysiz.'),
    ('Mening maydonimga qaysi diffuzor kerak?',
     'Smart 100 — 50–100 m², Pro 200 — 200–250 m², Pro 300 — 300–350 m², Smart 500 va Pro Hotel — 1000 m² gacha. Katta maydon uchun bir nechta diffuzor qoʻyamiz yoki Smart 500 ni ventilyatsiyaga ulaymiz.'),
    ('Diffuzorni ventilyatsiyaga ulasa boʻladimi?',
     'Ha, Smart 500 ventilyatsiya tizimiga (HVAC) ulanadi va 1000 m² gacha maydonni aromatlaydi.'),
    ('Yuridik shaxslar bilan ishlaysizmi?',
     'Ha. Shartnoma asosida ishlaymiz, biz QQS toʻlovchisimiz: QQS bilan hisob-faktura beramiz, toʻlov pul oʻtkazish orqali. Rekvizitlar va tijorat taklifini soʻrov boʻyicha yuboramiz.'),
    ('Oʻzbekiston boʻylab yetkazib berish bormi?',
     'Ha. Toshkent boʻylab Yandex orqali, viloyatlarga BTS orqali yetkazamiz. Doʻkonlarimiz Toshkent va Samarqandda.'),
    ('Qahvaxona uchun aromat bormi?',
     'Ha. Qahva aromati bor: u haqiqiy yangi qahvadek hidlanadi va koʻplab begona hidlarni bosadi.'),
    ('Qandolatxonada baribir pishiriq hidi bor, aromat nega kerak?',
     'Pishiriq har doim ham va kerakli darajada hidlanmaydi. Kirish va vitrina yonidagi qandolat aromati mehmonning ishtahasini ochadi, u bilan birga xarid qilish istagi ham uygʻonadi.'),
    ('Salondagi boʻyoq hidini aromat bilan bossa boʻladimi?',
     'Kuchli boʻyoq hidini aromat bilan bosishni maslahat bermaymiz: yashirin boʻyoq hididan bosh ogʻrishi mumkin. Avval xonani shamollating, asosiy hid ketsin, qolganini aromat yumshoq bosadi.'),
    ('Oʻzimizning eksklyuziv aromatimizni yaratsa boʻladimi?',
     'Ha, alohida buyurtma asosida koʻrib chiqamiz: butik, mehmonxona yoki tarmoq uchun. Aromatingiz qanday taassurot qoldirishi kerakligini yozing.'),
    ('Diffuzor uy uchun ham mos keladimi?',
     'Ha. Uydagi aromat kayfiyatni koʻtaradi, mehmonlarni kutib oladi va xonadonni shinamroq qiladi. Kvartira uchun odatda Smart 100 yetarli: uni dahliz, mehmonxona yoki yoʻlakka qoʻying, karavot yoniga emas.'),
    ('Sovgʻa toʻplamini buyurtma qilsa boʻladimi?',
     'Ha, sovgʻa toʻplamlarini buyurtma asosida yigʻamiz: hamkorlar, xodimlar uchun va bayramlarga.'),
    ('Diffuzorga kafolat qancha?',
     'AROMALUX diffuzorlariga kafolat 12 oy.'),
    ('Moy namlagich yoki tayoqchali diffuzorga mos keladimi?',
     'Yoʻq. AROMALUX moylari sovuq diffuziyali avtomatik diffuzorlar uchun ishlab chiqilgan. Ultratovushli namlagich va tayoqchalar uchun ular mos emas.'),
]

_OBJ_TXT = {
    'obj-tehnika': ('Maishiy texnika doʻkoni', 'Savdo zaliga kirishda Pro 200'),
    'obj-restoran': ('Restoran', 'Zalda va bar yonida aromat'),
    'obj-zal': ('Konferens-zal', 'Sahna yonida Pro 300'),
    'obj-detskij': ('Bolalar doʻkoni', 'Butun qavatga yumshoq aromat'),
}
OBJECTS = [(k, *_OBJ_TXT[k]) for k, _, _ in _OBJ_RU]

_QB_TXT = {
    'hotel': ('Mehmonxona', 'Lobbi ventilyatsiya orqali (Smart 500) yoki Pro Hotel, yoʻlaklarda Pro 200 yoki Pro 300. Barcha zonalarda bitta firma aromati.'),
    'cafe': ('Kafe va restoran', 'Kirish, vitrina va kassa yonida shirin notalar. Zalda taomlar bilan bahslashmasligi uchun yengil aromat.'),
    'salon': ('Salon va spa', 'Resepshn va kutish zonasida firma aromati, kabinetlarda yumshoqroq. Baland musiqa va kuchli aromatni birga ishlatmang.'),
    'office': ('Ofis va bank', 'Ish zonalarida tetiklashtiruvchi aromatlar va past intensivlik. Ogʻir sharqona aromatlarni VIP zona uchun qoldiring.'),
    'clinic': ('Klinika', 'Faqat yengil aromatlar va past intensivlik. Shirin va ogʻir sharqona notalarsiz.'),
    'shop': ('Doʻkon va savdo markazi', 'Katta zallar ventilyatsiya orqali (Smart 500), boʻlimlarda «mavzuli» aromatli alohida diffuzorlar.'),
    'boutique': ('Butik', 'Tarmoqning barcha doʻkonlarida bitta firma aromati. Kiyinish xonalarida oʻsha aromat, lekin kuchsizroq.'),
    'fitness': ('Fitnes', 'Resepshnda firma aromati, trenajyor zalida sitrus, kiyinish xonalarida dengiz yangiligi.'),
    'edu': ('Oʻquv markazi', 'Auditoriyalarda tetiklashtiruvchi sitrus va oʻtli notalar, xollda yumshoq firma aromati.'),
}
QUIZ_BIZ = [dict(b, name=_QB_TXT[b['id']][0], tip=_QB_TXT[b['id']][1]) for b in _QB_RU]
_QM_TXT = {'fresh': 'Yangilik va tetiklik', 'calm': 'Xotirjamlik va tozalik', 'cozy': 'Qulaylik va iliqlik', 'status': 'Maqom va hashamat'}
QUIZ_MOODS = [dict(m, name=_QM_TXT[m['id']]) for m in _QM_RU]
QUIZ_AREAS = [(v, ('1000 m² dan ortiq' if v > 1000 else '%d m² gacha' % v)) for v, _ in _QA_RU]

_KIND = {'отель': 'mehmonxona', 'ресторан': 'restoran', 'автосалон': 'avtosalon'}
_NAME = {'Узнацбанк (NBU)': 'Milliy bank (NBU)', 'Ташкентский архитектурно-строительный институт': 'Toshkent arxitektura-qurilish instituti',
         'Dr. Shirin Atakhan, стоматология': 'Dr. Shirin Atakhan, stomatologiya',
         'Банковско-финансовая академия': 'Bank-moliya akademiyasi', "Ko'hna Chig'atoy, семейный ресторан": "Ko'hna Chig'atoy oilaviy restorani",
         'China House, строительная компания': 'China House qurilish kompaniyasi', 'MAFF, ламинат и паркет': 'MAFF, laminat va parket'}
CLIENTS = [dict(k, name=_NAME.get(k['name'], k['name']), kind=_KIND.get(k.get('kind'), k.get('kind'))) for k in _CLIENTS_RU]

# Strings used directly in the templates and in build.py. Key = the Russian text in the template.
T = {
    # base
    'Перейти к содержанию': 'Asosiy qismga oʻtish',
    'Черновик сайта для согласования. Не опубликован на aromalux.uz.': 'Kelishish uchun sayt qoralamasi. aromalux.uz da eʼlon qilinmagan.',
    'AROMALUX, на главную': 'AROMALUX, bosh sahifaga',
    'Меню': 'Menyu',
    'Написать': 'Yozish',
    'Открыть меню': 'Menyuni ochish',
    'Ароматизация помещений для бизнеса в Ташкенте и Самарканде с %s года. Диффузоры и масла AROMALUX, подбор аромата и установка.':
        'Toshkent va Samarqandda %s-yildan beri biznes uchun xonalarni aromatlash. AROMALUX diffuzorlari va moylari, aromat tanlash va oʻrnatish.',
    'Связь': 'Aloqa',
    'Точки': 'Doʻkonlar',
    'Аромамаркетинг для бизнеса': 'Biznes uchun aromamarketing',
    '© %s ООО «MULTI SPRAY PRODUCTION», ИНН 306217870': '© %s «MULTI SPRAY PRODUCTION» MChJ, STIR 306217870',
    'Товарный знак AROMALUX, свидетельство MGU 56875': 'AROMALUX tovar belgisi, MGU 56875 guvohnomasi',
    'Написать в Telegram': 'Telegramga yozish',
    # home: hero
    'Ароматизация помещений · Ташкент и Самарканд': 'Xonalarni aromatlash · Toshkent va Samarqand',
    'Фирменный аромат для вашего бизнеса': 'Biznesingiz uchun firma aromati',
    'Платите один раз: диффузор ваш, без абонентской платы': 'Bir marta toʻlaysiz: diffuzor sizniki, abonent toʻlovisiz',
    'Подберём аромат и аромадиффузор под площадь вашего кафе, отеля, офиса или магазина, привезём и установим. Диффузоры от %s сум.':
        'Kafe, mehmonxona, ofis yoki doʻkoningiz maydoniga mos aromat va aromadiffuzor tanlaymiz, olib kelib oʻrnatamiz. Diffuzorlar %s soʻmdan.',
    'До 5 пробников по 1 г бесплатно': '5 tagacha 1 g li namuna bepul',
    'Гарантия 12 месяцев': 'Kafolat 12 oy',
    'Доставка по Узбекистану': 'Oʻzbekiston boʻylab yetkazib berish',
    'Подобрать аромат': 'Aromat tanlash',
    'Работаем с %s года': '%s-yildan beri ishlaymiz',
    'Диффузор AROMALUX в нише интерьера': 'Interyer tokchasidagi AROMALUX diffuzori',
    'до 1000 м²': '1000 m² gacha',
    'один диффузор через вентиляцию': 'ventilyatsiya orqali bitta diffuzor', 'до 250 м²': '250 m² gacha', 'диффузор Pro 200': 'Pro 200 diffuzori',
    'Диффузор AROMALUX Pro 200 в нише интерьера': 'Interyer tokchasidagi AROMALUX Pro 200 diffuzori',
    # quiz
    'Подбор за 30 секунд': '30 soniyada tanlash',
    'Какой аромат и диффузор вам подойдут': 'Sizga qaysi aromat va diffuzor mos keladi',
    'Выберите тип бизнеса, площадь и настроение. Отправьте результат нам в Telegram, и мы подготовим пробники.':
        'Biznes turi, maydon va kayfiyatni tanlang. Natijani bizga Telegramda yuboring, namunalarni tayyorlab qoʻyamiz.',
    '1. Ваш бизнес': '1. Biznesingiz',
    '2. Площадь': '2. Maydon',
    '3. Настроение': '3. Kayfiyat',
    'Точкой отмечены настроения, которые подходят вашему бизнесу.': 'Nuqta bilan biznesingizga mos kayfiyatlar belgilangan.',
    'Ваш вариант': 'Sizning variantingiz',
    'Диффузор AROMALUX': 'AROMALUX diffuzori',
    'Ароматы для пробы': 'Sinab koʻrish uchun aromatlar',
    'Узнать цену': 'Narxni bilish',
    'Здравствуйте! Хочу узнать цену. Мой бизнес и площадь: ': 'Assalomu alaykum! Narxni bilmoqchiman. Biznesim va maydon: ',
    'Подробнее →': 'Batafsil →',
    # clients
    'Нам доверяют': 'Bizga ishonishadi',
    'Наши клиенты': 'Mijozlarimiz',
    'Банки, отели, рестораны и кондитерские, учебные центры, клиники и магазины по всему Узбекистану.':
        'Oʻzbekiston boʻylab banklar, mehmonxonalar, restoran va qandolatxonalar, oʻquv markazlari, klinikalar va doʻkonlar.',
    # steps
    'Как мы работаем': 'Qanday ishlaymiz',
    'От пробника до аромата в зале': 'Namunadan zaldagi aromatgacha',
    # prices
    'Цены': 'Narxlar',
    'Диффузоры от %s сум': 'Diffuzorlar %s soʻmdan',
    'Цена зависит от площади помещения. Для больших объектов с подключением к вентиляции сначала осматриваем объект, затем подбираем диффузоры.':
        'Narx xona maydoniga bogʻliq. Ventilyatsiyaga ulanadigan katta obyektlarda avval obyektni koʻramiz, keyin diffuzorlarni tanlaymiz.',
    'Заказать осмотр': 'Koʻrikka buyurtma',
    'Узнать цену': 'Narxni bilish',
    # diffuser gallery (26.11.2026)
    'Белый корпус': 'Oq korpus',
    'Открытый: флакон для масла внутри': 'Ochiq holda: ichida moy flakoni',
    'Комплект и коробка': 'Toʻplam va quti',
    'Чёрный корпус': 'Qora korpus',
    'Чёрный, открытый': 'Qora, ochiq holda',
    'Чёрный: комплект и коробка': 'Qora: toʻplam va quti',
    'Открытый: панель с экраном и флакон, рядом коробка': 'Ochiq holda: ekranli panel va flakon, yonida quti',
    'Белый, открытый': 'Oq, ochiq holda',
    'Вид спереди': 'Old tomondan',
    'Вид под углом': 'Burchak ostidan',
    'Открытый: флакон 450 мл': 'Ochiq holda: 450 ml flakon',
    'Открытый, панель управления': 'Ochiq holda, boshqaruv paneli',
    'Комплект': 'Toʻplam',
    'Открытый: бак 800 мл': 'Ochiq holda: 800 ml bak',
    'Комплект: шланг для вентиляции': 'Toʻplam: ventilyatsiya uchun shlang',
    'Чёрный: комплект': 'Qora: toʻplam',
    'Серебристый корпус': 'Kumushrang korpus',
    'В интерьере': 'Interyerda',
    'Чёрный: комплект, флакон и пульт': 'Qora: toʻplam, flakon va pult',
    'Серебристый: флакон для масла вынимается': 'Kumushrang: moy flakoni chiqariladi',
    'Серебристый: комплект с пультом': 'Kumushrang: pult bilan toʻplam',
    'Вид сбоку': 'Yon tomondan',
    'Подсветка и кнопки управления': 'Yoritish va boshqaruv tugmalari',
    'Без крышки: флакон с маслом внутри': 'Qopqogʻisiz: ichida moy flakoni',
    'Увеличить фото': 'Rasmni kattalashtirish',
    'Пробники аромамасел AROMALUX': 'AROMALUX aroma moylari namunalari', 'Фото пробников': 'Namunalar rasmi',
    'Четыре пробника по 1 г: Vanilla Noir, Dubai Chocolate, Vanilla Cake, Bakery': 'Toʻrtta 1 g li namuna: Vanilla Noir, Dubai Chocolate, Vanilla Cake, Bakery',
    'Набор пробников по 1 г в пакете': 'Paketdagi 1 g li namunalar toʻplami',
    'Пробники по 1 грамму': '1 grammli namunalar',
    'Небольшие стеклянные флаконы, чтобы познакомиться с ароматом до покупки. Для заправки диффузора нужны флаконы 100 или 200 г.':
        'Sotib olishdan oldin aromat bilan tanishish uchun kichik shisha flakonlar. Diffuzorni toʻldirish uchun 100 yoki 200 g li flakonlar kerak.',
    'В каждом пробнике 1 г аромамасла': 'Har bir namunada 1 g aroma moy',
    'Количество зависит от категории ароматов': 'Soni aromat toifasiga bogʻliq',
    'Фото аромамасла': 'Aroma moy rasmi',
    'Фирменные флаконы 100 и 200 г': 'Brendli flakonlar: 100 va 200 g',
    'Масла AROMALUX продаём в фирменной упаковке: флаконы 100 г и 200 г. Цена от %s сум за 100 г, зависит от категории аромата.':
        'AROMALUX moylarini brendli qadoqda sotamiz: 100 g va 200 g flakonlar. Narxi 100 g uchun %s soʻmdan, aromat toifasiga bogʻliq.',
    'Здравствуйте! Сколько стоит аромамасло AROMALUX? Аромат и объём (100 г или 200 г): ':
        'Assalomu alaykum! AROMALUX aroma moyi qancha turadi? Aromat va hajmi (100 g yoki 200 g): ',
    'Флакон 200 г в фирменной коробке': '200 g flakon brendli qutida',
    'Флакон 100 г': 'Flakon 100 g',
    'Флакон 200 г': 'Flakon 200 g',
    'Фирменная коробка AROMALUX': 'AROMALUX brendli qutisi',
    'Коробка сзади: как применять и хранить': 'Qutining orqa tomoni: qoʻllash va saqlash',
    'Предыдущее фото': 'Oldingi rasm',
    'Следующее фото': 'Keyingi rasm',
    'Закрыть': 'Yopish',
    'Фото диффузора': 'Diffuzor rasmi',
    'Масла AROMALUX от %s сум за 100 г, цена зависит от категории аромата. На 100 м² в среднем уходит 50–100 г в месяц.': 'AROMALUX moylari 100 g uchun %s soʻmdan, narx aromat toifasiga bogʻliq. 100 m² ga oyiga oʻrtacha 50–100 g ketadi.',
    'Для компаний, банков и сетей': 'Kompaniyalar, banklar va tarmoqlar uchun',
    'Работаем по договору': 'Shartnoma asosida ishlaymiz',
    'Мы плательщики НДС, счёт-фактура с НДС': 'Biz QQS toʻlovchisimiz, QQS bilan hisob-faktura',
    'Оплата перечислением': 'Pul oʻtkazish orqali toʻlov',
    'Реквизиты и КП по запросу': 'Rekvizitlar va tijorat taklifi soʻrov boʻyicha',
    'Покупка или аренда, выбираете вы': 'Sotib olish yoki ijara, siz tanlaysiz',
    'Запросить КП': 'Tijorat taklifini soʻrash',
    # objects
    'Наши объекты': 'Obyektlarimiz',
    'Диффузоры AROMALUX у клиентов': 'Mijozlardagi AROMALUX diffuzorlari',
    # models
    'Диффузоры AROMALUX': 'AROMALUX diffuzorlari',
    'Аромадиффузоры под вашу площадь': 'Maydoningizga mos aromadiffuzorlar',
    'Холодная диффузия: масло распыляется в мелкий туман без нагрева. Гарантия на все модели 12 месяцев.':
        'Sovuq diffuziya: moy qizdirilmasdan mayda tumanga aylanib purkaladi. Barcha modellarga kafolat 12 oy.',
    'Есть и': 'Yana bor:',
    ', диффузор для автомобиля.': ', avtomobil uchun diffuzor.',
    'Спросить в Telegram →': 'Telegramda soʻrash →',
    # aromas
    'Аромамасла AROMALUX': 'AROMALUX aromamoylari',
    '6 семейств ароматов': '6 aromat oilasi',
    'Что вызывает каждое семейство и где его применяют. Дадим до 5 пробников по 1 г бесплатно, количество зависит от категории ароматов.':
        'Har bir oila qanday his uygʻotadi va qayerda ishlatiladi. 5 tagacha 1 g li namunani bepul beramiz, soni aromat toifasiga bogʻliq.',
    'Эффект': 'Taʼsiri',
    'Где': 'Qayerda',
    # industries
    'Для бизнеса': 'Biznes uchun',
    'Аромат под вашу отрасль': 'Sohangizga mos aromat',
    'Какие ароматы используют в мировой практике, что это даёт и какой диффузор поставить. Подробно на странице «Для бизнеса».':
        'Jahon amaliyotida qaysi aromatlar ishlatiladi, bu nima beradi va qaysi diffuzorni qoʻyish kerak. Batafsil «Biznes uchun» sahifasida.',
    'Ароматы и исследования →': 'Aromatlar va tadqiqotlar →',
    # research
    'Почему это работает': 'Nega bu ishlaydi',
    'Что говорят исследования': 'Tadqiqotlar nima deydi',
    'Обоняние напрямую связано с центрами эмоций и памяти. Поэтому аромат меняет настроение гостей и их поведение, даже когда его почти не замечают.':
        'Hid bilish his-tuygʻu va xotira markazlari bilan bevosita bogʻliq. Shuning uchun aromat, hatto deyarli sezilmasa ham, mehmonlarning kayfiyati va xulqini oʻzgartiradi.',
    'Цифры из рецензируемых научных журналов. Результат в конкретном бизнесе зависит от формата, аромата, площади и интенсивности: это ориентир, а не гарантия.':
        'Raqamlar taqriz qilinadigan ilmiy jurnallardan olingan. Muayyan biznesdagi natija format, aromat, maydon va intensivlikka bogʻliq: bu kafolat emas, moʻljal.',
    # faq / contacts / cta
    'Вопросы': 'Savollar',
    'Частые вопросы': 'Koʻp beriladigan savollar',
    'Контакты': 'Kontaktlar',
    'Приходите понюхать ароматы': 'Aromatlarni hidlab koʻrishga keling',
    'В наших точках можно попробовать все ароматы и посмотреть диффузоры в работе.':
        'Doʻkonlarimizda barcha aromatlarni sinab koʻrish va diffuzorlarni ishlayotganini koʻrish mumkin.',
    'Google Карты': 'Google Xaritalar',
    'Яндекс Карты': 'Yandex Xaritalar',
    'Телефон': 'Telefon',
    'Попробуйте аромат у себя бесплатно': 'Aromatni oʻzingizda bepul sinab koʻring',
    'Напишите, какой у вас бизнес и площадь. Дадим до 5 пробников по 1 г и подберём диффузор.':
        'Biznesingiz va maydoningizni yozing. 5 tagacha 1 g li namuna beramiz va diffuzor tanlaymiz.',
    'Подобрать онлайн': 'Onlayn tanlash',
    # quiz (site.js)
    'Площадь: ': 'Maydon: ',
    '. Для больших объектов сначала осмотр.': '. Katta obyektlar uchun avval koʻrik.',
    'Через вентиляцию или несколько диффузоров. Сначала осмотрим объект.': 'Ventilyatsiya orqali yoki bir nechta diffuzor. Avval obyektni koʻramiz.',
    'Подробнее: ': 'Batafsil: ',
    'Здравствуйте! Хочу подобрать аромат. Бизнес: ': 'Assalomu alaykum! Aromat tanlamoqchiman. Biznes: ',
    ', площадь: ': ', maydon: ',
    ', настроение: ': ', kayfiyat: ',
    '. На сайте предложили ': '. Saytda taklif qilishdi: ',
    ' и ': ' va ',
    # Telegram prefill texts
    'Здравствуйте! Хочу подобрать аромат для бизнеса.': 'Assalomu alaykum! Biznesim uchun aromat tanlamoqchiman.',
    'Здравствуйте! Хочу получить пробники ароматов. Мой бизнес и площадь: ': 'Assalomu alaykum! Aromat namunalarini olmoqchiman. Biznesim va maydon: ',
    'Здравствуйте! Мы юрлицо, хотим получить коммерческое предложение. Компания, объект и площадь: ':
        'Assalomu alaykum! Biz yuridik shaxsmiz, tijorat taklifini olmoqchimiz. Kompaniya, obyekt va maydon: ',
    'Здравствуйте! Хочу заказать осмотр объекта для ароматизации (%s). Адрес и площадь: ':
        'Assalomu alaykum! Aromatlash uchun obyekt koʻrigiga buyurtma bermoqchiman (%s). Manzil va maydon: ',
    'Здравствуйте! Сколько стоит ароматизация помещения %s (%s)?': 'Assalomu alaykum! %s xonani aromatlash qancha turadi (%s)?',
    'Здравствуйте! Сколько стоит диффузор %s? Площадь моего помещения: ': 'Assalomu alaykum! %s diffuzori qancha turadi? Xonamning maydoni: ',
    'Здравствуйте! Сколько стоит диффузор %s для автомобиля? Сколько машин: ': 'Assalomu alaykum! Avtomobil uchun %s diffuzori qancha turadi? Mashinalar soni: ',
    'Здравствуйте! Хочу подобрать аромат. Бизнес: %s. Площадь примерно: ': 'Assalomu alaykum! Aromat tanlamoqchiman. Biznes: %s. Maydon taxminan: ',
    # biznes page
    'Отрасли': 'Sohalar',
    'Разделы страницы': 'Sahifa boʻlimlari',
    'Другие ниши': 'Boshqa yoʻnalishlar',
    'Основы': 'Asoslar',
    '6 правил профессионалов': 'Mutaxassislarning 6 qoidasi',
    'В мировой практике': 'Jahon amaliyotida',
    'Ароматы AROMALUX': 'AROMALUX aromatlari',
    'Что даёт': 'Nima beradi',
    'Совет по зонам.': 'Zonalar boʻyicha maslahat.',
    'Диффузоры:': 'Diffuzorlar:',
    'Подобрать для меня': 'Men uchun tanlash',
    'Аромат по сегменту': 'Segment boʻyicha aromat',
    'Сегмент': 'Segment',
    'Ниша': 'Yoʻnalish',
    'Что используют': 'Nima ishlatiladi',
    'Чего избегать': 'Nimadan qochish kerak',
    'Частые ошибки': 'Koʻp uchraydigan xatolar',
    'Подберём аромат под ваш бизнес': 'Biznesingizga mos aromat tanlaymiz',
    'Дадим до 5 пробников по 1 г бесплатно. Для больших объектов сначала осмотрим помещение.':
        '5 tagacha 1 g li namunani bepul beramiz. Katta obyektlarda avval xonani koʻrib chiqamiz.',
    'Источники': 'Manbalar',
    'Исследования': 'Tadqiqotlar',
    'Все цифры на этой странице взяты из рецензируемых научных журналов. Результат в конкретном бизнесе зависит от формата, аромата, площади и интенсивности: это ориентир, а не гарантия.':
        'Ushbu sahifadagi barcha raqamlar taqriz qilinadigan ilmiy jurnallardan olingan. Muayyan biznesdagi natija format, aromat, maydon va intensivlikka bogʻliq: bu kafolat emas, moʻljal.',
    'Аромамаркетинг для бизнеса: что работает в мировой практике': 'Biznes uchun aromamarketing: jahon amaliyotida nima ishlaydi',
    'Русский': 'Русский',
}

TITLE_HOME = 'Xonalarni aromatlash Toshkent va Samarqandda | AROMALUX'
DESC_HOME = ('Biznes uchun xonalarni aromatlash: AROMALUX diffuzorlari 550 000 soʻmdan, 50–1000 m², aromat tanlash, '
             '5 tagacha bepul namuna, 12 oy kafolat. Toshkent va Samarqand.')
TITLE_BIZ = 'Biznes uchun aromamarketing: mehmonxona, kafe, butik va ofis aromatlari | AROMALUX'
DESC_BIZ = ('Jahon amaliyotida mehmonxonalar, kafelar, salonlar, klinikalar, ofislar va butiklar qaysi aromatlardan foydalanadi, '
            'tadqiqotlarga koʻra bu nima beradi va qaysi AROMALUX diffuzorini tanlash kerak.')

_REV_TXT = {
    63: ('Yuriy, mehmonxona operatsion menejeri',
         'AROMALUX ga hamkorlik uchun rahmat: mahsulot sifati, texnik yordam va fikr-mulohaza uchun. Tavsiya qilaman.'),
    43: ('BIBINOR veterinariya klinikasi',
         'Mijozlarimiz noxush hidga chidab turolmaydi. AROMALUX jamoasi oʻzi kelib, mos diffuzorni oʻrnatib berdi.'),
    74: ('Xaridor, ofis va uy',
         'Diffuzorni ofis uchun olgandim, endi uyga olib ketdim: juda yoqimli hid. Ish vaqtini telefondan sozlayman.'),
    73: ('Bloger @nazarovas_blog',
         'Uyda yaxshi doʻkonlardagidek hid boʻlishini orzu qilardim. AROMALUX diffuzorini topdim: hidi yoqimli va uzoq turadi.'),
    96: ('Xaridor, Oʻzbekiston boʻylab yetkazib berish',
         'Buyurtmani oldim, kayfiyatim zoʻr: hidi toʻyingan va yoqimli.'),
}
from content_ru import REVIEWS as _REV_RU  # noqa: E402
REVIEWS = [dict(r, who=_REV_TXT[r['post']][0], text=_REV_TXT[r['post']][1]) for r in _REV_RU]
T.update({
    'Пауза': 'Pauza', 'Продолжить': 'Davom ettirish',
    'Каталог ароматов': 'Aromatlar katalogi',
    'AROMALUX в Самарканде': 'Samarqanddagi AROMALUX',
    'Семейства ароматов': 'Aromat oilalari',
    'Ноты': 'Notalar',
    'Хочу пробник': 'Namuna olmoqchiman',
    'Не знаете, какой выбрать?': 'Qaysi birini tanlashni bilmayapsizmi?',
    'Расскажите о помещении, подберём 3–5 ароматов и дадим пробники по 1 г бесплатно.': 'Xonangiz haqida aytib bering, 3–5 ta aromat tanlab, 1 g li namunalarni bepul beramiz.',
    'Узнать цену': 'Narxni bilish',
    'Здравствуйте! Хочу узнать цену. Мой бизнес и площадь: ': 'Assalomu alaykum! Narxni bilmoqchiman. Biznesim va maydon: ',
    'Масла для автоматических диффузоров, без воды и спирта. От %s сум за 100 г, на 100 м² уходит примерно 50–100 г в месяц. Дадим до 5 пробников по 1 г бесплатно.':
        'Avtomatik diffuzorlar uchun moylar, suv va spirtsiz. 100 g uchun %s soʻmdan, 100 m² ga oyiga taxminan 50–100 g ketadi. 5 tagacha 1 g li namunani bepul beramiz.',
    'Здравствуйте! Хочу пробник аромата %s. Мой бизнес и площадь: ': 'Assalomu alaykum! %s aromati namunasini olmoqchiman. Biznesim va maydoni: ',
    'Каталог ароматов AROMALUX: аромамасла для диффузоров | AROMALUX': 'AROMALUX aromatlar katalogi: diffuzorlar uchun aromamoylar | AROMALUX',
    '19 ароматов AROMALUX для бизнеса и дома: свежие и цветочные, древесные и восточные, сладкие и десертные. Ноты, где подходят, пробники бесплатно.':
        'Biznes va uy uchun 19 ta AROMALUX aromati: yangi va gulli, yogʻochli va sharqona, shirin va desertli. Notalar, qayerga mos, bepul namunalar.',
    'Весь каталог: 19 ароматов с нотами': 'Toʻliq katalog: notalari bilan 19 ta aromat',
    'Подробнее о точке в Самарканде': 'Samarqanddagi nuqta haqida batafsil',
    'Отзывы': 'Fikrlar',
    'Что говорят клиенты': 'Mijozlar nima deydi',
    'Коротко пересказали видеоотзывы из нашего Telegram-канала. Полные видео по ссылке.': 'Telegram-kanalimizdagi video fikrlarni qisqacha bayon qildik. Toʻliq videolar havolada.',
    'Смотреть видео →': 'Videoni koʻrish →',
})
