"""Dealers page (/dileram/) and the home page announcement, RU and UZ (owner's request, 22.12.2026).

Facts only from the owner's dealer proposal (kp/AROMALUX-KP-dilery-Karakalpakstan) and the dealer agreement.
No dealer prices on the site. To stop inviting dealers set ACTIVE = False: the announcement and the page disappear.
"""

ACTIVE = True

TEXT = {
    'ru': dict(
        title='Стать дилером AROMALUX: Хорезм и Каракалпакстан',
        desc='AROMALUX ищет дилеров в Хорезме и Каракалпакстане: аромадиффузоры и масла по дилерским ценам, '
             'обучение, материалы для продаж и заявки из вашего региона.',
        crumb='Дилерам', eyebrow='Сотрудничество',
        band_h='Ищем дилеров в Хорезме и Каракалпакстане',
        band_p='Продавайте диффузоры и масла AROMALUX в своём регионе по дилерским ценам.',
        band_cta='Условия для дилеров',
        h1='Приглашаем дилеров в Хорезме и Каракалпакстане',
        lead='Продавайте аромадиффузоры и масла AROMALUX в Ургенче, Хиве, Нукусе и других городах региона. Мы даём товар '
             'по дилерским ценам, обучаем и помогаем с первыми продажами.',
        cta='Стать дилером',
        give_h='Что вы получаете',
        give=[('Дилерские цены', 'На все модели диффузоров и на масла. Прайс-лист отправим в Telegram после знакомства.'),
              ('Заявки из региона', 'Клиентов из вашего региона, которые обращаются к нам, передаём вам бесплатно.'),
              ('Обучение', 'Покажем, как подобрать аромат и модель под площадь, установить диффузор и настроить его.'),
              ('Материалы для продаж', 'Каталог, фото, видео и шаблоны для ваших соцсетей.'),
              ('Товар под брендом', 'Зарегистрированный товарный знак AROMALUX, гарантия на диффузоры 12 месяцев.'),
              ('Доставка и документы', 'Отправляем через BTS или MU. Работаем по договору, документы предоставляем.')],
        who_h='Кому это подойдёт',
        who=['Тем, кто уже снабжает гостиницы, рестораны, кафе и магазины',
             'Магазинам парфюмерии, мебели, декора и автоаксессуаров',
             'Клининговым компаниям и продавцам бытовой химии',
             'Предпринимателям, у которых есть знакомства среди местного бизнеса'],
        steps_h='Как начать',
        steps=['Напишите нам в Telegram или позвоните', 'Обсудим ваш город и условия, отправим прайс-лист',
               'Подпишем договор и отправим первую партию'],
        faq=[('В каких городах вы ищете дилеров?', 'В Хорезмской области и Республике Каракалпакстан: Ургенч, Хива, Нукус '
                                                    'и другие города и районы.'),
             ('Где посмотреть дилерские цены?', 'На сайте мы их не публикуем. Напишите нам, кто вы и из какого города, и мы '
                                                'отправим прайс-лист.'),
             ('Как проходит оплата?', 'Банковским переводом, картой или наличными. Детали фиксируем в договоре.'),
             ('Я из другого региона. Можно стать дилером?', 'Напишите нам, обсудим. Сейчас в первую очередь ищем дилеров '
                                                             'в Хорезме и Каракалпакстане.')],
        tg='Здравствуйте! Хочу стать дилером AROMALUX. Мой город: \nЧем занимаюсь: \nИмя и телефон: ',
    ),
    'uz': dict(
        title='AROMALUX dileri boʻling: Xorazm, Qoraqalpogʻiston',
        desc='AROMALUX Xorazm va Qoraqalpogʻistonda dilerlar qidirmoqda: diffuzor va moylar diler narxlarida, '
             'oʻqitish, sotuv materiallari va hududingizdan buyurtmalar.',
        crumb='Dilerlarga', eyebrow='Hamkorlik',
        band_h='Xorazm va Qoraqalpogʻistonda dilerlar qidiryapmiz',
        band_p='AROMALUX diffuzorlari va moylarini oʻz hududingizda diler narxlarida soting.',
        band_cta='Dilerlar uchun shartlar',
        h1='Xorazm va Qoraqalpogʻistondagi dilerlarni hamkorlikka taklif qilamiz',
        lead='AROMALUX aromadiffuzorlari va moylarini Urganch, Xiva, Nukus va hududning boshqa shaharlarida soting. Mahsulotni '
             'diler narxlarida beramiz, oʻqitamiz va birinchi sotuvlarda yordam beramiz.',
        cta='Diler boʻlish',
        give_h='Siz nimalarga ega boʻlasiz',
        give=[('Diler narxlari', 'Barcha diffuzor modellari va moylar uchun. Narxlar roʻyxatini tanishuvdan keyin Telegramda yuboramiz.'),
              ('Hududdan buyurtmalar', 'Bizga murojaat qilgan hududingizdagi mijozlarni sizga bepul oʻtkazamiz.'),
              ('Oʻqitish', 'Maydonga mos aromat va modelni tanlash, diffuzorni oʻrnatish va sozlashni koʻrsatamiz.'),
              ('Sotuv uchun materiallar', 'Ijtimoiy tarmoqlaringiz uchun katalog, foto, video va shablonlar.'),
              ('Brend ostidagi mahsulot', 'Roʻyxatdan oʻtgan AROMALUX tovar belgisi, diffuzorlarga 12 oy kafolat.'),
              ('Yetkazib berish va hujjatlar', 'BTS yoki MU orqali yuboramiz. Shartnoma asosida ishlaymiz, hujjatlarni taqdim etamiz.')],
        who_h='Kimlarga mos keladi',
        who=['Mehmonxona, restoran, kafe va doʻkonlarni taʼminlab kelayotganlarga',
             'Parfyumeriya, mebel, dekor va avtoaksessuarlar doʻkonlariga',
             'Klining kompaniyalari va maishiy kimyo sotuvchilariga',
             'Mahalliy biznesda tanishlari bor tadbirkorlarga'],
        steps_h='Qanday boshlash mumkin',
        steps=['Telegramda yozing yoki qoʻngʻiroq qiling', 'Shahringiz va shartlarni muhokama qilamiz, narxlar roʻyxatini yuboramiz',
               'Shartnoma imzolaymiz va birinchi partiyani joʻnatamiz'],
        faq=[('Qaysi shaharlarda diler qidiryapsiz?', 'Xorazm viloyati va Qoraqalpogʻiston Respublikasida: Urganch, Xiva, Nukus '
                                                     'hamda boshqa shahar va tumanlarda.'),
             ('Diler narxlarini qayerda koʻrsa boʻladi?', 'Ularni saytda eʼlon qilmaymiz. Kimligingiz va qaysi shahardanligingizni '
                                                          'yozing, narxlar roʻyxatini yuboramiz.'),
             ('Toʻlov qanday amalga oshiriladi?', 'Bank oʻtkazmasi, karta yoki naqd pul orqali. Tafsilotlar shartnomada yoziladi.'),
             ('Men boshqa hududdanman. Diler boʻlsam boʻladimi?', 'Bizga yozing, gaplashamiz. Hozir birinchi navbatda Xorazm va '
                                                                  'Qoraqalpogʻistondan diler qidiryapmiz.')],
        tg='Assalomu alaykum! AROMALUX dileri boʻlmoqchiman. Shahrim: \nFaoliyatim: \nIsmim va telefonim: ',
    ),
}
