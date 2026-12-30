"""Privacy policy page (/politika-konfidencialnosti/, /uz/maxfiylik-siyosati/), RU and UZ (30.12.2026).

Needed for Meta lead forms (Instant Forms): the form must link to a real privacy policy.
Facts only: company details from the site footer, contacts from content_ru.CONTACT, tracking from content_ru.TRACKING.
The owner should read it and correct anything that does not match how the company works.
"""

UPDATED = '2026-12-30'

TEXT = {
    'ru': dict(
        title='Политика конфиденциальности AROMALUX',
        desc='Какие данные AROMALUX получает от клиентов через сайт, рекламные формы, Telegram и телефон, '
             'зачем они нужны и как их удалить.',
        crumb='Политика конфиденциальности',
        eyebrow='Документы',
        h1='Политика конфиденциальности',
        lead='Как ООО «MULTI SPRAY PRODUCTION» (бренд AROMALUX) обращается с данными клиентов.',
        updated_h='Редакция от 30 декабря 2026 года',
        sections=[
            ('Кто обрабатывает данные',
             ['ООО «MULTI SPRAY PRODUCTION», ИНН 306217870, бренд AROMALUX, сайт aromalux.uz.',
              'По всем вопросам о данных: info@aromalux.uz, +998 95 774 60 06, Telegram @luxaromauz.']),
            ('Какие данные мы получаем',
             ['Имя и номер телефона, которые вы оставляете в форме заявки на Facebook или Instagram.',
              'Сообщения, имя пользователя и номер, когда вы пишете нам в Telegram, звоните или пишете на почту.',
              'Сведения о посещении сайта: страницы, тип устройства и браузера, нажатия на кнопки связи. '
              'Их собирают файлы cookie и пиксель Meta.']),
            ('Зачем нам эти данные',
             ['Чтобы связаться с вами по заявке, подобрать аромат и диффузор, сделать расчёт и договориться о доставке или установке.',
              'Чтобы понять, какая реклама приводит клиентов, и показывать её тем, кому она может быть интересна.']),
            ('Кому мы передаём данные',
             ['Мы не продаём данные клиентов.',
              'Заявки из рекламных форм приходят к нам через Meta Platforms (Facebook, Instagram) и попадают в наш рабочий Telegram-бот, '
              'который видят только сотрудники AROMALUX.',
              'Meta получает сведения о посещениях сайта и обращениях, чтобы считать результаты рекламы. '
              'Номер телефона и другие контакты при этом передаются только в зашифрованном виде.',
              'Данные о доставке получает служба доставки (BTS или MU), если вы заказываете отправку.']),
            ('Сколько мы храним данные',
             ['Столько, сколько нужно для работы с вашей заявкой и последующего обслуживания, или пока вы не попросите их удалить.']),
            ('Файлы cookie',
             ['Сайт использует файлы cookie пикселя Meta для подсчёта результатов рекламы. '
              'Отключить их можно в настройках браузера, сайт продолжит работать.']),
            ('Ваши права',
             ['Вы можете узнать, какие данные о вас у нас есть, исправить их или попросить удалить. '
              'Напишите на info@aromalux.uz или в Telegram @luxaromauz, мы ответим в течение 10 рабочих дней.',
              'Мы обрабатываем данные в соответствии с Законом Республики Узбекистан «О персональных данных».']),
        ],
    ),
    'uz': dict(
        title='AROMALUX maxfiylik siyosati',
        desc='AROMALUX mijozlardan sayt, reklama formalari, Telegram va telefon orqali qanday maʼlumot oladi, '
             'ular nima uchun kerak va qanday oʻchiriladi.',
        crumb='Maxfiylik siyosati',
        eyebrow='Hujjatlar',
        h1='Maxfiylik siyosati',
        lead='«MULTI SPRAY PRODUCTION» MChJ (AROMALUX brendi) mijozlar maʼlumotlari bilan qanday ishlaydi.',
        updated_h='2026-yil 30-dekabr tahriri',
        sections=[
            ('Maʼlumotlarni kim qayta ishlaydi',
             ['«MULTI SPRAY PRODUCTION» MChJ, STIR 306217870, AROMALUX brendi, aromalux.uz sayti.',
              'Maʼlumotlar boʻyicha barcha savollar: info@aromalux.uz, +998 95 774 60 06, Telegram @luxaromauz.']),
            ('Qanday maʼlumotlarni olamiz',
             ['Facebook yoki Instagramdagi ariza formasida qoldirgan ismingiz va telefon raqamingiz.',
              'Telegramda yozganingizda, qoʻngʻiroq qilganingizda yoki pochtaga yozganingizda xabarlar, foydalanuvchi nomi va raqam.',
              'Saytga kirish haqidagi maʼlumotlar: sahifalar, qurilma va brauzer turi, aloqa tugmalarini bosish. '
              'Ularni cookie fayllari va Meta pikseli yigʻadi.']),
            ('Bu maʼlumotlar nima uchun kerak',
             ['Arizangiz boʻyicha siz bilan bogʻlanish, aromat va diffuzor tanlash, hisob-kitob qilish, yetkazib berish yoki oʻrnatishni kelishish uchun.',
              'Qaysi reklama mijoz olib kelayotganini bilish va uni qiziqishi boʻlishi mumkin boʻlganlarga koʻrsatish uchun.']),
            ('Maʼlumotlarni kimga beramiz',
             ['Mijozlar maʼlumotlarini sotmaymiz.',
              'Reklama formalaridagi arizalar bizga Meta Platforms (Facebook, Instagram) orqali keladi va faqat AROMALUX xodimlari '
              'koʻradigan ishchi Telegram botimizga tushadi.',
              'Meta reklama natijalarini hisoblash uchun saytga kirishlar va murojaatlar haqida maʼlumot oladi. '
              'Bunda telefon raqami va boshqa kontaktlar faqat shifrlangan holda uzatiladi.',
              'Joʻnatma buyurtma qilsangiz, yetkazib berish maʼlumotlarini yetkazib berish xizmati (BTS yoki MU) oladi.']),
            ('Maʼlumotlarni qancha saqlaymiz',
             ['Arizangiz bilan ishlash va keyingi xizmat koʻrsatish uchun kerak boʻlgan muddatda yoki siz oʻchirishni soʻragunizcha.']),
            ('Cookie fayllari',
             ['Sayt reklama natijalarini hisoblash uchun Meta pikselining cookie fayllaridan foydalanadi. '
              'Ularni brauzer sozlamalarida oʻchirib qoʻyish mumkin, sayt ishlashda davom etadi.']),
            ('Sizning huquqlaringiz',
             ['Biz sizning qaysi maʼlumotlaringizni saqlayotganimizni bilishingiz, ularni tuzatishingiz yoki oʻchirishni soʻrashingiz mumkin. '
              'info@aromalux.uz yoki Telegram @luxaromauz ga yozing, 10 ish kuni ichida javob beramiz.',
              'Maʼlumotlarni Oʻzbekiston Respublikasining «Shaxsga doir maʼlumotlar toʻgʻrisida»gi Qonuniga muvofiq qayta ishlaymiz.']),
        ],
    ),
}
