"""Тема №2 плана: что такое аромамаркетинг и как запах влияет на покупки, с отдельным блоком
«Какой запах увеличивает продажи» (порядок тем под вопросы из Google, решение владельца 22.12.2026).

Исследования только из SOURCES раздела «Для бизнеса» (src/content_biznes_ru.py, DOI проверены 23.11.2026)
и одно повторное исследование McGrath и др. (2016), чтобы честно показать, что эффект есть не всегда.
Адреса источников записаны в описании PR. Цифры те же, что уже стоят на сайте (главная и /biznes/).
"""

ARTICLE = {
    'slug': 'aromamarketing-chto-eto',
    'date': '2026-12-28',
    'keywords': {
        'ru': ['аромамаркетинг', 'аромамаркетинг что это', 'какой запах увеличивает продажи', 'ароматизация для бизнеса',
               'как запах влияет на покупки', 'аромамаркетинг исследования'],
        'uz': ['aromamarketing', 'aromamarketing nima', 'qaysi hid savdoni oshiradi', 'biznes uchun aromatlash',
               'hid xaridga qanday taʼsir qiladi'],
    },
    'see': ['biznes', 'aromaty', 'diffuzory'],
    'ru': dict(
        title='Аромамаркетинг: что это и как запах влияет на покупки',
        desc='Что такое аромамаркетинг простыми словами, что показали исследования о запахе и покупках и какой аромат '
             'на самом деле помогает продавать. Таблица по опытам.',
        crumb='Что такое аромамаркетинг',
        h1='Аромамаркетинг: что это и как запах влияет на покупки',
        lead='Аромамаркетинг звучит как модное слово, но за ним стоят десятки лет опытов в магазинах, ресторанах и отелях. '
             'Объясняем простыми словами, что это такое, как запах влияет на решения покупателей и какой аромат '
             'на самом деле помогает продавать.',
        short=[
            'Аромамаркетинг это фирменный аромат в помещении бизнеса: гостям приятнее, бренд лучше запоминается, клиенты дольше остаются.',
            'По сводке 671 результата экспериментов, при приятном аромате оценки, время в зале и покупки растут в среднем на 3–15%.',
            'Универсального «продающего» запаха нет. Работает приятный и простой аромат, который подходит к товару и месту.',
            'Аромат должен быть фоном. Слишком сильный запах раздражает и работает против бизнеса.',
        ],
        body=[
            ('h2', 'Что такое аромамаркетинг простыми словами'),
            ('p', 'Аромамаркетинг, или ароматизация для бизнеса, это когда в магазине, кафе, отеле или офисе специально поддерживают '
                  'выбранный аромат. Не для того, чтобы перебить неприятный запах, а чтобы помещение вызывало нужное чувство: '
                  'уют в кафе, свежесть в салоне, спокойствие в клинике, ощущение «дорого» в бутике.'),
            ('p', 'Аромат подбирают под формат и гостей, а потом держат одинаковым месяцами. Так он становится частью бренда, '
                  'как логотип или музыка в зале. Распыляет его аромадиффузор по графику, а в больших залах аромат подают '
                  'через вентиляцию.'),
            ('p', 'Главное отличие от освежителя воздуха: освежитель включают, когда запах уже мешает. Аромамаркетинг работает '
                  'постоянно и тихо. Гость не задумывается о запахе, ему просто приятно находиться в этом месте.'),

            ('h2', 'Как запах влияет на покупки: что показали исследования'),
            ('p', 'Об аромамаркетинге пишут много громких слов, поэтому мы опираемся только на опыты из рецензируемых научных '
                  'журналов. Вот что в них измерили.'),
            ('ul', [
                '**Оценки, время и покупки.** Исследователи Roschk и Hosseinpour свели вместе 671 результат экспериментов '
                '(Journal of Marketing, 2020). При приятном аромате клиенты в среднем на 3–15% выше оценивают место, '
                'дольше в нём остаются и больше покупают.',
                '**Время в зале.** В супермаркете с ароматом дыни покупатели провели 14,2 минуты вместо 11,2 и выше оценили '
                'магазин (Leenders и коллеги, 2019).',
                '**Средний чек.** Во французском ресторане с ароматом лаванды гости сидели дольше и тратили в среднем 21,1 € '
                'вместо 17,5 €. Аромат лимона заметного эффекта не дал (Guéguen и Petr, 2006).',
                '**Память о бренде.** В опытах Morrin и Ratneshwar (Journal of Marketing Research, 2003) люди, которые '
                'рассматривали марки при приятном аромате, через сутки лучше вспоминали и узнавали их. Аромат удерживал '
                'внимание: участники дольше смотрели на товары.',
                '**Настроение.** В торговом центре приятный аромат улучшал настроение покупателей и их отношение к месту, '
                'а через это влиял на траты (Chebat и Michon, 2003).',
            ]),
            ('tip', 'Аромат не заменяет хороший товар, сервис и честную цену. Он усиливает впечатление, которое у гостя уже складывается.'),

            ('h2', 'Какой запах увеличивает продажи'),
            ('p', 'Это самый частый вопрос об аромамаркетинге. Короткий ответ: одного «продающего» запаха нет. В исследованиях '
                  'продажи росли не от какой-то особой ноты, а когда аромат отвечал четырём условиям.'),
            ('steps', [
                ('Подходит к товару', 'Ваниль в женском отделе и «мужской» аромат в мужском подняли продажи одежды, а аромат '
                                      '«не того» отдела работал хуже (Spangenberg и коллеги, 2006). В книжном магазине с запахом '
                                      'шоколада покупатели внимательнее рассматривали книги, особенно кулинарные и любовные '
                                      'романы (Doucé и коллеги, 2013).'),
                ('Простой и понятный', 'В магазине с простым ароматом покупатели тратили примерно на 20% больше. Сложная смесь '
                                       'из нескольких нот эффекта не дала (Herrmann и коллеги, 2013).'),
                ('Тёплый или свежий по задаче', 'Тёплые ароматы, например ваниль и корица, подталкивали покупателей к более '
                                                'дорогим, престижным товарам (Madzharov и коллеги, Journal of Marketing, 2015). '
                                                'Свежие ароматы мы советуем туда, где важны чистота и бодрость: в салоны, офисы, фитнес.'),
                ('В тон музыке', 'Когда спокойный аромат звучал вместе с медленной музыкой, а бодрый с быстрой, покупатели '
                                 'выше оценивали магазин и чаще покупали не по списку (Mattila и Wirtz, 2001).'),
            ]),
            ('p', 'Поэтому вопрос «какой запах увеличивает продажи» лучше задать иначе: какой аромат подходит именно вашему '
                  'товару и вашим гостям. Вот что помогло в опытах:'),
            ('table', dict(cls='cmp', cols=['Где', 'Какой аромат', 'Что изменилось'], rows=[
                ['Ресторан', 'Лаванда', '**Средний чек 21,1 € вместо 17,5 €**'],
                ['Супермаркет', 'Дыня', '**14,2 минуты в магазине вместо 11,2**'],
                ['Магазин одежды', 'Ваниль у женщин, «мужской» аромат у мужчин', '**Выше оценки и продажи**'],
                ['Магазин для дома', 'Один простой аромат вместо смеси', '**Траты примерно на 20% больше**'],
                ['Книжный магазин', 'Шоколад', '**Внимательнее смотрели книги, особенно кулинарные**'],
            ])),
            ('p', 'Эффект есть не всегда. Например, повторный опыт с запахом шоколада в книжном магазине в Канаде прибавки '
                  'продаж не показал (McGrath и коллеги, SpringerPlus, 2016). Поэтому аромат лучше проверить у себя: возьмите '
                  'пробники и пару недель понаблюдайте за гостями и продажами.'),

            ('h2', 'Как начать: аромамаркетинг по шагам'),
            ('ol', [
                '**Задача.** Решите, что должно измениться: гости чаще заходят с улицы, дольше сидят, лучше запоминают бренд, '
                'не замечают посторонних запахов.',
                '**Аромат под формат.** Сладкие ноты кофе и выпечки для кафе, белый чай и бергамот для отеля, мягкие лёгкие '
                'ароматы для клиники. Подборки по отраслям есть в разделе [Для бизнеса](biznes), все ноты в '
                '[каталоге ароматов](aromaty).',
                '**Пробники.** Мы даём до 5 пробников по 1 г бесплатно: оцените ароматы у себя в зале, а не по описанию.',
                '**Диффузор по площади.** Модель выбирают по площади и высоте потолков: читайте, '
                '[как выбрать аромадиффузор](st-kak-vybrat-aromadiffuzor). Большие залы ароматизируют через вентиляцию.',
                '**Настройка.** Интенсивность и график подстраивают под поток людей. Аромат должен быть фоном, а не облаком.',
                '**Один аромат надолго.** Узнаваемость строится месяцами. Выберите фирменный аромат и держитесь его.',
            ]),

            ('h2', 'Ошибки, из-за которых аромат не работает'),
            ('ul', [
                '**Слишком сильно.** Гость должен почувствовать атмосферу, а не облако духов.',
                '**Аромат «не про вас».** Сладкий запах в мужском бутике или тяжёлый восточный в клинике работает против бизнеса.',
                '**Сложная смесь.** Понятный аромат продаёт лучше, чем «всё сразу».',
                '**Всё громко сразу.** Громкая музыка, сильный запах и яркий свет вместе утомляют, а не радуют.',
            ]),

            ('h2', 'Где аромамаркетинг работает лучше всего'),
            ('p', 'Там, где гость проводит время и выбирает: в [кафе и ресторанах](ind-kafe), [отелях](ind-oteli), '
                  '[магазинах и ТРЦ](ind-magaziny), [салонах красоты](ind-salony). В [офисах](ind-ofisy) аромат встречает '
                  'клиентов на ресепшене, в [клиниках](ind-kliniki) помогает пациентам спокойнее ждать приёма. На каждой '
                  'странице есть ароматы, которые используют в мировой практике, и подходящая модель диффузора.'),
            ('tip', 'Напишите нам в Telegram, чем вы занимаетесь и какая у вас площадь. Подскажем аромат под ваш формат и дадим '
                    'до 5 пробников по 1 г бесплатно.'),
        ],
        faq=[
            ('Что такое аромамаркетинг простыми словами?',
             'Это фирменный аромат в помещении бизнеса, который поддерживают постоянно и фоном. Он делает место приятнее, '
             'помогает запомнить бренд и задержать гостей.'),
            ('Какой запах увеличивает продажи?',
             'Универсального нет. В исследованиях продажи росли, когда аромат был приятным, простым и подходил к товару: '
             'лаванда в ресторане, дыня в супермаркете, ваниль в женском отделе магазина одежды. Тёплые ароматы, например '
             'ваниль и корица, подталкивали к более дорогим покупкам. Аромат лучше проверить у себя с пробниками.'),
            ('Работает ли аромамаркетинг на самом деле?',
             'По сводке 671 результата экспериментов, при приятном аромате оценки, время в зале и покупки растут в среднем '
             'на 3–15%. Но эффект есть не в каждом опыте и зависит от того, насколько аромат подходит месту. Он усиливает '
             'хороший сервис, но не заменяет его.'),
            ('Подходит ли аромамаркетинг маленькому бизнесу?',
             'Да. Кафе, салону или бутику до 100 м² обычно хватает одного диффузора на зал, например Smart 100. '
             'Начать можно с бесплатных пробников, чтобы выбрать аромат.'),
            ('Не будет ли запах мешать гостям?',
             'Будет, если он слишком сильный или не подходит месту. Поэтому интенсивность настраивают под площадь и поток людей, '
             'а в клиниках и рабочих зонах выбирают лёгкие ароматы. Если гость замечает запах как облако, силу нужно убавить.'),
        ],
        cta_h='Подберём аромат под ваш бизнес',
        cta='Подобрать аромат',
        tg='Здравствуйте! Хочу подобрать аромат для бизнеса. Чем занимаемся и площадь: ',
    ),
    'uz': dict(
        title='Aromamarketing nima va hid xaridga qanday taʼsir qiladi',
        desc='Aromamarketing nima, tadqiqotlar hid va xaridlar haqida nimani koʻrsatdi va qaysi aromat haqiqatan '
             'sotishga yordam beradi. Tajribalar jadvali.',
        crumb='Aromamarketing nima',
        h1='Aromamarketing nima va hid xaridga qanday taʼsir qiladi',
        lead='Aromamarketing moda soʻzga oʻxshaydi, lekin uning ortida doʻkonlar, restoranlar va mehmonxonalarda oʻnlab yillik '
             'tajribalar turadi. Bu nima ekanini, hid xaridorlarning qaroriga qanday taʼsir qilishini va qaysi aromat haqiqatan '
             'sotishga yordam berishini oddiy soʻzlar bilan tushuntiramiz.',
        short=[
            'Aromamarketing bu biznes xonasidagi firma aromati: mehmonlarga yoqimliroq, brend yaxshiroq eslab qolinadi, mijozlar uzoqroq qoladi.',
            '671 ta tajriba natijasining umumlashmasiga koʻra, yoqimli aromatda baholar, zalda boʻlish vaqti va xaridlar oʻrtacha 3–15% oshadi.',
            'Universal «sotadigan» hid yoʻq. Mahsulot va joyga mos keladigan yoqimli, oddiy aromat ishlaydi.',
            'Aromat fon boʻlishi kerak. Juda oʻtkir hid gʻashga tegadi va biznesga qarshi ishlaydi.',
        ],
        body=[
            ('h2', 'Aromamarketing oddiy soʻzlar bilan nima'),
            ('p', 'Aromamarketing yoki biznes uchun aromatlash bu doʻkon, kafe, mehmonxona yoki ofisda tanlangan aromatni ataylab '
                  'doimiy ushlab turish. Yoqimsiz hidni bosish uchun emas, balki xona kerakli his uygʻotishi uchun: kafeda qulaylik, '
                  'salonda yangilik, klinikada xotirjamlik, butikda «qimmat» degan his.'),
            ('p', 'Aromat format va mehmonlarga qarab tanlanadi, keyin oylab bir xil ushlab turiladi. Shunday qilib u logotip yoki '
                  'zaldagi musiqa kabi brendning bir qismiga aylanadi. Uni aromadiffuzor jadval boʻyicha purkaydi, katta zallarda esa '
                  'aromat ventilyatsiya orqali beriladi.'),
            ('p', 'Havo yangilagichdan asosiy farqi: yangilagich hid xalaqit bera boshlaganda yoqiladi. Aromamarketing doimiy va sokin '
                  'ishlaydi. Mehmon hid haqida oʻylamaydi, unga shunchaki bu joyda boʻlish yoqadi.'),

            ('h2', 'Hid xaridlarga qanday taʼsir qiladi: tadqiqotlar nimani koʻrsatdi'),
            ('p', 'Aromamarketing haqida baland soʻzlar koʻp yoziladi, shuning uchun biz faqat taqriz qilinadigan ilmiy jurnallardagi '
                  'tajribalarga tayanamiz. Ularda mana nimalar oʻlchangan.'),
            ('ul', [
                '**Baholar, vaqt va xaridlar.** Tadqiqotchilar Roschk va Hosseinpour 671 ta tajriba natijasini jamladi '
                '(Journal of Marketing, 2020). Yoqimli aromatda mijozlar joyni oʻrtacha 3–15% yuqoriroq baholaydi, unda uzoqroq '
                'qoladi va koʻproq xarid qiladi.',
                '**Zaldagi vaqt.** Qovun aromatli supermarketda xaridorlar 11,2 daqiqa oʻrniga 14,2 daqiqa boʻlishdi va doʻkonga '
                'yuqoriroq baho berishdi (Leenders va hamkasblari, 2019).',
                '**Oʻrtacha chek.** Lavanda aromatli fransuz restoranida mehmonlar uzoqroq oʻtirib, oʻrtacha 17,5 € oʻrniga 21,1 € '
                'sarflashdi. Limon aromati sezilarli natija bermadi (Guéguen va Petr, 2006).',
                '**Brend xotirasi.** Morrin va Ratneshwar tajribalarida (Journal of Marketing Research, 2003) markalarni yoqimli '
                'aromatda koʻrib chiqqan odamlar bir kundan keyin ularni yaxshiroq eslashdi va tanishdi. Aromat diqqatni ushlab '
                'turdi: ishtirokchilar mahsulotlarga uzoqroq qarashdi.',
                '**Kayfiyat.** Savdo markazida yoqimli aromat xaridorlarning kayfiyatini va joyga munosabatini yaxshiladi, bu orqali '
                'xarajatlarga taʼsir qildi (Chebat va Michon, 2003).',
            ]),
            ('tip', 'Aromat yaxshi mahsulot, servis va adolatli narx oʻrnini bosmaydi. U mehmonda allaqachon shakllanayotgan '
                    'taassurotni kuchaytiradi.'),

            ('h2', 'Qaysi hid savdoni oshiradi'),
            ('p', 'Bu aromamarketing haqidagi eng koʻp beriladigan savol. Qisqa javob: bitta «sotadigan» hid yoʻq. Tadqiqotlarda '
                  'savdo qandaydir alohida nota tufayli emas, aromat toʻrtta shartga javob berganda oshgan.'),
            ('steps', [
                ('Mahsulotga mos', 'Ayollar boʻlimida vanil va erkaklar boʻlimida «erkakcha» aromat kiyim savdosini oshirdi, '
                                   'boʻlimga mos kelmagan aromat esa yomonroq ishladi (Spangenberg va hamkasblari, 2006). '
                                   'Shokolad hidi kelib turgan kitob doʻkonida xaridorlar kitoblarni, ayniqsa pazandalik kitoblari '
                                   'va ishqiy romanlarni diqqat bilan koʻrib chiqishdi (Doucé va hamkasblari, 2013).'),
                ('Oddiy va tushunarli', 'Oddiy aromatli doʻkonda xaridorlar taxminan 20% koʻproq sarflashdi. Bir nechta notadan '
                                        'iborat murakkab aralashma natija bermadi (Herrmann va hamkasblari, 2013).'),
                ('Vazifaga qarab iliq yoki yangi', 'Vanil va dolchin kabi iliq aromatlar xaridorlarni qimmatroq, nufuzli '
                                                   'mahsulotlarga undadi (Madzharov va hamkasblari, Journal of Marketing, 2015). '
                                                   'Yangi aromatlarni tozalik va tetiklik muhim boʻlgan joylarga maslahat beramiz: '
                                                   'salonlar, ofislar, fitnes.'),
                ('Musiqaga mos', 'Sokin aromat sekin musiqa bilan, tetik aromat esa tez musiqa bilan birga yangraganda xaridorlar '
                                 'doʻkonni yuqoriroq baholashdi va roʻyxatda yoʻq narsalarni koʻproq sotib olishdi '
                                 '(Mattila va Wirtz, 2001).'),
            ]),
            ('p', 'Shuning uchun «qaysi hid savdoni oshiradi» degan savolni boshqacha berish kerak: aynan sizning mahsulotingiz va '
                  'mehmonlaringizga qaysi aromat mos keladi. Tajribalarda mana nima yordam bergan:'),
            ('table', dict(cls='cmp', cols=['Qayerda', 'Qaysi aromat', 'Nima oʻzgardi'], rows=[
                ['Restoran', 'Lavanda', '**Oʻrtacha chek 17,5 € oʻrniga 21,1 €**'],
                ['Supermarket', 'Qovun', '**Doʻkonda 11,2 daqiqa oʻrniga 14,2 daqiqa**'],
                ['Kiyim doʻkoni', 'Ayollarga vanil, erkaklarga «erkakcha» aromat', '**Baholar va savdo yuqoriroq**'],
                ['Uy buyumlari doʻkoni', 'Aralashma oʻrniga bitta oddiy aromat', '**Xarajatlar taxminan 20% koʻproq**'],
                ['Kitob doʻkoni', 'Shokolad', '**Kitoblarni, ayniqsa pazandalik kitoblarini diqqat bilan koʻrishdi**'],
            ])),
            ('p', 'Natija har doim ham boʻlavermaydi. Masalan, Kanadadagi kitob doʻkonida shokolad hidi bilan takroriy tajriba '
                  'savdoning oshishini koʻrsatmadi (McGrath va hamkasblari, SpringerPlus, 2016). Shuning uchun aromatni oʻzingizda '
                  'sinab koʻrgan maʼqul: namunalarni oling va bir-ikki hafta mehmonlar va savdoni kuzating.'),

            ('h2', 'Qanday boshlash kerak: aromamarketing bosqichma-bosqich'),
            ('ol', [
                '**Vazifa.** Nima oʻzgarishi kerakligini hal qiling: mehmonlar koʻchadan koʻproq kirsin, uzoqroq oʻtirsin, brendni '
                'yaxshiroq eslab qolsin, begona hidlarni sezmasin.',
                '**Formatga mos aromat.** Kafe uchun qahva va pishiriqning shirin notalari, mehmonxona uchun oq choy va bergamot, '
                'klinika uchun yumshoq, yengil aromatlar. Sohalar boʻyicha tanlovlar [Biznes uchun](biznes) boʻlimida, barcha '
                'notalar [aromatlar katalogida](aromaty).',
                '**Namunalar.** 5 tagacha 1 g li namunani bepul beramiz: aromatlarni taʼrif boʻyicha emas, oʻz zalingizda baholang.',
                '**Maydonga mos diffuzor.** Model maydon va shift balandligiga qarab tanlanadi: '
                '[aromadiffuzorni qanday tanlash](st-kak-vybrat-aromadiffuzor) haqida oʻqing. Katta zallar ventilyatsiya orqali '
                'aromatlanadi.',
                '**Sozlash.** Intensivlik va jadval odamlar oqimiga moslashtiriladi. Aromat bulut emas, fon boʻlishi kerak.',
                '**Bitta aromat uzoq vaqtga.** Tanilish oylar davomida shakllanadi. Firma aromatini tanlang va undan voz kechmang.',
            ]),

            ('h2', 'Aromat ishlamasligiga sabab boʻladigan xatolar'),
            ('ul', [
                '**Juda kuchli.** Mehmon atir bulutini emas, muhitni his qilishi kerak.',
                '**«Sizga mos boʻlmagan» aromat.** Erkaklar butikida shirin hid yoki klinikada ogʻir sharqona aromat biznesga qarshi ishlaydi.',
                '**Murakkab aralashma.** Tushunarli aromat «hammasi birdan»dan yaxshiroq sotadi.',
                '**Hammasi birdan baland.** Baland musiqa, kuchli hid va yorqin yorugʻlik birga zeriktiradi, quvontirmaydi.',
            ]),

            ('h2', 'Aromamarketing qayerda eng yaxshi ishlaydi'),
            ('p', 'Mehmon vaqt oʻtkazadigan va tanlov qiladigan joylarda: [kafe va restoranlarda](ind-kafe), '
                  '[mehmonxonalarda](ind-oteli), [doʻkonlar va savdo markazlarida](ind-magaziny), [goʻzallik salonlarida](ind-salony). '
                  '[Ofislarda](ind-ofisy) aromat mijozlarni resepshnda kutib oladi, [klinikalarda](ind-kliniki) bemorlarga qabulni '
                  'xotirjamroq kutishga yordam beradi. Har bir sahifada jahon amaliyotida ishlatiladigan aromatlar va mos diffuzor '
                  'modeli bor.'),
            ('tip', 'Telegramda bizga nima bilan shugʻullanishingizni va maydoningizni yozing. Formatingizga mos aromatni aytamiz '
                    'va 5 tagacha 1 g li namunani bepul beramiz.'),
        ],
        faq=[
            ('Aromamarketing oddiy soʻzlar bilan nima?',
             'Bu biznes xonasidagi firma aromati boʻlib, u doimiy va fon sifatida ushlab turiladi. U joyni yoqimliroq qiladi, '
             'brendni eslab qolishga va mehmonlarni ushlab turishga yordam beradi.'),
            ('Qaysi hid savdoni oshiradi?',
             'Universal hid yoʻq. Tadqiqotlarda aromat yoqimli, oddiy va mahsulotga mos boʻlganda savdo oshgan: restoranda lavanda, '
             'supermarketda qovun, kiyim doʻkonining ayollar boʻlimida vanil. Vanil va dolchin kabi iliq aromatlar qimmatroq '
             'xaridlarga undagan. Aromatni namunalar bilan oʻzingizda sinab koʻrgan maʼqul.'),
            ('Aromamarketing haqiqatan ishlaydimi?',
             '671 ta tajriba natijasining umumlashmasiga koʻra, yoqimli aromatda baholar, zalda boʻlish vaqti va xaridlar oʻrtacha '
             '3–15% oshadi. Lekin natija har bir tajribada boʻlmaydi va aromat joyga qanchalik mos kelishiga bogʻliq. U yaxshi '
             'servisni kuchaytiradi, lekin uning oʻrnini bosmaydi.'),
            ('Aromamarketing kichik biznesga mos keladimi?',
             'Ha. 100 m² gacha boʻlgan kafe, salon yoki butikka odatda zalga bitta diffuzor, masalan Smart 100 yetadi. '
             'Aromatni tanlash uchun bepul namunalardan boshlash mumkin.'),
            ('Hid mehmonlarga xalaqit bermaydimi?',
             'Agar u juda kuchli boʻlsa yoki joyga mos kelmasa, xalaqit beradi. Shuning uchun intensivlik maydon va odamlar oqimiga '
             'qarab sozlanadi, klinikalar va ish zonalarida esa yengil aromatlar tanlanadi. Agar mehmon hidni bulutdek sezsa, '
             'kuchini kamaytirish kerak.'),
        ],
        cta_h='Biznesingizga mos aromatni tanlaymiz',
        cta='Aromat tanlash',
        tg='Assalomu alaykum! Biznes uchun aromat tanlamoqchiman. Faoliyatimiz va maydon: ',
    ),
}
