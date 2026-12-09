"""Aroma catalog page (/aromaty/). Descriptions of 11 aromas come from marketplace/uzum-maslo/opisaniya-16-aromatov.md
(notes approved by Umid 25.11.2026). Aromas named after other brands or hotels are left out of the site (site rule).
The other aromas carry catalog notes only (catalog cards, kartochka-maslo-struktura.md)."""

AROMAS_FULL = [{'name': 'Dubai Chocolate',
  'ru': 'Аромат, от которого хочется улыбнуться. Нежный цветок апельсина и хрустящая фисташка раскрываются в бархатный молочный шоколад, а сливки и ваниль '
        'оставляют тёплый, сладкий шлейф. Комната наполняется запахом любимого десерта и уюта.',
  'uz': 'Tabassum uygʻotadigan xushboʻylik. Nozik apelsin guli va qarsildoq pista baxmal sutli shokoladga aylanadi, qaymoq va vanil esa iliq, shirin iz '
        'qoldiradi. Xona sevimli desert va qulaylik hidiga toʻladi.',
  'notes_ru': 'цветок апельсина, фисташка / молочный шоколад / сливки, ваниль',
  'notes_uz': 'apelsin guli, pista / sutli shokolad / qaymoq, vanil',
  'where_ru': 'дом, кафе, кондитерская, бутик',
  'where_uz': 'uy, kafe, qandolatxona, butik'},
 {'name': 'Bodrum',
  'ru': 'Тепло восточного гостеприимства. Бергамот, кардамон и шафран открывают аромат, сердце из корицы, гвоздики и розы согревает, а кедр, сандал и лёгкий '
        'уд дают глубину. Древесно-пряный аромат с турецким характером, в котором хочется задержаться.',
  'uz': 'Sharqona mehmondoʻstlik iliqligi. Bergamot, kardamon va zaʼfaron xushboʻylikni ochadi, dolchin, qalampirmunchoq va atirgul yuragi isitadi, sadr, '
        'sandal va yengil ud esa chuqurlik beradi. Turkona xarakterli yogʻoch-ziravorli xushboʻylik.',
  'notes_ru': 'бергамот, кардамон, шафран / корица, гвоздика, роза / кедр, сандал, лёгкий уд, амбра',
  'notes_uz': 'bergamot, kardamon, zaʼfaron / dolchin, qalampirmunchoq, atirgul / sadr, sandal, yengil ud, amber',
  'where_ru': 'бутик, лаунж, отель, офис',
  'where_uz': 'butik, lounge, mehmonxona, ofis'},
 {'name': 'Gold 007',
  'ru': 'Заряд бодрости с первого вдоха. Пряный имбирь и сочные цитрусы будят и освежают, жасмин, нероли и роза добавляют нежности, а мускус и светлое дерево '
        'делают аромат мягким. Энергичный пряно-цветочный аромат для активного дня.',
  'uz': 'Birinchi nafasdan tetiklik. Ziravorli zanjabil va shirali sitruslar uygʻotadi va tetiklashtiradi, yasmin, neroli va atirgul nafislik qoʻshadi, mushk '
        'va och yogʻoch esa yumshoqlik beradi. Faol kun uchun gʻayratli ziravor-gulli xushboʻylik.',
  'notes_ru': 'имбирь, бергамот, лимон / жасмин, нероли, роза / мускус, светлое дерево',
  'notes_uz': 'zanjabil, bergamot, limon / yasmin, neroli, atirgul / mushk, och yogʻoch',
  'where_ru': 'кафе, салон, офис, дом',
  'where_uz': 'kafe, salon, ofis, uy'},
 {'name': 'Bakery',
  'ru': 'Запах свежей выпечки прямо из печи. Ваниль, тягучая карамель и тёплое молоко создают атмосферу уютной пекарни, где хочется остаться подольше. Аромат, '
        'который пробуждает аппетит и хорошее настроение.',
  'uz': 'Tandirdan yangi uzilgan pishiriqlar hidi. Vanil, choʻziluvchan karamel va iliq sut uzoqroq qolging keladigan shinam novvoyxona muhitini yaratadi. '
        'Ishtaha va yaxshi kayfiyat uygʻotadigan xushboʻylik.',
  'notes_ru': 'ваниль / карамель / молоко',
  'notes_uz': 'vanil / karamel / sut',
  'where_ru': 'кафе, пекарня, кухня, дом',
  'where_uz': 'kafe, novvoyxona, oshxona, uy'},
 {'name': 'Miami',
  'ru': 'Лето и океан круглый год. Лимон, апельсин и кокос переносят на солнечный пляж, эвкалипт и жасмин дарят свежесть бриза, а сандал и ваниль оставляют '
        'тёплый след загара. Тропический аромат отпуска.',
  'uz': 'Yil boʻyi yoz va okean. Limon, apelsin va kokos quyoshli plyajga olib boradi, evkalipt va yasmin shabada tetikligini beradi, sandal va vanil esa iliq '
        'iz qoldiradi. Taʼtilning tropik xushboʻyligi.',
  'notes_ru': 'лимон, кокос, апельсин / эвкалипт, лист фиалки, жасмин / сандал, пачули, ваниль',
  'notes_uz': 'limon, kokos, apelsin / evkalipt, binafsha bargi, yasmin / sandal, pachuli, vanil',
  'where_ru': 'дом, спа, бассейн, фитнес, магазин',
  'where_uz': 'uy, spa, basseyn, fitnes, doʻkon'},
 {'name': 'Imperator Noir',
  'ru': 'Глубина и статус. Искрящиеся бергамот, грейпфрут и чёрная смородина, сочный ананас с пачули и пряностями, а в основе дымный ветивер, амбра и дубовый '
        'мох. Насыщенный фруктово-древесный аромат в стиле нишевой парфюмерии.',
  'uz': 'Chuqurlik va maqom. Jilvalanuvchi bergamot, greyfrut va qora smorodina, pachuli va ziravorli shirali ananas, asosida tutunli vetiver, amber va eman '
        'moxi. Nish parfyumeriya uslubidagi toʻyingan meva-yogʻoch xushboʻylik.',
  'notes_ru': 'бергамот, лимон, чёрная смородина, грейпфрут, имбирь / ананас, пачули, розовый перец, кардамон, корица / ветивер, лабданум, амбра, мускус, '
              'дубовый мох',
  'notes_uz': 'bergamot, limon, qora smorodina, greyfrut, zanjabil / ananas, pachuli, pushti qalampir, kardamon, dolchin / vetiver, labdanum, amber, mushk, '
              'eman moxi',
  'where_ru': 'кабинет, офис, лаунж, бутик, автомобиль',
  'where_uz': 'kabinet, ofis, lounge, butik, avtomobil'},
 {'name': 'Imperator',
  'ru': 'Энергия победителя. Ананас, бергамот, яблоко и чёрная смородина звучат ярко и свежо, берёза и пачули добавляют силы, а мускус, дубовый мох и ваниль '
        'закрепляют уверенный шлейф. Фруктово-шипровый аромат в стиле нишевой парфюмерии.',
  'uz': 'Gʻolib energiyasi. Ananas, bergamot, olma va qora smorodina yorqin va tetik yangraydi, qayin va pachuli kuch qoʻshadi, mushk, eman moxi va vanil esa '
        'ishonchli izni mustahkamlaydi. Nish parfyumeriya uslubidagi meva-shipr xushboʻylik.',
  'notes_ru': 'ананас, бергамот, чёрная смородина, яблоко / берёза, пачули, жасмин, роза / мускус, дубовый мох, амбра, ваниль',
  'notes_uz': 'ananas, bergamot, qora smorodina, olma / qayin, pachuli, yasmin, atirgul / mushk, eman moxi, amber, vanil',
  'where_ru': 'офис, шоурум, барбершоп, бутик',
  'where_uz': 'ofis, shourum, barbershop, butik'},
 {'name': 'Vanilla Cake',
  'ru': 'Праздник каждый день. Апельсиновая цедра и сливочное масло, нежный бисквит, а в основе сахарная ваниль и мускус. Сладкий десертный аромат, с которым '
        'дом пахнет свежим тортом и теплом.',
  'uz': 'Har kuni bayram. Apelsin poʻsti va sariyogʻ, nozik biskvit, asosida shakarli vanil va mushk. Uy yangi tort va iliqlik hidiga toʻladigan shirin desert '
        'xushboʻyligi.',
  'notes_ru': 'апельсин, сливочное масло / бисквит, сладкие ноты / мускус, сахар, ваниль',
  'notes_uz': 'apelsin, sariyogʻ / biskvit, shirin notalar / mushk, shakar, vanil',
  'where_ru': 'дом, детская, кафе, кондитерская',
  'where_uz': 'uy, bolalar xonasi, kafe, qandolatxona'},
 {'name': 'Green Bamboo',
  'ru': 'Свежесть зелёного леса. Розовый перец и кардамон бодрят, пачули и сандал успокаивают, а кедр, травы и кипарис наполняют воздух природной чистотой. '
        'Зелёный древесный аромат для спокойной работы и отдыха.',
  'uz': 'Yashil oʻrmon tetikligi. Pushti qalampir va kardamon tetiklashtiradi, pachuli va sandal tinchlantiradi, sadr, oʻtlar va sarv havoni tabiiy tozalikka '
        'toʻldiradi. Xotirjam ish va dam olish uchun yashil yogʻoch xushboʻylik.',
  'notes_ru': 'розовый перец, кардамон / пачули, сандал / кедр, травы, кипарис',
  'notes_uz': 'pushti qalampir, kardamon / pachuli, sandal / sadr, oʻtlar, sarv',
  'where_ru': 'офис, спа, йога-студия, дом',
  'where_uz': 'ofis, spa, yoga studiyasi, uy'},
 {'name': 'Aqua Bloom',
  'ru': 'Цветы после дождя. Зелёный гальбанум и лист смородины, затем тубероза, жасмин и жимолость, а в основе мягкий мускус и сандал. Лёгкий водно-цветочный '
        'аромат, нежный и свежий.',
  'uz': 'Yomgʻirdan keyingi gullar. Yashil galbanum va smorodina bargi, keyin tuberoza, yasmin va shilvi, asosida yumshoq mushk va sandal. Nozik va tetik '
        'yengil suv-gulli xushboʻylik.',
  'notes_ru': 'гальбанум, лист смородины / тубероза, жасмин, жимолость / мускус, сандал',
  'notes_uz': 'galbanum, smorodina bargi / tuberoza, yasmin, shilvi / mushk, sandal',
  'where_ru': 'спальня, ванная, салон красоты, спа',
  'where_uz': 'yotoqxona, vannaxona, goʻzallik saloni, spa'},
 {'name': 'Vanilla Noir',
  'ru': 'Тёплая восточная ваниль. Цветок апельсина и бергамот, нежный жасмин в сердце и бархатная ваниль на базе из сандала, амбры и мускуса. Чувственный '
        'ванильно-цветочный аромат для вечернего уюта.',
  'uz': 'Iliq sharqona vanil. Apelsin guli va bergamot, yuragida nozik yasmin, sandal, amber va mushk asosida baxmal vanil. Kechki qulaylik uchun nafis '
        'vanil-gulli xushboʻylik.',
  'notes_ru': 'цветок апельсина, бергамот / жасмин, ваниль / сандал, амбра, мускус',
  'notes_uz': 'apelsin guli, bergamot / yasmin, vanil / sandal, amber, mushk',
  'where_ru': 'гостиная, спальня, ресторан, лаунж',
  'where_uz': 'mehmonlar xonasi, yotoqxona, restoran, lounge'}]

AROMAS_SHORT = [
    dict(name='White Tea', notes_ru='белый чай, лёгкая свежесть', notes_uz='oq choy, yengil tetiklik',
         where_ru='отель, офис, банк, спа', where_uz='mehmonxona, ofis, bank, spa',
         ru='Чистый «отельный» аромат белого чая: спокойный, не надоедает.', uz='Oq choyning toza «mehmonxona» xushboʻyligi: xotirjam, joniga tegmaydi.'),
    dict(name='Harmoniya', notes_ru='бергамот, лимон, нероли, жасмин, роза, мускус', notes_uz='bergamot, limon, neroli, yasmin, atirgul, mushk',
         where_ru='салон красоты, бутик, клиника, холл', where_uz='goʻzallik saloni, butik, klinika, xoll',
         ru='Мягкий цитрусово-цветочный аромат для спокойной, тёплой атмосферы.', uz='Xotirjam, iliq muhit uchun yumshoq sitrus-gulli xushboʻylik.'),
    dict(name='Café Nebe', notes_ru='кофе, ваниль, карамель', notes_uz='qahva, vanil, karamel',
         where_ru='кофейня, кафе, кофейный отдел', where_uz='qahvaxona, kafe, qahva boʻlimi',
         ru='Аромат свежесваренного кофе со сладкой карамелью.', uz='Shirin karamelli yangi damlangan qahva hidi.'),
    dict(name='A.Wood', notes_ru='древесные аккорды, сандал, уд', notes_uz='yogʻoch akkordlari, sandal, ud',
         where_ru='офис, ресепшн, мужской бутик, автосалон', where_uz='ofis, resepshn, erkaklar butigi, avtosalon',
         ru='Сдержанный древесный аромат: надёжность и статус.', uz='Vazmin yogʻochli xushboʻylik: ishonch va maqom.'),
    dict(name='U.Leather', notes_ru='кожа, древесные оттенки, тёплая амбра', notes_uz='charm, yogʻoch tuslari, iliq amber',
         where_ru='автосалон, мужской бутик, кабинет', where_uz='avtosalon, erkaklar butigi, kabinet',
         ru='Тёплый кожаный аромат с деревом, как в салоне новой машины.', uz='Yangi mashina salonidagidek yogʻochli iliq charm hidi.'),
    dict(name='Dubai', notes_ru='цитрусы, шафран, уд, кожа, амбра, ваниль', notes_uz='sitruslar, zaʼfaron, ud, charm, amber, vanil',
         where_ru='люкс-бутик, ювелирный, VIP-зона', where_uz='lyuks butik, zargarlik, VIP zona',
         ru='Насыщенный восточный аромат с шафраном и удом.', uz='Zaʼfaron va udli toʻyingan sharqona xushboʻylik.'),
    dict(name='Arabian Rose', notes_ru='роза, уд, амбра', notes_uz='atirgul, ud, amber',
         where_ru='бутик, ювелирный, банкетный зал', where_uz='butik, zargarlik, banket zali',
         ru='Восточная роза с удом и амброй: торжественно и тепло.', uz='Ud va amberli sharqona atirgul: tantanali va iliq.'),
    dict(name='Pleasant Amber', notes_ru='амбра, ваниль, мускус', notes_uz='amber, vanil, mushk',
         where_ru='бутик, мебельный салон, лаунж', where_uz='butik, mebel saloni, lounge',
         ru='Мягкая тёплая амбра с ванилью: уютно и дорого.', uz='Vanilli yumshoq iliq amber: shinam va qimmatbaho.'),
]

# families as in the Uzum sample sets (kartochka-maslo-struktura.md)
GROUPS = [
    ('fresh', 'Свежие и цветочные', 'Yangi va gulli', ['Gold 007', 'Miami', 'Green Bamboo', 'Aqua Bloom', 'White Tea', 'Harmoniya']),
    ('wood', 'Древесные и восточные', 'Yogʻochli va sharqona',
     ['Bodrum', 'Imperator Noir', 'Imperator', 'Vanilla Noir', 'A.Wood', 'U.Leather', 'Dubai', 'Arabian Rose', 'Pleasant Amber']),
    ('sweet', 'Сладкие и десертные', 'Shirin va desertli', ['Dubai Chocolate', 'Bakery', 'Vanilla Cake', 'Café Nebe']),
]


def catalog(lang):
    by = {a['name']: a for a in AROMAS_FULL + AROMAS_SHORT}
    sfx = '_ru' if lang == 'ru' else '_uz'
    out = []
    for gid, n_ru, n_uz, names in GROUPS:
        items = [dict(name=n, text=by[n][lang], notes=by[n]['notes' + sfx], where=by[n]['where' + sfx],
                      slug=n.lower().replace(' ', '-').replace('.', '').replace('é', 'e')) for n in names]
        out.append(dict(id=gid, name=n_ru if lang == 'ru' else n_uz, items=items))
    return out
