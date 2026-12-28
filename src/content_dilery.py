"""Dealers page (/dileram/) and the home page announcement, RU and UZ (owner's request, 22.12.2026).

Facts only from the owner's dealer proposal (kp/AROMALUX-KP-dilery-Karakalpakstan) and the dealer agreement.
Owner's rule (22.12.2026): never mention dealer prices, a price list or the offer being sent on request; terms are
discussed only after a phone interview, once the candidate fits the brand. To stop inviting dealers set ACTIVE = False: the bar in the header, the announcement and the page disappear.
"""

ACTIVE = True

TEXT = {
    'ru': dict(
        title='Сотрудничество для дилеров: Хорезм, Каракалпакстан',
        desc='AROMALUX приглашает к сотрудничеству дилеров из Хорезма и Каракалпакстана: работа под нашим брендом, '
             'обучение, материалы для продаж и заявки из региона.',
        crumb='Дилерам', eyebrow='Сотрудничество',
        band_h='Приглашаем к сотрудничеству дилеров из Хорезма и Каракалпакстана',
        band_p='Станьте представителем бренда AROMALUX в своём регионе.',
        band_cta='О сотрудничестве',
        bar=('Приглашаем', 'к сотрудничеству', 'дилеров: Хорезм, Каракалпакстан'), bar_cta='Подробнее',
        h1='Приглашаем к сотрудничеству дилеров из Хорезма и Каракалпакстана',
        lead='Представляйте бренд AROMALUX в Ургенче, Хиве, Нукусе и других городах региона. Оставьте заявку, мы созвонимся '
             'и познакомимся. Если подходим друг другу, обсудим условия работы.',
        cta='Оставить заявку',
        give_h='Что мы даём партнёрам',
        give=[('Работа под брендом', 'Вы представляете AROMALUX в своём регионе и работаете с местными клиентами.'),
              ('Заявки из региона', 'Клиентов из вашего региона, которые обращаются к нам, передаём вам бесплатно.'),
              ('Обучение', 'Покажем, как подобрать аромат и модель под площадь, установить диффузор и настроить его.'),
              ('Материалы для продаж', 'Каталог, фото, видео и шаблоны для ваших соцсетей.'),
              ('Проверенный товар', 'Зарегистрированный товарный знак AROMALUX, гарантия на диффузоры 12 месяцев.'),
              ('Доставка и документы', 'Отправляем через BTS или MU. Работаем по договору, документы предоставляем.')],
        who_h='Кого мы приглашаем',
        who=['Компании, которые уже снабжают гостиницы, рестораны, кафе и магазины',
             'Магазины парфюмерии, мебели, декора и автоаксессуаров',
             'Клининговые компании и продавцов бытовой химии',
             'Предпринимателей, которых знают в местном бизнесе'],
        steps_h='Как начать',
        steps=['Оставьте заявку: город, чем занимаетесь, имя и телефон', 'Мы позвоним и проведём собеседование',
               'Если подходим друг другу, обсудим условия и подпишем договор'],
        faq=[('Из каких городов вы приглашаете дилеров?', 'Из Хорезмской области и Республики Каракалпакстан: Ургенч, Хива, Нукус '
                                                    'и другие города и районы.'),
             ('Как вы выбираете дилеров?', 'Сначала говорим по телефону: о вашем опыте, компании и регионе. Нам важно, чтобы '
                                          'партнёр подходил для работы под брендом AROMALUX.'),
             ('Когда обсуждаем условия?', 'После собеседования, лично с каждым кандидатом. В переписке и на сайте условия не '
                                          'сообщаем.'),
             ('Я из другого региона. Можно стать дилером?', 'Напишите нам, обсудим. Сейчас в первую очередь приглашаем дилеров '
                                                             'из Хорезма и Каракалпакстана.')],
        tg='Здравствуйте! Хочу стать дилером AROMALUX, прошу позвонить мне. Мой город: \nЧем занимаюсь: \nИмя и телефон: ',
    ),
    'uz': dict(
        title='Dilerlar uchun hamkorlik: Xorazm, Qoraqalpogʻiston',
        desc='AROMALUX Xorazm va Qoraqalpogʻistondan dilerlarni hamkorlikka taklif qiladi: brendimiz ostida ish, '
             'oʻqitish, sotuv materiallari va hududdan buyurtmalar.',
        crumb='Dilerlarga', eyebrow='Hamkorlik',
        band_h='Xorazm va Qoraqalpogʻistondan dilerlarni hamkorlikka taklif qilamiz',
        band_p='Oʻz hududingizda AROMALUX brendi vakili boʻling.',
        band_cta='Hamkorlik haqida',
        bar=('Dilerlarni', 'hamkorlikka', 'taklif qilamiz: Xorazm, Qoraqalpogʻiston'), bar_cta='Batafsil',
        h1='Xorazm va Qoraqalpogʻistondan dilerlarni hamkorlikka taklif qilamiz',
        lead='Urganch, Xiva, Nukus va hududning boshqa shaharlarida AROMALUX brendi vakili boʻling. Ariza qoldiring, telefonda '
             'gaplashib, tanishib olamiz. Bir-birimizga mos kelsak, ish shartlarini muhokama qilamiz.',
        cta='Ariza qoldirish',
        give_h='Hamkorlarga nimalar beramiz',
        give=[('Brend ostida ish', 'Siz oʻz hududingizda AROMALUX vakili boʻlasiz va mahalliy mijozlar bilan ishlaysiz.'),
              ('Hududdan buyurtmalar', 'Bizga murojaat qilgan hududingizdagi mijozlarni sizga bepul oʻtkazamiz.'),
              ('Oʻqitish', 'Maydonga mos aromat va modelni tanlash, diffuzorni oʻrnatish va sozlashni koʻrsatamiz.'),
              ('Sotuv uchun materiallar', 'Ijtimoiy tarmoqlaringiz uchun katalog, foto, video va shablonlar.'),
              ('Ishonchli mahsulot', 'Roʻyxatdan oʻtgan AROMALUX tovar belgisi, diffuzorlarga 12 oy kafolat.'),
              ('Yetkazib berish va hujjatlar', 'BTS yoki MU orqali yuboramiz. Shartnoma asosida ishlaymiz, hujjatlarni taqdim etamiz.')],
        who_h='Kimlarni taklif qilamiz',
        who=['Mehmonxona, restoran, kafe va doʻkonlarni taʼminlab kelayotgan kompaniyalarni',
             'Parfyumeriya, mebel, dekor va avtoaksessuarlar doʻkonlarini',
             'Klining kompaniyalari va maishiy kimyo sotuvchilarini',
             'Mahalliy biznesda taniqli tadbirkorlarni'],
        steps_h='Qanday boshlash mumkin',
        steps=['Ariza qoldiring: shahar, faoliyatingiz, ism va telefon', 'Qoʻngʻiroq qilib, suhbat oʻtkazamiz',
               'Bir-birimizga mos kelsak, shartlarni muhokama qilib, shartnoma imzolaymiz'],
        faq=[('Qaysi shaharlardan dilerlarni taklif qilasiz?', 'Xorazm viloyati va Qoraqalpogʻiston Respublikasidan: Urganch, Xiva, Nukus '
                                                     'hamda boshqa shahar va tumanlardan.'),
             ('Dilerlarni qanday tanlaysiz?', 'Avval telefonda gaplashamiz: tajribangiz, kompaniyangiz va hududingiz haqida. Hamkor '
                                               'AROMALUX brendi ostida ishlashga mos kelishi biz uchun muhim.'),
             ('Shartlar qachon muhokama qilinadi?', 'Suhbatdan keyin, har bir nomzod bilan alohida. Yozishmada va saytda shartlarni '
                                                     'aytmaymiz.'),
             ('Men boshqa hududdanman. Diler boʻlsam boʻladimi?', 'Bizga yozing, gaplashamiz. Hozir birinchi navbatda Xorazm va '
                                                                  'Qoraqalpogʻistondan dilerlarni taklif qilyapmiz.')],
        tg='Assalomu alaykum! AROMALUX dileri boʻlmoqchiman, menga qoʻngʻiroq qiling. Shahrim: \nFaoliyatim: \nIsmim va telefonim: ',
    ),
}
