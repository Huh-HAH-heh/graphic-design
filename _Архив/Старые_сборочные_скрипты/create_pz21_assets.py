from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent
SVG = ROOT / "SVG"
SVG.mkdir(exist_ok=True)

BG = "#0F1115"
SURFACE = "#171A21"
SURFACE2 = "#202631"
BLUE = "#3498F5"
WHITE = "#F4F6F8"
PAPER = "#F8F8F1"
MUTED = "#9AA4B2"
INK = "#111318"
LINE = "#34404D"
SERIF = "Noto Serif, Georgia, serif"
SANS = "Inter, Arial, sans-serif"

def rect(x,y,w,h,fill,rx=0,stroke="none",sw=0,opacity=1):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" opacity="{opacity}"/>'

def txt(x,y,value,size=24,color=WHITE,weight=500,family=SANS,anchor="start",spacing=0):
    return f'<text x="{x}" y="{y}" fill="{color}" font-family="{family}" font-size="{size}" font-weight="{weight}" text-anchor="{anchor}" letter-spacing="{spacing}">{escape(value)}</text>'

def path(d,stroke=BLUE,sw=3,fill="none"):
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"/>'

def line(x1,y1,x2,y2,stroke=LINE,sw=2):
    return f'<path d="M{x1} {y1}L{x2} {y2}" fill="none" stroke="{stroke}" stroke-width="{sw}"/>'

def logo(x,y,scale=1,dark=False):
    color = INK if dark else PAPER
    return f"""<g transform="translate({x} {y}) scale({scale})" fill="{color}" stroke="{color}">
<path d="M148.487 70.9878C144.899 62.6161 137.723 59.0282 129.352 60.2242M170.014 70.9878C173.602 62.6161 180.777 59.0282 189.149 60.2242" fill="none" stroke-width="11" stroke-linecap="round"/>
<path d="M142.506 80.5553C142.506 72.1837 149.682 66.204 159.249 66.204C168.817 66.204 175.992 72.1837 175.992 80.5553Z"/>
<path d="M155.662 87.731C140.115 82.9472 124.568 85.3391 115 92.5148V128.393C124.568 121.217 140.115 120.022 155.662 127.197Z"/>
<path d="M162.838 87.731C178.385 82.9472 193.932 85.3391 203.5 92.5148V128.393C193.932 121.217 178.385 120.022 162.838 127.197Z"/>
<path d="M132.939 130.785C141.311 127.197 150.879 129.589 159.25 135.569C167.622 129.589 177.189 127.197 185.561 130.785C181.973 143.94 171.21 151.116 159.25 152.312C147.291 151.116 136.527 143.94 132.939 130.785Z"/>
</g>"""

def wave(x,y,scale=1,color=BLUE):
    return f'<g transform="translate({x} {y}) scale({scale})" fill="none" stroke="{color}" stroke-width="5" stroke-linecap="round"><path d="M0 38C18 9 39 9 57 38S96 67 114 38S153 9 171 38S210 67 228 38S267 9 285 38"/></g>'

def svg(w,h,content):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
<defs>
<linearGradient id="heroGlow" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#26394D"/><stop offset="1" stop-color="#11151C"/></linearGradient>
<filter id="softShadow" x="-30%" y="-30%" width="160%" height="170%"><feGaussianBlur stdDeviation="24"/></filter>
</defs>{content}</svg>"""

def write(name,w,h,content):
    (SVG/name).write_text(svg(w,h,content),encoding="utf-8")

# Homepage, 1920px wide, long-form desktop page.
c=[]
c += [rect(0,0,1920,3600,BG), '<circle cx="1500" cy="560" r="550" fill="#1D2A38" opacity=".32"/>',
      rect(0,0,1920,112,BG,0,LINE,1),logo(112,25,.37),
      txt(214,66,"BOOKREADER",26,WHITE,800,spacing=1.2),txt(212,88,"ЧИТАТЬ  •  СЛУШАТЬ",10,MUTED,700,spacing=1.7),
      txt(850,67,"Каталог",17,MUTED,550),txt(1010,67,"Возможности",17,MUTED,550),txt(1210,67,"О проекте",17,MUTED,550),
      rect(1530,30,180,52,BLUE,12),txt(1620,63,"Войти",16,WHITE,750,anchor="middle"),
      rect(1728,30,104,52,SURFACE2,12,LINE,1),txt(1780,63,"Меню",15,WHITE,650,anchor="middle"),
      txt(128,245,"КНИГИ. В ТВОЁМ РИТМЕ.",16,BLUE,800,spacing=2.2),
      txt(128,370,"Истории, которые",76,WHITE,800),txt(128,460,"всегда с тобой.",76,WHITE,800),
      txt(132,535,"Читай на экране или слушай в дороге. Продолжай с того",24,MUTED,450),
      txt(132,575,"места, где остановился, и собирай свою библиотеку.",24,MUTED,450),
      rect(132,635,230,66,BLUE,14),txt(247,678,"Выбрать книгу",18,WHITE,750,anchor="middle"),
      rect(382,635,210,66,SURFACE2,14,LINE,1),txt(487,678,"Как это работает",17,WHITE,650,anchor="middle"),
      txt(132,760,"ЧИТАТЬ  •  СЛУШАТЬ  •  ВОЗВРАЩАТЬСЯ К ИСТОРИИ",13,MUTED,750,spacing=1.3),
      '<ellipse cx="1390" cy="870" rx="465" ry="56" fill="#000" opacity=".4" filter="url(#softShadow)"/>',
      rect(1030,205,640,760,"#080B10",40,"#3A4654",3),rect(1054,229,592,712,SURFACE,28),
      txt(1100,283,"СЕЙЧАС ЧИТАЕШЬ",13,MUTED,750,spacing=1.8),
      rect(1100,325,500,310,PAPER,18),rect(1135,358,430,244,"#E7E5DE",8),
      txt(1172,410,"BOOKREADER  /  КОЛЛЕКЦИЯ",12,"#65717D",750,spacing=1.2),
      txt(1172,488,"Тихое",48,INK,700,SERIF),txt(1172,545,"искусство",48,INK,700,SERIF),txt(1172,585,"замечать главное",20,"#52606D",450,SERIF),
      txt(1100,694,"Тихое искусство замечать главное",25,WHITE,750),txt(1100,730,"Анна Миронова",16,MUTED,500),
      rect(1100,777,500,6,"#3A4654",3),rect(1100,777,208,6,BLUE,3),
      txt(1100,817,"08:42",13,MUTED,600),txt(1600,817,"24:10",13,MUTED,600,anchor="end"),
      rect(1260,850,170,54,BLUE,27),'<path d="M1328 865L1328 889L1348 877Z" fill="#F8F8F1"/>',txt(1375,884,"Слушать",15,WHITE,700)]
c += [rect(0,1050,1920,700,PAPER),txt(128,1150,"ОДНА БИБЛИОТЕКА — ДВА СПОСОБА",15,BLUE,800,spacing=2),
      txt(128,1242,"Читай глазами.",57,INK,800),txt(128,1310,"Слушай ушами.",57,INK,800),
      txt(132,1380,"BookReader подстраивается под момент, а не наоборот.",22,"#5D6873",450),
      rect(128,1450,790,235,"#FFFFFF",22,"#D9DDE0",2),rect(165,1488,104,104,"#EAF3FC",22),
      path("M190 1520Q218 1500 244 1520V1566Q218 1548 190 1566Z M218 1518V1564",BLUE,5),
      txt(305,1530,"Читать",30,INK,800),txt(305,1572,"Текст под рукой — на большом экране",18,"#5D6873",450),
      txt(305,1604,"или с телефона. Возвращайся к закладке.",18,"#5D6873",450),
      rect(960,1450,830,235,"#EAF3FC",22,"#C9DFF2",2),rect(997,1488,104,104,"#D5EAFE",22),
      path("M1020 1540A29 29 0 0 1 1078 1540M1020 1540V1563M1078 1540V1563",BLUE,5),
      txt(1138,1530,"Слушать",30,INK,800),txt(1138,1572,"Продолжай историю в дороге, на прогулке",18,"#5D6873",450),
      txt(1138,1604,"или когда руки заняты.",18,"#5D6873",450)]
c += [rect(0,1750,1920,760,BG),txt(128,1850,"ПРОСТОЙ СЦЕНАРИЙ. БОЛЬШЕ ВОЗМОЖНОСТЕЙ.",15,BLUE,800,spacing=2),
      txt(128,1940,"Продолжай с того места,",54,WHITE,800),txt(128,2005,"где остановился.",54,WHITE,800)]
for i,(num,title,body) in enumerate([("01","Твоя библиотека","Собирай книги в одном личном пространстве."),
                                    ("02","Один ритм","Переключайся между чтением и аудио."),
                                    ("03","Без лишнего","Главное содержание — без визуального шума.")]):
    x=128+i*560
    c += [rect(x,2110,520,250,SURFACE,22,LINE,1),txt(x+34,2170,num,16,BLUE,800,spacing=1.5),
          txt(x+34,2240,title,28,WHITE,750),txt(x+34,2300,body,17,MUTED,450)]
c += [rect(0,2510,1920,720,"#141A22"),txt(128,2610,"НАЧНИ СО СЛЕДУЮЩЕЙ ГЛАВЫ",15,BLUE,800,spacing=2),
      txt(128,2700,"Найди историю под настроение.",50,WHITE,800)]
for i,(title,author,paper,col) in enumerate([("Тихое искусство","Анна Миронова","#E8E6DE","#1C2733"),
                                              ("Город без спешки","Марк Левин","#D9E8F2","#243949"),
                                              ("После последней главы","Елена Орлова","#E9D9D0","#523E38"),
                                              ("Музыка страниц","Илья Савин","#DCE3D8","#304438")]):
    x=128+i*420
    c += [rect(x,2805,360,330,SURFACE,18,LINE,1),rect(x+26,2830,130,220,paper,9),
          txt(x+43,2870,"BOOKREADER",9,"#65717D",750,spacing=1.1),
          txt(x+43,2940,title.split()[0],20,col,750,SERIF),
          txt(x+43,2970," ".join(title.split()[1:]),18,col,700,SERIF),
          txt(x+43,3022,"READ / LISTEN",8,col,700,spacing=1.2),
          txt(x+182,2895,title,20,WHITE,700),txt(x+182,2930,author,15,MUTED,450),
          rect(x+182,2990,140,42,BLUE,10),txt(x+252,3017,"Открыть",13,WHITE,750,anchor="middle")]
c += [rect(0,3230,1920,280,BLUE),txt(128,3342,"Твоя следующая история уже ждёт.",46,WHITE,800),
      txt(132,3400,"Выбери книгу и продолжай в удобном формате.",21,WHITE,500),
      rect(1510,3310,270,68,PAPER,14),txt(1645,3354,"Открыть каталог",17,INK,800,anchor="middle"),
      rect(0,3510,1920,90,"#080B10"),txt(128,3565,"BOOKREADER",20,WHITE,800,spacing=1.5),
      txt(420,3565,"Каталог",15,MUTED,500),txt(550,3565,"Возможности",15,MUTED,500),
      txt(745,3565,"Поддержка",15,MUTED,500),txt(1790,3565,"ЧИТАТЬ  •  СЛУШАТЬ",13,MUTED,700,anchor="end",spacing=1.2)]
write("13_Главная_страница.svg",1920,3600,"".join(c))

def post_base(kicker,number):
    return [rect(0,0,1080,1350,BG),'<circle cx="890" cy="230" r="330" fill="#1D2A38" opacity=".28"/>',
            txt(72,86,kicker,18,BLUE,800,spacing=2),txt(1008,86,number,16,MUTED,650,anchor="end"),
            line(72,127,1008,127,LINE,2),line(72,1275,1008,1275,LINE,2),
            logo(72,1190,.27),txt(175,1232,"BOOKREADER",21,WHITE,800,spacing=1.4),
            txt(1008,1232,"ЧИТАТЬ  •  СЛУШАТЬ",13,MUTED,700,anchor="end",spacing=1.4)]

c=post_base("СОЦИАЛЬНЫЕ СЕТИ / ПОСТ 01","01 / 03")
c += [txt(72,250,"Твоя следующая",74,WHITE,800),txt(72,340,"история ближе,",74,WHITE,800),txt(72,430,"чем кажется.",74,BLUE,800),
      txt(76,510,"Читай на экране или слушай в дороге.",24,MUTED,450),
      rect(72,600,936,500,SURFACE,28,LINE,2),rect(315,660,450,360,PAPER,18),
      txt(360,715,"BOOKREADER / COLLECTION",13,"#65717D",750,spacing=1.4),
      txt(360,815,"Истории",58,INK,700,SERIF),txt(360,885,"в твоём",58,INK,700,SERIF),
      txt(360,955,"ритме.",58,BLUE,700,SERIF),wave(360,990,1.1),
      rect(725,1050,210,48,BLUE,12),txt(830,1082,"Выбрать книгу",15,WHITE,750,anchor="middle")]
write("14_Соцсети_Пост_01.svg",1080,1350,"".join(c))

c=post_base("СОЦИАЛЬНЫЕ СЕТИ / ПОСТ 02","02 / 03")
c += [txt(72,250,"Читай, когда",76,WHITE,800),txt(72,345,"удобно.",76,WHITE,800),
      txt(72,445,"Слушай, когда",76,BLUE,800),txt(72,540,"руки заняты.",76,BLUE,800),
      rect(72,640,444,420,PAPER,24),rect(564,640,444,420,"#18283A",24,BLUE,2),
      path("M185 760Q290 700 394 760V900Q290 850 185 900Z M290 750V885",BLUE,7),
      txt(294,970,"ЧТЕНИЕ",18,INK,800,anchor="middle",spacing=1.5),
      path("M700 825A80 80 0 0 1 860 825M700 825V900M860 825V900",BLUE,10),
      txt(782,970,"АУДИО",18,WHITE,800,anchor="middle",spacing=1.5),
      txt(72,1130,"Один сервис — два способа оставаться",23,MUTED,500),
      txt(72,1168,"внутри любимой истории.",23,MUTED,500)]
write("15_Соцсети_Пост_02.svg",1080,1350,"".join(c))

c=post_base("СОЦИАЛЬНЫЕ СЕТИ / ПОСТ 03","03 / 03")
c += [txt(72,245,"Не теряй",78,WHITE,800),txt(72,340,"свою страницу.",78,WHITE,800),
      txt(72,430,"Продолжай.",78,BLUE,800),rect(72,535,936,520,SURFACE,28,LINE,2),
      txt(130,610,"ТВОЯ БИБЛИОТЕКА",15,BLUE,800,spacing=2),
      rect(130,660,320,300,PAPER,14),txt(175,730,"Глава 08",18,"#5E6B78",700),
      txt(175,805,"Тихое",42,INK,700,SERIF),txt(175,855,"искусство",42,INK,700,SERIF),
      txt(175,920,"замечать главное",18,"#52606D",450,SERIF),
      txt(510,710,"Последнее место",26,WHITE,750),txt(510,752,"прочтения сохранено.",20,MUTED,450),
      rect(510,810,420,8,"#3D4B5A",4),rect(510,810,260,8,BLUE,4),
      txt(510,865,"Глава 8 из 14",17,MUTED,600),rect(510,910,220,58,BLUE,14),
      txt(620,948,"Продолжить",17,WHITE,750,anchor="middle"),
      txt(72,1135,"Твоя история остаётся там, где ты её оставил.",21,MUTED,500)]
write("16_Соцсети_Пост_03.svg",1080,1350,"".join(c))

c=[rect(0,0,1080,1920,BG),'<circle cx="850" cy="270" r="380" fill="#1D2A38" opacity=".3"/>',
   txt(64,86,"BOOKREADER  /  STORY 01",18,BLUE,800,spacing=2),txt(1016,86,"01 / 02",16,MUTED,650,anchor="end"),
   line(64,125,1016,125,LINE,2),txt(64,280,"Тишина.",94,WHITE,800),txt(64,390,"Страница.",94,WHITE,800),
   txt(64,500,"Ты.",94,BLUE,800),txt(68,605,"Время для истории — в твоём ритме.",26,MUTED,500),
   rect(116,730,848,710,SURFACE,32,LINE,2),txt(174,800,"ТЕКСТОВЫЙ РЕЖИМ",16,BLUE,800,spacing=1.8),
   rect(174,855,732,430,PAPER,18),txt(230,930,"Глава 08",18,"#596575",700),
   txt(230,1010,"Тихое искусство",42,INK,700,SERIF),txt(230,1082,"замечать главное",42,INK,700,SERIF),
   line(230,1130,850,1130,"#CBD0D2",2),txt(230,1190,"Иногда самое важное происходит",23,"#4C5C68",450,SERIF),
   txt(230,1230,"между строк. Остановись и послушай",23,"#4C5C68",450,SERIF),
   txt(230,1270,"себя — у истории есть время.",23,"#4C5C68",450,SERIF),
   rect(174,1330,732,6,"#3D4B5A",3),rect(174,1330,340,6,BLUE,3),
   rect(116,1510,848,100,BLUE,18),txt(540,1572,"Открыть библиотеку",23,WHITE,750,anchor="middle"),
   txt(540,1720,"ЧИТАТЬ  •  СЛУШАТЬ",18,MUTED,700,anchor="middle",spacing=2),
   line(64,1810,1016,1810,LINE,2),txt(64,1870,"BOOKREADER",17,WHITE,800,spacing=1.5),
   txt(1016,1870,"КНИГИ В ТВОЁМ РИТМЕ",14,MUTED,700,anchor="end",spacing=1.2)]
write("17_Соцсети_Сторис_01.svg",1080,1920,"".join(c))

c=[rect(0,0,1080,1920,"#0B1017"),'<circle cx="820" cy="330" r="360" fill="#16314B" opacity=".42"/>',
   txt(64,86,"BOOKREADER  /  STORY 02",18,BLUE,800,spacing=2),txt(1016,86,"02 / 02",16,MUTED,650,anchor="end"),
   line(64,125,1016,125,LINE,2),txt(64,270,"Когда нет",92,WHITE,800),txt(64,375,"времени",92,WHITE,800),
   txt(64,480,"смотреть —",92,WHITE,800),txt(64,585,"слушай.",92,BLUE,800),
   txt(68,685,"История может идти рядом.",26,MUTED,500),
   rect(100,800,880,650,SURFACE,34,LINE,2),rect(175,875,730,310,"#17283A",24),
   txt(225,945,"СЕЙЧАС ЗВУЧИТ",15,BLUE,800,spacing=1.8),
   txt(225,1030,"Город без спешки",38,WHITE,750,SERIF),txt(225,1080,"Марк Левин",20,MUTED,500),
   wave(225,1120,1.8),rect(175,1230,730,5,"#3D4B5A",3),rect(175,1230,310,5,BLUE,3),
   txt(175,1275,"12:48",15,MUTED,600),txt(905,1275,"36:05",15,MUTED,600,anchor="end"),
   rect(405,1320,270,76,BLUE,38),'<path d="M522 1340L522 1376L552 1358Z" fill="#F8F8F1"/>',
   txt(580,1368,"Слушать",23,WHITE,750),rect(100,1510,880,102,PAPER,18),
   txt(540,1574,"Перейти в BookReader",22,INK,800,anchor="middle"),
   txt(540,1720,"ПРОДОЛЖАЙ ИСТОРИЮ В ДОРОГЕ",17,MUTED,750,anchor="middle",spacing=1.4),
   line(64,1810,1016,1810,LINE,2),txt(64,1870,"BOOKREADER",17,WHITE,800,spacing=1.5),
   txt(1016,1870,"ЧИТАТЬ  •  СЛУШАТЬ",14,MUTED,700,anchor="end",spacing=1.2)]
write("18_Соцсети_Сторис_02.svg",1080,1920,"".join(c))

c=[rect(0,0,1920,1080,BG),'<circle cx="960" cy="480" r="420" fill="#1D2A38" opacity=".2"/>',
   rect(0,0,1920,110,BG,0,LINE,1),logo(112,23,.37),txt(214,65,"BOOKREADER",26,WHITE,800,spacing=1.2),
   txt(1450,66,"Каталог",17,MUTED,550),txt(1585,66,"Возможности",17,MUTED,550),txt(1770,66,"Поддержка",17,MUTED,550,anchor="end"),
   txt(960,330,"404",172,BLUE,800,anchor="middle"),rect(835,395,250,180,SURFACE,18,LINE,2),
   path("M900 445Q960 415 1020 445V535Q960 505 900 535Z M960 445V535",BLUE,6),
   path("M885 420Q960 375 1035 420",BLUE,5),
   txt(960,680,"Кажется, эта страница потерялась.",42,WHITE,800,anchor="middle"),
   txt(960,738,"Но твоя следующая история всё ещё рядом.",22,MUTED,450,anchor="middle"),
   rect(790,800,340,68,BLUE,14),txt(960,844,"Вернуться на главную",18,WHITE,750,anchor="middle"),
   txt(960,930,"ИЛИ ОТКРОЙ КАТАЛОГ И ВЫБЕРИ СЛЕДУЮЩУЮ КНИГУ",14,MUTED,700,anchor="middle",spacing=1.2),
   rect(0,1010,1920,70,"#080B10"),txt(120,1054,"BOOKREADER",17,WHITE,800,spacing=1.5),
   txt(1800,1054,"ЧИТАТЬ  •  СЛУШАТЬ",14,MUTED,700,anchor="end",spacing=1.2)]
write("19_Страница_404.svg",1920,1080,"".join(c))
