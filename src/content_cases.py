# Video cases: our installations shown by our manager (not client reviews).
# Videos: static/video/case-<id>-<lang>.mp4 (540x960, ~4 MB), posters: static/img/vid/case-<id>-<lang>.webp
# Source edits: /mnt/project-files/video/klienty/ (re-encode with 2-pass x264 ~680-850k, aac 64k mono, +faststart).

CASES = {
    'ru': {
        'dom': dict(
            id='dom', secs=45, iso='PT45S', model='Pro 200',
            eyebrow='Наша установка',
            title='Аромат для дома: Pro\u00a0200 за телевизором',
            text='Наш менеджер показывает установку у клиента дома. Диффузор Pro 200 спрятали за телевизором: аппарата не видно, а в зале приятный аромат.',
            points=['Аромат клиент выбрал сам из нашего ассортимента', 'Установку сделали мы',
                    'Раньше у клиента стоял другой вариант, теперь он выбрал AROMALUX'],
            btn='Подобрать аромат для дома',
            tg='Здравствуйте! Хочу аромат для дома, как в видео с Pro 200. Площадь: ',
            alt='Диффузор Pro 200 за телевизором в гостиной',
        ),
        'barbershop': dict(
            id='barbershop', secs=35, iso='PT35S', model='Pro 200',
            eyebrow='Наша установка',
            title='Барбершоп: Pro\u00a0200 убирает запахи',
            text='В барбершопе копятся запахи шампуней, средств для бритья и укладки. Наш менеджер показывает Pro 200 в работе.',
            points=['Убирает неприятные запахи', 'Не даёт им появиться', 'В зале всегда приятный аромат'],
            btn='Подобрать аромат для салона',
            tg='Здравствуйте! Хочу аромат для барбершопа или салона, как в видео с Pro 200. Площадь: ',
            alt='Диффузор Pro 200 на стойке барбершопа',
        ),
        'play': 'Смотреть видео, %d сек',
        'note': 'Видео загрузится по нажатию, около 4 МБ',
    },
    'uz': {
        'dom': dict(
            id='dom', secs=45, iso='PT45S', model='Pro 200',
            eyebrow='Bizning oʻrnatish',
            title='Uy uchun aromat: televizor orqasida Pro\u00a0200',
            text='Menejerimiz mijoz uyidagi oʻrnatishni koʻrsatyapti. Pro 200 diffuzorini televizor orqasiga yashirdik: apparat koʻrinmaydi, zalda esa yoqimli aromat.',
            points=['Aromatni mijoz assortimentimizdan oʻzi tanladi', 'Oʻrnatishni oʻzimiz qildik',
                    'Avval boshqa variant turgan edi, endi AROMALUXni tanlashdi'],
            btn='Uy uchun aromat tanlash',
            tg='Assalomu alaykum! Videodagidek Pro 200 bilan uy uchun aromat kerak. Maydon: ',
            alt='Mehmonxona xonasida televizor orqasidagi Pro 200 diffuzori',
        ),
        'barbershop': dict(
            id='barbershop', secs=35, iso='PT35S', model='Pro 200',
            eyebrow='Bizning oʻrnatish',
            title='Barbershop: Pro\u00a0200 hidlarni yoʻqotadi',
            text='Barbershopda shampun, soqol va turmak vositalarining hidlari toʻplanib qoladi. Menejerimiz Pro 200 modelini ishda koʻrsatyapti.',
            points=['Noxush hidlarni yoʻqotadi', 'Ularning oldini oladi', 'Zalda doim yoqimli aromat'],
            btn='Salon uchun aromat tanlash',
            tg='Assalomu alaykum! Videodagidek Pro 200 bilan barbershop yoki salon uchun aromat kerak. Maydon: ',
            alt='Barbershop peshtaxtasidagi Pro 200 diffuzori',
        ),
        'play': 'Videoni koʻrish, %d soniya',
        'note': 'Video bosilganda yuklanadi, taxminan 4 MB',
    },
}
