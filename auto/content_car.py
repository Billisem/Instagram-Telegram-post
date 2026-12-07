# carousel specs. theme topik|kiip
def C(a, b, c=""):
    return {"a": a, "b": b, "c": c}

def Q(q, o):
    return {"q": q, "o": o}

CAR = {}

CAR["k10"] = dict(theme="kiip", tag="KIIP 5 · 한국의 상징 (1)", tgtitle="📚 KIIP 5 · 한국의 상징 (1)",
 cap="KIIP 5-bosqich | 한국의 상징 (1-qism)\n태극기, 애국가, 무궁화, 한글: imtihonda albatta chiqadi.\nMini test oxirida, javoblari keyingi slaydda. Saqlab qo'ying!\nErtaga shu mavzuda video: 6 ta bayram (태극기 다는 날).\n\n#KIIP #KIIP5 #사회통합프로그램 #koreya #한국의상징",
 slides=[
 dict(type="cover", kicker="KIIP 5-bosqich", title="한국의 상징", l1="Koreya ramzlari", sub="1-qism", chips=["태극기", "애국가", "무궁화", "한글"], blurb="Imtihonda albatta chiqadi.\n4 ta kartochka, hammasini yodlab oling."),
 dict(type="cards", head="태극기", sub="Davlat bayrog'i", rows=[
   C("흰색 · Oq", "밝음 · 순수 · 평화", "yorug'lik, poklik, tinchlik"),
   C("빨강 · Qizil", "존귀", "oliyjanoblik"),
   C("파랑 · Ko'k", "희망", "umid"),
   C("태극 · Markaz", "조화로운 우주", "uyg'un olam"),
   C("4괘 · To'rt belgi", "건 하늘 · 곤 땅 · 감 물 · 리 불", "osmon, yer, suv, olov")]),
 dict(type="cards", head="애국가 · 무궁화", sub="Madhiya va gul", rows=[
   C("국가", "애국가", "Vatanni sevish qalbi bilan yozilgan qo'shiq. 4 band + naqorat (후렴)"),
   C("국화", "무궁화", "Abadiy gullab, so'lmaydigan gul (영원히 피고 또 피어서 지지 않는 꽃)"),
   C("국가 문장", "무궁화 + 태극기", "Muhim hujjat, orden, prezident taqdirnomasi, pasportda ishlatiladi")]),
 dict(type="cards", head="한글", sub="Koreys yozuvi", rows=[
   C("1443-yil", "세종대왕 (Sejong) yaratgan", "24 harf = 자음 14 + 모음 10"),
   C("자음 · undosh", "발음기관 shakli", "혀, 목, 입술 (til, tomoq, lab)"),
   C("모음 · unli", "하늘 · 땅 · 사람 shakli", "osmon, yer, inson"),
   C("한글날", "10월 9일", "9-oktabr, Koreys yozuvi bayrami")]),
 dict(type="quiz", qs=[
   Q("1) 세종대왕이 만들었다.\n    10월 9일에 기념한다.", "① 한글   ② 태극기   ③ 애국가   ④ 국가 문장"),
   Q("2) 태극기, 애국가, 무궁화의 공통점은?", "① 복지   ② 상징   ③ 기원   ④ 문화"),
   Q("3) 태극기의 파랑은 무엇을 나타낼까?", "① 존귀   ② 희망   ③ 평화   ④ 조화")]),
 dict(type="answers", ans=[dict(a="① 한글", e="Sejong yaratgan, 10/9 한글날"), dict(a="② 상징", e="태극기, 애국가, 무궁화 = 한국의 상징"), dict(a="② 희망", e="빨강 = 존귀, 파랑 = 희망")], foot="Ertaga shu mavzuda video: 태극기 다는 날")])

CAR["t14"] = dict(theme="topik", tag="TOPIK 3–4 · Grammatika", tgtitle="📚 TOPIK 3–4 · Grammatika",
 cap="TOPIK 3-4 | Grammatika: -다 보니(까)\n\"Qilaverib, natijada...\" ma'nosini beradi.\n한국 음식을 자주 먹다 보니 매운 음식도 잘 먹게 됐어요.\n\n-다 보면 bilan farqi va mini test slaydlarda. Saqlab qo'ying, ertaga shu mavzuda video chiqadi!\n\n#TOPIK #TOPIK2 #koreystili #한국어 #다보니",
 slides=[
 dict(type="cover", kicker="TOPIK 3–4 · Grammatika", title="-다 보니(까)", l1="Qilaverib, natijada...", sub="Qanday natijaga kelganini ifodalaydi", chips=["-다 보니", "-다 보면", "natija", "o'tgan"], blurb="Bu qolipni bilmasangiz, o'qish va\ntinglash savollarida adashasiz."),
 dict(type="cards", head="Ma'nosi", sub="", rows=[
   C("Fe'l +", "-다 보니(까)", "Biror ishni davom ettirib, natijada yangi holat yoki yangi narsani bilib olish"),
   C("Misol", "공부하다 보니 한국어가 재미있어졌어요.", "O'qiyverib, koreys tili qiziq bo'lib qoldi."),
   C("Natija qismi", "o'tgan zamon yoki hozirgi holat", "Natija allaqachon bo'lgan")]),
 dict(type="cards", head="3 ta misol", sub="", rows=[
   C("", "한국 음식을 자주 먹다 보니 매운 음식도 잘 먹어요.", "Koreys taomini tez-tez yeyverib, achchiq taomni ham yaxshi yeyman."),
   C("", "일을 하다 보니까 시간 가는 줄 몰랐어요.", "Ishlayverib, vaqt o'tganini bilmay qoldim."),
   C("", "친구와 이야기하다 보니 버스를 놓쳤어요.", "Do'st bilan gaplashib o'tirib, avtobusni o'tkazib yubordim.")]),
 dict(type="cards", head="Chalkashtirmang!", sub="", rows=[
   C("-다 보니: natija bo'lgan", "운동을 하다 보니 건강해졌어요.", "Mashq qilib yurib, sog'lom bo'lib qoldim. (bo'lgan)"),
   C("-다 보면: kelajak taxmini", "계속 연습하다 보면 잘하게 될 거예요.", "Davom etsangiz, yaxshi bo'lasiz. (bo'ladi)"),
   C("XATO", "공부하다 보니 합격할 거예요 (X)", "-다 보니 dan keyin kelasi zamon, buyruq, taklif kelmaydi")]),
 dict(type="quiz", qs=[
   Q("1) 매일 운동을 하(____) 건강해졌어요.", "① -다 보니   ② -다 보면   ③ -려고   ④ -는데도"),
   Q("2) 계속 연습하(____) 잘하게 될 거예요.", "① -다 보니   ② -다 보면   ③ -고 나서   ④ -아서"),
   Q("3) 이사를 오(____) 이웃과 친해졌어요.", "① -다 보니   ② -다 보면   ③ -(으)려면   ④ -(으)ㄹ수록")]),
 dict(type="answers", ans=[dict(a="① -다 보니", e="Natija bo'lgan (건강해졌어요)"), dict(a="② -다 보면", e="Kelajak taxmini (될 거예요)"), dict(a="① -다 보니", e="Natija bo'lgan (친해졌어요)")], foot="Ertaga shu mavzuda video")])

CAR["k17"] = dict(theme="kiip", tag="KIIP 5 · 가족", tgtitle="📚 KIIP 5 · 가족",
 cap="KIIP 5-bosqich | 가족 (oila)\n핵가족, 확대가족, 호칭 (murojaat), 촌수 (qarindoshlik darajasi): hammasi bir postda.\nMini test oxirida, javoblari keyingi slaydda. Saqlab qo'ying!\nErtaga shu mavzuda video: 호칭 va 촌수.\n\n#KIIP #KIIP5 #사회통합프로그램 #가족 #koreya",
 slides=[
 dict(type="cover", kicker="KIIP 5-bosqich", title="가족", l1="Koreya oilasi", sub="Oila turlari, murojaat, qarindoshlik", chips=["핵가족", "확대가족", "호칭", "촌수"], blurb="Imtihonda tez-tez chiqadi.\nHammasini jadval bilan yodlab oling."),
 dict(type="cards", head="가족 형태", sub="Oila shakli", rows=[
   C("과거 · Ilgari", "확대가족", "Bir necha avlod birga yashagan"),
   C("현재 · Hozir", "핵가족", "Ota-ona + turmushga chiqmagan farzand"),
   C("증가 · Ko'paymoqda", "1인 가구 · 부부 가구", "Yolg'iz yoki faqat er-xotin yashaydi"),
   C("높아짐 · Oshmoqda", "결혼 연령", "Nikoh yoshi oshib bormoqda")]),
 dict(type="cards", head="가족 문화", sub="Oila madaniyati", rows=[
   C("", "유대관계", "Oila rishtasi shaxsiy baxt bilan teng muhim. 명절, 제삿날, 생일, 어버이날: oila yig'iladi"),
   C("", "전통: 유교 · 효", "Hurmat (효) ta'sirida tartib va rollar aniq bo'lgan (서열, 역할)"),
   C("", "현재: 변화", "Muhim ishni birga hal qiladi, ro'zg'or va bola tarbiyasida er-xotin birga. Oilaviy sayohat ham ko'paymoqda")]),
 dict(type="cards", head="호칭", sub="Murojaat", rows=[
   C("부부 · Er-xotin", "여보 · 당신", "Farzand bo'lsa: OO아빠 / OO엄마"),
   C("Turmush o'rtog'ining ota-onasi", "아버님 · 어머님", "Xotin: 시아버지, 시어머니. Er: 장인어른, 장모님"),
   C("Kelinga (며느리)", "새아가 → 어멈아", "Farzand tug'ilmasdan: 새아가. Tug'gandan keyin: 어멈아"),
   C("Kuyovga (사위)", "성 + 서방", "Kuyov Pak bo'lsa: 박서방")]),
 dict(type="cards", head="촌수", sub="Qarindoshlik darajasi", rows=[
   C("부부 · Er-xotin", "촌수 yo'q", ""),
   C("부모 ↔ 자녀", "1촌", ""),
   C("형제자매 · Aka-uka, opa-singil", "2촌", ""),
   C("Mening 남동생 ↔ mening farzandim", "3촌", ""),
   C("남동생의 자녀 ↔ mening farzandim", "4촌 (사촌)", "")], foot="Eslab qoling: ota-ona 1, aka-uka 2."),
 dict(type="quiz", qs=[
   Q("1) Ko'p avlod birga yashaydi = (가)\n    Ota-ona + yolg'iz farzand = (나)", "① 확대-1인   ② 확대-핵   ③ 핵-확대   ④ 1인-확대"),
   Q("2) 한국 가족 문화로 틀린 것은?", "① 가족 유대관계 중시\n② 명절에 가족이 모임\n③ 전통 가족은 평등한 관계 중시\n④ 부부가 육아에 함께 참여"),
   Q("3) 형제자매는 (가)촌,\n    내 동생과 내 자녀는 (나)촌", "① 1-2   ② 2-3   ③ 3-4   ④ 0-1")]),
 dict(type="answers", ans=[dict(a="② 확대-핵", e="확대가족 = ko'p avlod, 핵가족 = ota-ona + bola"), dict(a="③", e="Tartib va rollar aniq bo'lgan, tenglik emas"), dict(a="② 2-3", e="형제자매 2촌, 동생과 내 자녀 3촌")], foot="Ertaga shu mavzuda video: 호칭 va 촌수")])

CAR["t21"] = dict(theme="topik", tag="TOPIK 3–4 · Grammatika", tgtitle="📚 TOPIK 3–4 · Grammatika",
 cap="TOPIK 3-4 | Grammatika: -(으)ㄹ수록\n\"Qancha ... shuncha ...\" ma'nosini beradi.\n한국어는 배울수록 재미있어요.\n\nBirikish qoidasi, xato va mini test slaydlarda. Saqlab qo'ying, ertaga shu mavzuda video chiqadi!\n\n#TOPIK #TOPIK2 #koreystili #한국어 #ㄹ수록",
 slides=[
 dict(type="cover", kicker="TOPIK 3–4 · Grammatika", title="-(으)ㄹ수록", l1="Qancha ... shuncha ...", sub="Bir holat kuchaygan sari boshqasi ham kuchayadi", chips=["-(으)ㄹ수록", "더", "-(으)면", "qoida"], blurb="TOPIK o'qish qismida tez-tez uchraydi."),
 dict(type="cards", head="Ma'nosi", sub="", rows=[
   C("Fe'l / sifat +", "-(으)ㄹ수록", "Bir holat oshgan sari, ikkinchisi ham shunga qarab o'zgaradi"),
   C("Misol", "한국어는 배울수록 재미있어요.", "Koreys tili o'rgangan sari qiziq."),
   C("Kuchaytirish", "-(으)면 -(으)ㄹ수록", "많으면 많을수록 좋아요. Qancha ko'p bo'lsa, shuncha yaxshi.")]),
 dict(type="cards", head="Birikish", sub="", rows=[
   C("Unli bilan tugasa", "가다 → 갈수록", "-ㄹ수록"),
   C("Undosh bilan tugasa", "먹다 → 먹을수록", "-을수록"),
   C("ㄹ undoshi bilan tugasa", "살다 → 살수록 (살을수록 X)", "ㄹ undoshi tushmaydi, -수록 qo'shiladi")]),
 dict(type="cards", head="Misollar", sub="", rows=[
   C("", "나이가 들수록 시간이 빨리 가는 것 같아요.", "Yosh ulg'aygan sari vaqt tez o'tadiganday."),
   C("", "연습을 많이 할수록 실력이 늘어요.", "Ko'p mashq qilgan sari mahorat oshadi."),
   C("XATO", "배웠을수록 재미있어요 (X)", "-(으)ㄹ수록 oldida o'tgan zamon (-았/었-) kelmaydi")]),
 dict(type="quiz", qs=[
   Q("1) 연습을 많이 할(____) 실력이 늘어요.", "① -수록   ② -ㄹ 뻔했다   ③ -ㄴ 채로   ④ -(으)려고"),
   Q("2) 멀리 사(____) 가족이 보고 싶어요.", "① 살수록   ② 살을수록   ③ 살았을수록   ④ 사는수록"),
   Q("3) 많으면 (____) 좋아요.", "① 많을수록   ② 많아서   ③ 많았을수록   ④ 많은데")]),
 dict(type="answers", ans=[dict(a="① -수록", e="Qancha ko'p mashq, shuncha mahorat"), dict(a="① 살수록", e="ㄹ undoshi tushmaydi"), dict(a="① 많을수록", e="-(으)면 -(으)ㄹ수록 kuchaytirish")], foot="Ertaga shu mavzuda video")])

CAR["k24"] = dict(theme="kiip", tag="KIIP 5 · 일터", tgtitle="📚 KIIP 5 · 일터",
 cap="KIIP 5-bosqich | 일터 (ish joyi)\n주5일제, 52시간, 교대 근무, 회식: imtihonga kerakli hamma narsa.\nMini test oxirida, javoblari keyingi slaydda. Saqlab qo'ying!\nErtaga shu mavzuda video.\n\n#KIIP #KIIP5 #사회통합프로그램 #일터 #koreya",
 slides=[
 dict(type="cover", kicker="KIIP 5-bosqich", title="일터", l1="Koreyada ish joyi", sub="Ish vaqti, madaniyat, ayollar mehnati", chips=["주5일제", "52시간", "교대 근무", "회식"], blurb="Raqamlarni yodlab oling:\n9-18, 8 soat, haftasiga 52 soat."),
 dict(type="cards", head="일하는 나이", sub="Ish yoshi", rows=[
   C("만 15세 이상", "Ishlash mumkin", "Odatda 20-yoshlar boshida yoki o'rtasida boshlanadi"),
   C("60세 전후", "Ish faoliyati tugash yoshi", "Ko'pchilik shu yoshgacha ishlaydi"),
   C("선호 · Afzal ko'radi", "공무원 · 공기업", "Barqaror (안정적) ish joyi afzal"),
   C("은퇴 후", "Yangi kasb yoki 창업", "Nafaqadan keyin ham ishlaydi")]),
 dict(type="cards", head="여성의 경제 활동", sub="Ayollar mehnati", rows=[
   C("", "남녀 비율 차이 감소", "Ilgari ko'pchilik xodim erkak edi, hozir farq kamaydi"),
   C("", "맞벌이 부부 증가", "Er-xotin ikkalasi ishlaydi"),
   C("", "경력 단절", "Tug'ruq va bola tarbiyasi sabab ishdan ketish"),
   C("", "재취업 · 창업 지원", "Qayta ishga kirish va biznes ochishga yordam siyosati")]),
 dict(type="cards", head="근무 시간", sub="Ish vaqti", rows=[
   C("Odatiy vaqt", "오전 9시 ~ 오후 6시", "12 atrofida 1 soat tushlik, kuniga 8 soat"),
   C("시간 외 근무", "Qo'shimcha ish soati", "Ish qolsa, ishda qoladi"),
   C("주52시간 · 주5일제", "Haftada 52 soatgacha, dushanba-juma", "Haftalik umumiy ish vaqti 52 soatdan oshmasligi kerak"),
   C("교대 근무", "Navbatma-navbat ishlash", "24 soat xizmat: 경찰서, 소방서, 병원, 공항")]),
 dict(type="cards", head="직장 문화 · 회식", sub="Ish madaniyati", rows=[
   C("회식", "Ishdan keyin jamoaviy ovqat", "Ba'zan kechgacha davom etadi"),
   C("최근 · Hozir", "회식 kamaymoqda", "Ish va hayot muvozanati (워라밸), shaxsiy fikrga hurmat"),
   C("Yangi usul", "영화 · 공연 · 스포츠", "Hamma qatnasha oladigan usul ko'paymoqda")]),
 dict(type="quiz", qs=[
   Q("1) 월~금 근무 = (가), 24시간 번갈아 근무 = (나)", "① 주5일제 - 교대 근무\n② 주5일제 - 시간외 근무\n③ 주52시간제 - 시간외 근무\n④ 주52시간제 - 교대 근무"),
   Q("2) 옳은 것은?", "① 만 15세 이상 대부분 일한다\n② 공무원 인기가 높지 않다\n③ 안정적인 일터를 선호한다\n④ 은퇴 후에는 일하지 않는다"),
   Q("3) 옳지 않은 것은?", "① 9시~6시 근무\n② 시간 외 근무를 하기도 한다\n③ 일주일 근무는 40시간 이내\n④ 주5일제가 적용된다")]),
 dict(type="answers", ans=[dict(a="① 주5일제 - 교대 근무", e="Dushanba-juma = 주5일제, navbat = 교대"), dict(a="③", e="공무원, 공기업 va barqaror ish afzal"), dict(a="③", e="To'g'risi: 52시간 ichida")], foot="Ertaga shu mavzuda video")])

CAR["t28"] = dict(theme="topik", tag="TOPIK 3–4 · Grammatika", tgtitle="📚 TOPIK 3–4 · Grammatika",
 cap="TOPIK 3-4 | Grammatika: -고 말다\n\"Oxiri ... qilib qo'ydim\" (afsus) yoki \"albatta ... qilaman\" (qat'iyat).\n늦잠을 자서 비행기를 놓치고 말았어요.\n\nIkki ma'nosi va mini test slaydlarda. Saqlab qo'ying, ertaga shu mavzuda video chiqadi!\n\n#TOPIK #TOPIK2 #koreystili #한국어 #고말다",
 slides=[
 dict(type="cover", kicker="TOPIK 3–4 · Grammatika", title="-고 말다", l1="Oxiri qilib qo'ydim...", sub="Afsus yoki qat'iyat: 2 ta ma'no", chips=["-고 말았다", "-고 말겠다", "afsus", "qat'iyat"], blurb="Bitta qolip, ikki xil ma'no.\nTOPIK da shuni ajratish kerak."),
 dict(type="cards", head="Ma'nosi", sub="", rows=[
   C("1) -고 말았다", "Istamagan natija (afsus)", "Oxiri ... bo'lib qoldi, qilib qo'ydim"),
   C("Misol", "늦잠을 자서 비행기를 놓치고 말았어요.", "Uxlab qolib, oxiri samolyotga kechikib qoldim."),
   C("2) -고 말겠다", "Qat'iyat", "Albatta ... qilaman"),
   C("Misol", "이번에는 꼭 합격하고 말겠어요.", "Bu safar albatta o'taman.")]),
 dict(type="cards", head="Misollar", sub="", rows=[
   C("", "그는 결국 포기하고 말았다.", "U oxir-oqibat taslim bo'ldi."),
   C("", "비밀번호를 잊어버리고 말았어요.", "Parolni unutib qo'ydim."),
   C("", "컵을 떨어뜨리고 말았어요.", "Stakanni tushirib yubordim.")]),
 dict(type="cards", head="Esda tuting", sub="", rows=[
   C("Faqat fe'l bilan", "먹고 말았다 ✓", "Sifat bilan kelmaydi: 예쁘고 말았다 (X)"),
   C("Ko'pincha 결국 bilan", "결국 ... 고 말았다", "Oxir-oqibat natijani bildiradi"),
   C("Yaqin shakl", "-아/어 버리다", "Xuddi shu ma'no: 잊어버렸어요 = 잊고 말았어요")]),
 dict(type="quiz", qs=[
   Q("1) 알람을 못 들어서 지각하(____).", "① -고 말았어요   ② -고 싶어요   ③ -고 있어요   ④ -고 나서"),
   Q("2) 이번에는 꼭 합격하(____).", "① -고 말았다   ② -고 말겠다   ③ -고 있다   ④ -고 싶었다"),
   Q("3) 틀린 문장은?", "① 포기하고 말았다\n② 잊어버리고 말았다\n③ 예쁘고 말았다\n④ 넘어지고 말았다")]),
 dict(type="answers", ans=[dict(a="① -고 말았어요", e="Istamagan natija (지각)"), dict(a="② -고 말겠다", e="Qat'iyat: albatta o'taman"), dict(a="③", e="Sifat bilan -고 말다 kelmaydi")], foot="Ertaga shu mavzuda video")])

CAR["k31"] = dict(theme="kiip", tag="KIIP 5 · 교통과 통신", tgtitle="📚 KIIP 5 · 교통과 통신",
 cap="KIIP 5-bosqich | 교통과 통신 (transport va aloqa)\nKTX, 교통카드, 환승 할인, 택배, 와이파이: hammasi bir postda.\nMini test oxirida, javoblari keyingi slaydda. Saqlab qo'ying!\n\n#KIIP #KIIP5 #사회통합프로그램 #교통 #koreya",
 slides=[
 dict(type="cover", kicker="KIIP 5-bosqich", title="교통과 통신", l1="Transport va aloqa", sub="Kundalik hayotda eng kerakli mavzu", chips=["교통카드", "환승 할인", "KTX", "와이파이"], blurb="Imtihonga ham, kundalik hayotga ham kerak."),
 dict(type="cards", head="교통수단", sub="Transport turlari", rows=[
   C("가까운 곳 · Yaqin joy", "버스 · 지하철 · 택시", "Naqd pul yoki 교통카드. Karta bilan chegirma bor"),
   C("먼 곳 · Uzoq joy", "기차 · 고속버스 · 시외버스 · 배 · 비행기", ""),
   C("고속철도 · Tezyurar poyezd", "KTX · SRT", "Boshqa poyezdlar: 새마을호, 무궁화호"),
   C("Ilova", "Real vaqt transport ma'lumoti", "Internet yoki telefon ilovasida ko'rish mumkin")]),
 dict(type="cards", head="대중교통 제도", sub="Jamoat transporti tizimlari", rows=[
   C("환승 할인 제도", "Almashtirib minsa chegirma", "Boshqa transportga o'tganda narx kamayadi"),
   C("버스 도착 안내 서비스", "Avtobus kelish vaqti", "Bekatdagi tablo vaqt va gavjumlikni ko'rsatadi"),
   C("버스 전용 차로제", "Faqat avtobus yo'lagi", "Yo'lning bir qismi faqat avtobus uchun")]),
 dict(type="cards", head="통신수단", sub="Aloqa vositalari", rows=[
   C("우편 · 전화 · 인터넷", "Uzoqdagi odam bilan aloqa", ""),
   C("택배 · Pochta xizmati", "우체국 · 택배업체 · 편의점", ""),
   C("퀵 서비스", "Kun ichida yetkazish", "택배보다 비싸. Mototsikl yoki metro orqali"),
   C("KTX 특송 · 고속버스 소화물", "Uzoq joyga tez yuk", "")]),
 dict(type="cards", head="인터넷", sub="Internet", rows=[
   C("5G · LTE · WiFi", "Dunyoda eng yuqori darajada", "Simsiz internet va 공공 와이파이 tezligi"),
   C("Qayerda?", "버스 · 지하철 · gavjum joylar", "WiFi ga oson ulanish mumkin"),
   C("Yangi", "유튜브 va video platformalar", "Onlayn video platformalar faollashdi")]),
 dict(type="quiz", qs=[
   Q("1) 틀린 것은?", "① 고속철도에는 무궁화호, 새마을호가 있다\n② 가까운 곳은 버스, 지하철, 택시를 이용한다\n③ 교통카드로 요금 할인을 받는다"),
   Q("2) 버스만 이용할 수 있는 차로를 정한 제도는?", "① 버스 전용우선제   ② 버스 전용 차로제\n③ 버스 환승 할인제   ④ 버스 교통 우대제"),
   Q("3) 우편, 전화, 인터넷의 공통점은?", "① 교통 수단   ② 정보 수단\n③ 운송 수단   ④ 통신 수단")]),
 dict(type="answers", ans=[dict(a="①", e="To'g'risi: 고속철도 = KTX, SRT"), dict(a="② 버스 전용 차로제", e="Faqat avtobus yo'lagi"), dict(a="④ 통신 수단", e="Aloqa vositalari")], foot="Yangi yilda davomi: 주거 (turar joy)")])
