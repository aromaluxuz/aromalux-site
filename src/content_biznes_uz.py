# Uzbek (Latin) content of /uz/biznes/. Same facts, sources and DOIs as content_biznes_ru.py.
from content_biznes_ru import INDUSTRIES as _IND_RU, SOURCES as _SRC_RU

LEAD = ('Jahon amaliyotida mehmonxonalar, kafelar, butiklar, klinikalar va ofislar qaysi aromatlardan foydalanadi, bu nima beradi va '
        'qaysi AROMALUX diffuzori mos keladi. Qisqa va taqriz qilinadigan ilmiy jurnallardagi tadqiqotlarga tayangan holda.')

RULES = [
    ('Formatga mos aromat', 'Hid mahsulot, brend va auditoriyaga mos boʻlishi kerak. Mos aromat sotadi, «begona» aromat xalaqit beradi.'),
    ('Oddiyroq — yaxshiroq', 'Bitta tushunarli aromat murakkab aralashmadan kuchliroq ishlaydi.'),
    ('Fon, bulut emas', 'Intensivlik maydon va odamlar oqimiga qarab sozlanadi. Oʻtkir hid gʻashga tegadi.'),
    ('Bitta firma aromati', 'Barcha nuqtalarda bir xil aromat: mijoz brendni «burni bilan» taniydi va yaxshiroq eslab qoladi.'),
    ('Musiqa va yorugʻlikka mos', 'Sokin aromat sokin musiqa bilan, tetik aromat energik musiqa bilan. Mos kelishi taʼsirni kuchaytiradi.'),
    ('Zonalash', 'Kirish, zal, kassa, kiyinish xonalari, sanuzellar: har bir zonaning oʻz vazifasi va oʻz intensivligi bor.'),
]

_IND_TXT = {
    'oteli': dict(
        title='Mehmonxonalar', tag='Firma aromati mehmonxonaning tashrif qogʻozi',
        practice=['oq choy', 'bergamot', 'oq gullar', 'zanjabil', 'sandal', 'kedr', 'vanil', 'mushk'],
        world='Westin 2000-yillar oʻrtasidan beri oq choy aromatidan foydalanadi, Shangri-La 2006-yilda birinchi boʻlib tarmoqning barcha lobbilarida firma aromatini joriy qildi.',
        effects=['mehmon mehmonxonani birinchi nafasdanoq taniydi', 'ijobiy hislar koʻpayadi, qoniqish oshadi', 'qaytib kelish va tavsiya qilish istagi'],
        res_l='tadqiqotdagi mehmonlar',
        res='Gonkongdagi lyuks mehmonxonada soʻrov: aromatdan yoqimli hislar qanchalik yorqin boʻlsa, qoniqish va qaytib kelish istagi shunchalik yuqori. Mehmonlar aromatni xonalarda emas, lobbi va yoʻlaklarda kutadi.',
        ours=[('White Tea', 'oq choy'), ('Harmoniya', 'bergamot, neroli, yasmin, atirgul'), ('Pleasant Amber', 'ambra, vanil, mushk'), ('A.Wood', 'sandal, ud, yogʻoch')],
        tip='Lobbi ventilyatsiya orqali (Smart 500) yoki Pro Hotel, yoʻlaklarda Pro 200 yoki Pro 300. Ventilyatsiyada oshirib yuborish oson, shuning uchun intensivlikni joyida sozlaymiz.',
        models='Smart 500, Pro Hotel, Pro 200, Pro 300'),
    'kafe': dict(
        title='Kafe va restoranlar', tag='Aromat kirishga chaqiradi, muhit qolishga yordam beradi',
        practice=['qahva', 'vanil', 'yangi pishiriq', 'karamel', 'dolchin', 'sitrus', 'zalda lavanda'],
        effects=['koʻchadan va vitrinaga mehmon jalb qiladi', 'ishtahani va qulaylik hissini kuchaytiradi', 'mehmonlar uzoqroq oʻtirib, koʻproq buyurtma qiladi'],
        res_l='oʻrtacha chek',
        res='Lavanda aromatli fransuz restoranida mehmonlar uzoqroq oʻtirib, koʻproq sarflashdi: 17,5 € oʻrniga 21,1 €. Limon sezilarli natija bermadi.',
        ours=[('Café Nebe', 'qahva, vanil, karamel'), ('Bakery', 'vanil, karamel, sut'), ('Dubai Chocolate', 'shokolad'), ('White Tea', 'yengil, zal uchun')],
        tip='Kirish, vitrina va kassa yonida shirin «taomli» notalar. Zalda taomlar bilan bahslashmasligi uchun yengil, taomga oʻxshamaydigan aromat.',
        models='Smart 100, Pro 200'),
    'salony': dict(
        title='Goʻzallik salonlari va spa', tag='Boʻshashtirish, tinchlantirish, kimyo hidlarini yumshatish',
        practice=['lavanda', 'evkalipt', 'neroli', 'yasmin', 'oq choy', 'bambuk', 'yengil sitrus'],
        effects=['muolaja oldidan xavotirni kamaytiradi', 'zal shamollatilgach, qolgan boʻyoq va lak hidini yumshatadi', 'tozalik va gʻamxoʻrlik hissi'],
        res_n='Lavanda', res_l='xavotirni kamaytiradi',
        res='Plastik jarroh qabulxonasida aromat bemorlarning xavotirini kamaytirdi, aromat va musiqa birga esa ishlamadi: haddan oshib ketdi. Aromatlar xizmat koʻrsatish sohasida kuchliroq taʼsir qiladi.',
        ours=[('Harmoniya', 'bergamot, neroli, yasmin'), ('White Tea', 'oq choy'), ('Green Bamboo', 'yashil yangilik, spa uchun')],
        tip='Resepshn va kutish zonasida firma aromati, massaj va spada yumshoqroq va sokinroq. Baland musiqa va kuchli aromatni bir vaqtda yoqmang.',
        models='Smart 100, Pro 200'),
    'ofisy': dict(
        title='Ofislar va banklar', tag='Ishda tetiklik, resepshnda ishonch',
        practice=['limon', 'rozmarin', 'yalpiz', 'oq choy', 'kedr', 'vetiver'],
        effects=['diqqat va tonusni ushlab turadi', 'mijoz tartib va ishonchlilikni his qiladi', 'resepshn va muzokara xonalari esda qoladi'],
        res_n='Rozmarin', res_l='xotira va tetiklik',
        res='Rozmarin aromati xotira va tetiklikni yaxshiladi, lavanda esa aksincha, reaksiyani sekinlashtirdi. «Toza» sitrus hidi odamlarni tartibni saqlashga undadi.',
        ours=[('Gold 007', 'zanjabil, sitruslar, tetiklashtiradi'), ('Green Bamboo', 'yashil yangilik'), ('White Tea', 'oq choy'), ('A.Wood', 'yogʻoch, sandal, resepshn uchun')],
        tip='Ish zonalarida tetiklashtiruvchi aromatlar va past intensivlik. Ogʻir sharqona aromatlarni launj va VIP zona uchun qoldiring.',
        models='Pro 200, Pro 300, open space uchun Smart 500'),
    'kliniki': dict(
        title='Klinikalar va stomatologiyalar', tag='Bemorning xotirjamligi kutish zonasidan boshlanadi',
        practice=['apelsin', 'lavanda', 'bergamot', 'oq choy', 'yengil dengiz notalari'],
        effects=['qabul oldidan xavotirni kamaytiradi', '«kasalxona» hidini bosadi', 'klinika tozaroq va gʻamxoʻrroq tuyuladi'],
        res_n='Apelsin', res_l='va lavanda xavotirni kamaytiradi',
        res='Stomatologiya kutish zonasida apelsin va lavanda aromatlari nazorat guruhiga nisbatan bemorlarning xavotirini kamaytirdi va kayfiyatini yaxshiladi.',
        ours=[('Harmoniya', 'bergamot, neroli'), ('Gold 007', 'zanjabil, sitruslar'), ('White Tea', 'oq choy')],
        tip='Faqat yengil, yumshoq aromatlar va past intensivlik. Shirin va ogʻir sharqona notalarsiz.',
        models='Smart 100, Pro 200'),
    'magaziny': dict(
        title='Supermarketlar va savdo markazlari', tag='Yaxshi kayfiyat va doʻkonda koʻproq vaqt',
        practice=['yangi non', 'qahva', 'qovun', 'yashil olma', 'sitrus', 'atriumda yengil gulli'],
        effects=['kayfiyatni va doʻkon bahosini koʻtaradi', 'xaridorlar zalda uzoqroq yuradi', 'boʻlim aromati qayerga borishni koʻrsatadi'],
        res_l='doʻkonda koʻproq vaqt',
        res='Qovun aromatli supermarketda xaridorlar 11,2 daqiqa oʻrniga 14,2 daqiqa boʻlishdi, doʻkonga yuqoriroq baho berishdi, savdo oshdi. Savdo markazida yoqimli aromat kayfiyat va xarajatlarni oshirdi.',
        ours=[('Bakery', 'novvoyxona'), ('Café Nebe', 'qahva boʻlimi'), ('Miami', 'kirish, meva va sabzavotlar'), ('Harmoniya', 'savdo markazi atriumi')],
        tip='Katta zallarni ventilyatsiya orqali aromatlaymiz (Smart 500), boʻlimlarga «mavzuli» aromatli alohida diffuzorlar qoʻyamiz. Avval obyektni koʻramiz.',
        models='Smart 500, Pro 300'),
    'butiki': dict(
        title='Butiklar va kiyim doʻkonlari', tag='Aromat brendingiz kabi jaranglashi kerak',
        practice=['ud', 'charm', 'ambra', 'oq choy', 'anjir', 'sandal', 'sitrus', 'vanil'],
        effects=['xaridor zalda uzoqroq qoladi', '«qimmat» hissi va brendning tanilishi', 'iliq aromatlar nufuzli xaridlarga undaydi'],
        res_n='Moslik', res_l='aromat va mahsulot',
        res='Ayollar boʻlimida vanil va erkaklar boʻlimida «erkakcha» aromat doʻkon, mahsulot bahosini va real savdoni yaxshiladi. Boʻlimga mos kelmagan aromat yomonroq ishladi.',
        ours=[('Arabian Rose', 'atirgul, ud, ambra'), ('Dubai', 'zaʼfaron, ud, ambra'), ('U.Leather', 'charm, yogʻoch'), ('Pleasant Amber', 'ambra, vanil')],
        tip='Tarmoqning barcha doʻkonlarida bitta firma aromati. Kiyinish xonalarida oʻsha aromat, lekin kuchsizroq. Lyuks uchun aromat sokinroq va chuqurroq, ommaviy savdo uchun yorqinroq va sezilarliroq.',
        models='Smart 100, Pro 200, Pro 300'),
    'fitnes': dict(
        title='Fitnes-klublar', tag='Yangilik, energiya va tozalik hissi',
        practice=['yalpiz', 'evkalipt', 'greypfrut', 'limon', 'yashil choy', 'dengiz yangiligi'],
        effects=['tetiklashtiradi va charchoq hissini kamaytiradi', 'zal va kiyinish xonalaridagi ter hidini bosadi', 'zal tozaroq va kengroq tuyuladi'],
        res_n='Yalpiz', res_l='tetiklashtiradi',
        res='Yalpiz aromatida sportchilar tezroq yugurishdi va koʻproq kuch koʻrsatishdi, yuklama esa yengilroq tuyuldi. Barcha takroriy tajribalar buni tasdiqlamadi, lekin yalpiz doim tetiklashtiradi.',
        ours=[('Miami', 'sitruslar, evkalipt'), ('Green Bamboo', 'yashil yangilik'), ('White Tea', 'yoga zali uchun')],
        tip='Resepshnda firma aromati, trenajyor zalida sitrus, kiyinish xonalarida dengiz yangiligi, yoga zalida yumshoq choy aromati.',
        models='Pro 300, Smart 500'),
    'vuzy': dict(
        title='OTMlar va oʻquv markazlari', tag='Darsda tetiklik, yoqimli birinchi taassurot',
        practice=['sitrus', 'yalpiz', 'rozmarin', 'yashil choy'],
        effects=['darslarda diqqatni ushlab turadi', 'xoll va resepshn esda qoladi', 'tartib va tozalik hissi'],
        res_n='Rozmarin', res_l='xotira',
        res='Tajribada rozmarin aromati ishtirokchilarning xotira sifati va tetikligini yaxshiladi.',
        ours=[('Gold 007', 'zanjabil, sitruslar'), ('Green Bamboo', 'yashil yangilik'), ('Harmoniya', 'yumshoq, xoll uchun')],
        tip='Auditoriyalarda tetiklashtiruvchi sitrus va oʻtli notalar, xollda yumshoq firma aromati.',
        models='Pro 200, Pro 300'),
}
INDUSTRIES = [dict(s, **_IND_TXT[s['id']]) for s in _IND_RU]
for s in INDUSTRIES:
    s['src'] = s['src'].replace(' и др.', ' va boshq.')

BOUTIQUE_ROWS = [
    ('Lyuks: kiyim, soat, zargarlik', 'ud, charm, ambra, zaʼfaron, kundur', 'Arabian Rose, Dubai, A.Wood'),
    ('Premium va oʻrtadan yuqori', 'oq choy, anjir, sandal, gulli-yogʻochli', 'White Tea, Pleasant Amber, Harmoniya'),
    ('Ommaviy savdo, yoshlar modasi', 'sitrus, «toza choyshab», dengiz yangiligi', 'Miami, Green Bamboo'),
    ('Erkaklar kiyimi va poyabzali', 'charm, kedr, vetiver', 'U.Leather, A.Wood'),
    ('Ayollar kiyimi, ichki kiyim, kosmetika', 'vanil, atirgul, yasmin, oq mushk', 'Harmoniya, Arabian Rose, Pleasant Amber'),
    ('Bolalar kiyimi va oʻyinchoqlar', 'vanil, pishiriq, paxta', 'Bakery, Vanilla Cake'),
    ('Sport kiyimlari', 'sitrus, yalpiz, koʻkatlar', 'Gold 007, Green Bamboo'),
]

MORE = [
    ('Avtosalonlar', 'charm va yogʻoch: «yangi mashina hidi», maqom', 'U.Leather, A.Wood'),
    ('Zargarlik va soat doʻkonlari', 'ud, atirgul, zaʼfaron, ambra', 'Arabian Rose, Dubai, Pleasant Amber'),
    ('Bolalar doʻkonlari va oʻyin xonalari', 'vanil, pishiriq, paxta, juda yumshoq', 'Bakery, Vanilla Cake'),
    ('Mebel va dekor', 'oddiy aromat: sitrus, vanil yoki yogʻoch', 'Pleasant Amber, A.Wood, White Tea'),
    ('Toʻyxonalar va banket zallari', 'oq gullar, ambra, vanil: bayram hissi', 'Harmoniya, Pleasant Amber, Arabian Rose'),
]

MISTAKES = [
    ('Juda kuchli', 'Mehmon atir «buluti»ni emas, muhitni his qilishi kerak.'),
    ('«Sizga mos boʻlmagan» aromat', 'Erkaklar butigida shirin hid yoki klinikada ogʻir sharqona aromat biznesga qarshi ishlaydi.'),
    ('Murakkab aralashma', 'Tushunarli aromat «hammasi birdan»dan yaxshiroq sotadi.'),
    ('Har oy almashtirish', 'Tanilish oylar davomida shakllanadi: firma aromatini tanlang va undan voz kechmang.'),
    ('Haddan oshirish', 'Baland musiqa, kuchli hid va yorqin yorugʻlik birga quvontirmaydi, charchatadi.'),
]

SOURCES = [(t.replace(' и др.', ' va boshq.'), d) for t, d in _SRC_RU]

# «Individual loyiha» block (#proekt), same facts as PROJECT in content_biznes_ru.py (approved by the owner 30.11.2026).
PROJECT = dict(
    eyebrow='Katta obyektlar uchun',
    title='Aromatlashning individual loyihasi',
    lead=('Katta xonalar, tarmoqlar va ventilyatsiyali obyektlar uchun: mehmonxonalar, savdo markazlari, banklar, klinikalar, restoranlar. '
          'Obyektga kelamiz, uni oʻrganamiz va vazifalaringizga mos yechim taklif qilamiz.'),
    items_label='Loyihaga nimalar kiradi',
    items=[
        ('Koʻrik va texnik topshiriq',
         'Maydon, shift balandligi, zonalar va ventilyatsiyani koʻramiz. Vazifalarni siz bilan birga texnik topshiriqqa yozib qoʻyamiz.'),
        ('Har bir xonaga mos diffuzorlar',
         'Har bir zona uchun model va sonini tanlaymiz: lobbi, zallar, yoʻlaklar, sanuzellar. Kerak boʻlsa, ventilyatsiyaga ulaymiz.'),
        ('Talablaringizga mos aromat',
         'Kolleksiyamizdan yoki tavsifingiz boʻyicha tanlaymiz. Sizga yoqqan aromat namunasi bormi? Bizga bering: '
         'bunday aromat bizda boʻlsa, darhol taqdim etamiz, boʻlmasa, loyihangiz uchun maxsus namunalar buyurtma qilamiz.'),
        ('Individual narx va muddatlar',
         'Narx diffuzorlar soni va moy hajmiga bogʻliq, katta hajmlar uchun maxsus shartlar. Yetkazib berish muddatlarini oldindan aytamiz.'),
        ('Hisob-kitob: sotib olish yoki ijara',
         'Aromatlash oyiga qanchaga tushishini koʻrsatamiz va bir yilga sotib olish bilan ijarani solishtiramiz. Tanlov sizda.'),
    ],
    note='Barcha tafsilotlarni obyektni koʻrgandan keyin kelishamiz.',
    cta='Obyekt koʻrigiga buyurtma',
    tg='Assalomu alaykum! Aromatlash uchun obyekt koʻrigiga buyurtma bermoqchiman. Obyekt va maydon: ',
    steps_label='Ish qanday boradi',
    steps=['Ariza va obyekt koʻrigi', 'Texnik topshiriq, hisob-kitob va muddatlar', 'Namunalar va aromatni tasdiqlash',
           'Yetkazish, oʻrnatish va sozlash'],
    more='Katta obyektlar uchun individual loyiha',
)
