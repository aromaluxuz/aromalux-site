"""Extra blocks of the oils page (/aromaty/): how to choose, how long a bottle lasts, FAQ.
Search query behind them: «аромамасло для диффузора ташкент» (22.12.2026: not on the first page of Google).
Facts only from the site FAQ: 50–100 g a month per 100 m², free samples, delivery, points in Tashkent and Samarkand. No new prices."""

TEXT = {
    'ru': dict(
        how_h='Как выбрать аромамасло для диффузора',
        how=[('Начните с помещения', 'В офисе и холле лучше звучат спокойные свежие ароматы, в бутике и лаунже древесные и восточные, '
              'в кафе и дома сладкие. У каждого аромата в каталоге написано, где он подходит.'),
             ('Посчитайте расход', 'На 100 м² в среднем уходит 50–100 г масла в месяц. Точнее зависит от силы аромата и часов работы диффузора.'),
             ('Попробуйте до покупки', 'Дадим до 5 пробников по 1 г бесплатно. Послушайте их у себя в помещении: там аромат раскрывается иначе, чем из флакона.')],
        last_h='На сколько хватит флакона',
        last_p='Средний расчёт при расходе 50–100 г в месяц на 100 м².',
        last_head=['Площадь', 'Уходит в месяц', 'Флакон 100 г', 'Флакон 200 г'],
        last=[['100 м²', '50–100 г', '1–2 месяца', '2–4 месяца'],
              ['200 м²', '100–200 г', '2–4 недели', '1–2 месяца'],
              ['300 м²', '150–300 г', '10–20 дней', '3–6 недель']],
        faq=[('Какое масло подходит для аромадиффузора?',
              'Для автоматических диффузоров холодной диффузии нужны масла без воды и спирта. Все масла AROMALUX именно такие.'),
             ('Подойдёт ли масло для увлажнителя или диффузора с палочками?',
              'Нет. Для ультразвуковых увлажнителей и палочек масла AROMALUX не подходят, они сделаны для автоматических диффузоров.'),
             ('Подойдёт ли масло AROMALUX к диффузору другой марки?',
              'Наши масла сделаны для автоматических диффузоров холодной диффузии. Напишите нам модель, и мы подскажем до покупки.'),
             ('Где купить аромамасло для диффузора в Ташкенте?',
              'Напишите нам в Telegram или позвоните. По Ташкенту доставляем через Яндекс, в другие города Узбекистана через BTS. '
              'Наши точки работают в Ташкенте и Самарканде.'),
             ('Как заправить диффузор маслом?',
              'Это занимает пару минут. Клиентам, которые получают диффузор с доставкой, присылаем в Telegram видео: как настроить и как заправить.'),
             ('Можно ли заказать свой аромат?',
              'Да, рассматриваем по индивидуальному заказу: для бутика, отеля или сети. Напишите, какое впечатление должен оставлять ваш аромат.')]),
    'uz': dict(
        how_h='Diffuzor uchun aromamoyni qanday tanlash kerak',
        how=[('Xonadan boshlang', 'Ofis va xollga sokin, yangi aromatlar mos keladi, butik va launjga yogʻochli va sharqona, '
              'kafe va uyga shirin aromatlar. Katalogda har bir aromat qayerga mos ekani yozilgan.'),
             ('Sarfni hisoblang', '100 m² ga oyiga oʻrtacha 50–100 g moy ketadi. Aniq miqdor aromat kuchiga va diffuzor ishlaydigan soatlarga bogʻliq.'),
             ('Sotib olishdan oldin sinab koʻring', '5 tagacha 1 g li namunani bepul beramiz. Ularni oʻz xonangizda sinang: u yerda aromat flakondagidan boshqacha ochiladi.')],
        last_h='Flakon qancha vaqtga yetadi',
        last_p='100 m² ga oyiga 50–100 g sarf boʻyicha oʻrtacha hisob.',
        last_head=['Maydon', 'Oyiga ketadi', '100 g flakon', '200 g flakon'],
        last=[['100 m²', '50–100 g', '1–2 oy', '2–4 oy'],
              ['200 m²', '100–200 g', '2–4 hafta', '1–2 oy'],
              ['300 m²', '150–300 g', '10–20 kun', '3–6 hafta']],
        faq=[('Aromadiffuzorga qanday moy mos keladi?',
              'Sovuq diffuziyali avtomatik diffuzorlarga suvsiz va spirtsiz moy kerak. AROMALUX moylarining hammasi shunday.'),
             ('Moy namlagich yoki tayoqchali diffuzorga mos keladimi?',
              'Yoʻq. AROMALUX moylari ultratovushli namlagich va tayoqchalarga mos emas, ular avtomatik diffuzorlar uchun.'),
             ('AROMALUX moyi boshqa markadagi diffuzorga mos keladimi?',
              'Moylarimiz sovuq diffuziyali avtomatik diffuzorlar uchun. Bizga diffuzor modelini yozing, sotib olishdan oldin aytamiz.'),
             ('Toshkentda diffuzor uchun aromamoyni qayerdan olish mumkin?',
              'Telegramda yozing yoki qoʻngʻiroq qiling. Toshkent boʻylab Yandex orqali, boshqa shaharlarga BTS orqali yetkazamiz. '
              'Doʻkonlarimiz Toshkent va Samarqandda.'),
             ('Diffuzorga moy qanday quyiladi?',
              'Bu bir-ikki daqiqa oladi. Diffuzorni yetkazib berish orqali olgan mijozlarga Telegramda video yuboramiz: qanday sozlash va qanday toʻldirish.'),
             ('Oʻz aromatimizni buyurtma qilsa boʻladimi?',
              'Ha, butik, mehmonxona yoki tarmoq uchun individual buyurtmani koʻrib chiqamiz. Aromatingiz qanday taassurot qoldirishi kerakligini yozing.')]),
}
