"""English and Korean words for the Blog that are written by hand; read by build-english-names.py. One entry per line: Polish | English | Korean.

Sources: K = the Korean game's own text (AllMap.ini, Quest.scr, Message.scr, Dispel.exe), M = English labels on the Korean journal map (Quest.spr).
Everything else is our translation.
"""

read = lambda text: [tuple(x.strip() for x in line.split(' | ')) for line in text.strip().splitlines()]

# English keeps the spelling of the Polish game. Korean: K. Other Polish forms follow the first one after a slash.
PLACES = read('''
Aesh | Aesh | 에쉬
Shereg | Shereg | 쉐레그
Yam | Yam | 얌
Jaken | Jaken | 쟈켄
Lehem | Lehem | 레헴
Komae | Komae | 코마에
Fetae | Fetae | 페테
Varagel | Varagel | 바라젤
Jeya | Jeya | 제야
Youla/Youli | Youla | 율라
Ilem | Ilem | 일렘
Pnewma/Pnewmy/Pnewmie | Pnewma | 프뉴마
Lawa/Lawy/Lawie | Lawa | 라와
Kokav | Kokav | 코카프
Ayal | Ayal | 아얄
Yale | Yale | 얄
Kohale | Kohale | 코하일
Harl | Harl | 할
Hala/Hali | Hala | 하라
Nahashi | Nahashi | 나하시
Sima/Simy/Simie | Sima | 심하
Tamu | Tamu | 타무
Góra Kardia/Górę Kardia | Mount Kardia | 카르디라 산
Watykan/Watykanu/Watykanie/Dwór papieski/Dwór Papieża | Papal Court | 교황청
Wodna Wyspa/Wodną Wyspę/Wyspa Wodna/Wyspie Wodnej | Water Island | 물의 섬
Farma Bogów/Farmy Bogów/Farmie Bogów | Farm of the Gods | 신들의 농원
Ogród Światła/Ogrodu Światła | Garden of Light | 빛의 정원
Labirynt Ciemności/Labiryncie Ciemności | Maze of Darkness | 어둠의 미로
Schody Ziemi | Hill of Earth | 대지의 언덕
''')

# id of the map | short name in the text | the name with "Lochu", or - | English | Korean. English: M, or translated from K where the map has no label. Korean: K.
DUNGEONS = read('''
Loch Goblinów (Jaskinia Goblinów) | Loch Goblinów | Lochu Goblinów | Goblins' Cave | 고블린의 던젼
Loch Bandytów (Jaskinia Bandytów) | Loch Bandytów | Lochu Bandytów | Bandits' Cave | 산적의 던젼
1 poziom Grobowca Ostatniego Papieża | - | - | Former Popes' Tomb, level 1 | 선대교황의 묘 1층
2 poziom Grobowca Ostatniego Papieża | - | - | Former Popes' Tomb, level 2 | 선대교황의 묘 2층
Loch Nhomów (Jaskinia Nhom) | Loch Nhomów | Lochu Nhomów | Gnomes' Cave | 놈의 던젼
1 poziom Lochu Pieczęci | - | - | Dungeon of Seals, level 1 | 하라스 봉인의 던젼 1층
2 poziom Lochu Pieczęci | - | - | Dungeon of Seals, level 2 | 하라스 봉인의 던젼 2층
3 poziom Lochu Pieczęci | - | 3 poziomu Lochu Pieczęci | Dungeon of Seals, level 3 | 하라스 봉인의 던젼 3층
1 poziom Lochu Pieczęci (Harass) | - | - | Dungeon of the Dead, level 1 | 사자의 던젼 1층
2 poziom Lochu Pieczęci (Harass) | - | - | Dungeon of the Dead, level 2 | 사자의 던젼 2층
3 poziom Lochu Pieczęci (Harass) | - | - | Dungeon of the Dead, level 3 | 사자의 던젼 3층
Loch Pieczęci (Harass) | - | - | Dungeon of the Dead | 사자의 던젼
Loch Pieczęci | - | Lochu Pieczęci | Dungeon of Seals | 하라스 봉인의 던젼
1 poziom Lochu Halroma (Sanktuarium Harloma) | 1 poziom Lochu Halroma | - | Halom's Cave, level 1 | 할롬의 던젼 1층
2 poziom Lochu Halroma (Sanktuarium Harloma) | 2 poziom Lochu Halroma | - | Halom's Cave, level 2 | 할롬의 던젼 2층
Loch Halroma | - | Lochu Halroma | Halom's Cave | 할롬의 던젼
Loch Białego Smoka | - | Lochu Białego Smoka | White Dragon's Lair | 화이트 드래곤의 던젼
Loch Yeti (Jama Yeti) | Loch Yeti | Lochu Yeti | Yeti's Cave | 설인의 던젼
Loch Draków (Opuszczona Kopalnia) | Loch Draków | Lochu Draków | Abandoned Mine | 드레이크의 던젼
Loch Wilka (Jaskinia Wilka) | Loch Wilka | Lochu Wilka | Wolves' Cave | 늑대 던젼
Loch Mainamaia (Jaskinia Mainamaia) | Loch Mainamaia | Lochu Mainamaia | Mainomai's Cave | 마이노마이의 던젼
Loch Minotaura | - | Lochu Minotaura | Minotaur's Cave | 미노타우루스의 던젼
Loch Kąsajacego Robaka (Jama Kąsającego Robaka) | Loch Kąsajacego Robaka | - | Biteworm's Cave | 바이트 웜의 던젼
Loch Kościejów | - | Lochu Kościejów | Lich Dungeon | 리치의 던젼
Loch Czerwonego Smoka (Czerwony Smok) | Loch Czerwonego Smoka | Lochu Czerwonego Smoka | Red Dragon's Lair | 레드 드래곤의 던젼
1 poziom Lochu Balroka | - | - | Balrog Dungeon, level 1 | 발록의 던젼 1층
2 poziom Lochu Balroka | - | - | Balrog Dungeon, level 2 | 발록의 던젼 2층
Loch Balroka | - | Lochu Balroka | Balrog Dungeon | 발록의 던젼
Loch Rożców Spuki (Sanktuarium Rożców Corzonów) | Loch Rożców Spuki | Lochu Rożców Spuki | Corns' Sanctuary | 스푸키 콘의 던젼
''')

# People the character files do not list under the Blog's spelling. The rest is read from the Npc*.ref files.
PEOPLE = read('''
Wuj Ronin | Uncle Ron | 백부 론
Fredric | Fredric | 프레드릭
Rewa Chkel/Rewą Chkel/Rewę Chkel/Rewy Chkel | Rewa Chkel | 르와 츠켈
Halrom/Halroma/Halromem | Halom | 할롬
Harass/Harassa | Harass | 하라스
Jusenem Henem | Jusen Hen | 주센 헨
Yassa Hena | Yass Hen | 야스 헨
Bandal Frondo | Bandal Frondo | 반달 프론도
Kranz | Kranz | 크란츠
Lether Mais | Leather Mace | 레더 메이스
Retrim | Retrin | 레트린
Skim | Skim | 스킴
Anemos | Anemos | 아네모스
Paul | Paul | 포올
Fureksu | Fureksu | Fureksu
Kuczy | Kuczy | Kuczy
Jusena Hena | Jusen Hen | 주센 헨
''')

# Item names in other grammatical forms, as used in the tables.
FORMS = {'Rękę Ożywieńca': 'Ręka Ożywieńca', 'Łuskę Czerwonego Smoka': 'Łuska Czerwonego Smoka', 'Łuskę Smoka': 'Łuska Smoka', 'Rybę Pirapi': 'Ryba Pirapi', 'Maskę Maim': 'Maska Maim', 'Księgę Mędrców': 'Księga Mędrców',
         'Orchideę Bogów': 'Orchidea Bogów', 'Fałszywą orchideę': 'Fałszywa orchidea', 'Kartę Światła Tarota': 'Karta Światła Tarota', 'Klejnotów Światła': 'Klejnot Światła', 'Klejnoty Światła': 'Klejnot Światła', 'Mikstur Leb': 'Mikstura Leb',
         'Barwiące pigułki': 'Barwiąca pigułka', 'Naszyjnik księżniczki': 'Naszyjnik księżniczki', 'Klucz do drzwi': 'Klucz bandytów'}

# Table headings, titles, labels and fixed phrases. Attributes: as in the Korean game, which shows them in English.
WORDS = read('''
Mapy lochów | Dungeon Maps | 던젼 지도
Zbrojownia | Armoury | 무기와 방어구
Akcesoria | Items | 아이템
Ulepszenia | Upgrades | 강화
Czary | Spells | 마법
Bestiariusz | Bestiary | 몬스터
Zadania | Quests | 퀘스트
Handel i umiejętności | Trade and Skills | 거래와 기술
Komendy | Commands | 명령어
Hełmy | Helmets | 투구
Togi | Robes | 로브
Zbroje | Armour | 갑옷
Dodatki do zbroi | Accessories | 보호구와 휘장
Spodnie | Trousers | 바지
Buty | Boots | 신발
Tarcze | Shields | 방패
Laski | Staffs | 지팡이
Broń krawędziowa | Edged Weapons | 검류
Broń obuchowa | Blunt Weapons | 도끼류
Broń drzewcowa | Polearms | 창
Łuki | Bows | 활
Przedmioty z zadań | Quest Items | 이벤트 아이템
Magia prosta | Normal Magic | 일반마법
Magia święta | Holy Magic | 선한마법
Czarna magia | Dark Magic | 악한마법
Magia duchów | Spiritual Magic | 정령마법
Zadania główne | Main Quests | 메인 퀘스트
Zadania poboczne | Side Quests | 서브 퀘스트
Nieustalone i niedostępne | Unknown and Unavailable | 미확인 및 이용 불가
Główny wątek | Main Story | 메인 스토리
Strona Dobra | Good Side | 선의 길
Strona Zła | Evil Side | 악의 길
Zakończenie | Ending | 결말
Zadania w Aesh | Quests in Aesh | 에쉬 퀘스트
Zadania w Shereg | Quests in Shereg | 쉐레그 퀘스트
Zadania w Yam | Quests in Yam | 얌 퀘스트
Nagroda nie ustalona | Reward unknown | 보상 미확인
Umiejętności | Skills | 기술
Nauczyciele | Teachers | 스승
Targowanie się | Haggle | 해글
Percepcja | Perception | 퍼셉션
Rozbrajanie pułapek | Disarm Trap | 디스암 트랩
Włamywanie | Lockpick | 락픽
Kieszonkowstwo | Pickpocket | 픽포켓
(mistrz) | (master) | (대가)
Kupcy | Merchants | 상인
Sklepy z bronią | Weapon Shops | 무기점
Sklepy z magią | Magic Shops | 마법점
Gospody | Inns | 여관
Lecznicze | Healing | 회복 아이템
Do ulepszania ekwipunku | For upgrading equipment | 강화 재료
Różne i zwoje | Other items and scrolls | 기타 아이템과 스크롤
Broń i ekwipunek | Weapons and equipment | 무기와 장비
Towary od kupców | Merchants' goods | 상인의 물건
Klucze i przedmioty z lochów | Keys and dungeon items | 던젼 열쇠와 아이템
Kody | Codes | 치트 코드
Rozwój postaci | Character | 캐릭터
Komendy testowe | Test commands | 테스트 명령어
Lista przedmiotów | List of items | 아이템 목록
Lista zdarzeń | List of events | 이벤트 목록
Wpisy w dzienniku | Journal entries | 일지 항목
Numery wpisów | Entry numbers | 항목 번호
Start gry i przejścia między krainami | Start of the game and travel between kingdoms | 게임 시작과 왕국 간 이동
Zamki i dwór papieski | Castles and the Papal Court | 왕성과 교황청
Lochy w Aesh | Dungeons in Aesh | 에쉬의 던젼
Lochy w Shereg | Dungeons in Shereg | 쉐레그의 던젼
Lochy w Yam | Dungeons in Yam | 얌의 던젼
Duchy żywiołów | Elemental spirits | 정령
Drużyna | Party | 파티
Ogólne | General | 일반
Nauka targowania się | Learning Haggle | 해글 배우기
Nauka percepcji | Learning Perception | 퍼셉션 배우기
Nauka rozbrajania pułapek | Learning Disarm Trap | 디스암 트랩 배우기
Nauka kieszonkowstwa | Learning Pickpocket | 픽포켓 배우기
Nauka włamywania | Learning Lockpick | 락픽 배우기
Mistrzowie umiejętności | Skill masters | 기술의 대가
Handel | Trade | 거래
Wygląd | Picture | 그림
Nazwa | Name | 이름
Gdzie znaleźć | Where to find | 얻는 곳
Do czego służy | Use | 용도
Działanie | Effect | 효과
Trafienie | To hit | 명중
Rodzaj | Kind | 종류
Nagroda | Reward | 보상
Zadanie | Quest | 퀘스트
Zleceniodawca | Given by | 의뢰인
Co zrobić | What to do | 할 일
Pliki | Files | 파일
Umiejętność | Skill | 기술
Nauczyciel | Teacher | 스승
Nauka | Gain | 상승
Cena | Price | 가격
Cena za 1 pkt | Price per point | 1점당 가격
Poziom | Level | 레벨
Zniżka lub dopłata | Discount or surcharge | 할인 또는 추가
Towar | Goods | 물건
Kupno | Buy | 구입
Sprzedaż | Sell | 판매
Największy zysk | Best profit | 최대 이익
Komenda | Command | 명령어
Animacje | Animations | 애니메이션
OBR | DEF | DEF
WYT | DUR | DUR
ATK | OFF | OFF
PZ | HP | HP
PM | MP | MP
PGM | MGP | MGP
MAG | MGP | MGP
TRF | ToH | ToH
UN | ToD | ToD
UNK | ToD | ToD
SIŁ | STR | STR
ZW | AGI | AGI
MĄD | WIS | WIS
TF | CON | CON
PD | EXP | 경험치
morale | morale | MORAL
szt. złota | gold | 골드
Złoto | Gold | 골드
Zwierzę | Animal | 동물
Potwór | Monster | 몬스터
Człowiek | Human | 인간
Nieumarły | Undead | 언데드
boss | boss | 보스
Skrzynia zamknięta (wytrych) | Locked chest (Master Key) | 잠긴 상자 (만능 열쇠)
Skrzynia | Chest | 상자
Dwie skrzynie | Two chests | 상자 2개
Trzy skrzynie | Three chests | 상자 3개
Cztery skrzynie | Four chests | 상자 4개
Niedostępne w grze | Not available in the game | 게임에서 얻을 수 없음
Nie ustalono | Unknown | 미확인
Na początku gry | At the start of the game | 게임 시작 시
Na ziemi | On the ground | 땅 위
zamek w | castle in | 왕성
gospoda w | inn in | 여관
Skrzynia w domu bogacza w | Chest in the rich man's house in | 부자의 집 상자
Dom bogacza w | Rich man's house in | 부자의 집
Wejście do zamku w | Entry to the castle in | 왕성 출입
Wejście do dworu papieskiego | Entry to the Papal Court | 교황청 출입
północny obóz straży | northern guard camp | 북쪽 경비대
Żołnierz z południowej straży | Soldier of the southern guard camp | 남쪽 경비대 병사
Między krainami | Between kingdoms | 왕국 간
Obrażenia | Damage | 피해
obrażenia | damage | 피해
Leczy zatrucie | Cures poison | 중독 치료
Leczy polimorfię | Cures polymorph | 폴리모프 치료
Leczy paraliż | Cures paralysis | 마비 치료
Leczy | Heals | 회복
Pełne | Full | 완전 회복:
Usuwa zatrucie | Removes poison | 중독 해제
Usuwa polimorfię | Removes polymorph | 폴리모프 해제
Zwiększa atak, obronę i moc magiczną | Raises attack, defence and magic power | 공격력, 방어력, 마법력 증가
Osłabia atak, obronę i moc magiczną | Lowers attack, defence and magic power | 공격력, 방어력, 마법력 감소
Zwiększa atak | Raises attack | 공격력 증가
Zwiększa obronę | Raises defence | 방어력 증가
Paraliżuje | Paralyses | 마비
Zatruwa | Poisons | 중독
Odbiera | Takes away | 감소:
do | up to | 최대
Przywołuje potwory | Summons monsters | 몬스터 소환
Przywołuje potwora | Summons a monster | 몬스터 소환
Zamienia w zmutowaną kurę | Turns the target into a Chicken | 대상을 변형닭으로 변신
Zamienia rzucającego w demona | Turns the caster into a Demon | 시전자를 데몬으로 변신
Sama ostrzeliwuje pobliskich wrogów, | Shoots nearby enemies by itself, | 가까운 적을 자동 공격,
Obezwładnia, 8 obrażeń przy każdym obrocie | Disables the target, 8 damage on every turn | 행동 불능, 회전마다 피해 8
Zmniejsza koszt | Lowers the cost | 비용 감소
Koszt WYT | DUR cost | DUR 비용
Tylko w sklepie | Shop only | 상점에서만
Potrzebny do każdego ulepszenia | Needed for every upgrade | 모든 강화에 필요
Broń podpala | Weapon sets on fire | 무기에 화염 효과
Broń odbiera PZ | Weapon drains HP | 무기에 HP 흡수 효과
Nic | Nothing | 없음
, złoto przepada | , the gold is lost | , 골드만 잃음
błąd gry | game bug | 게임 버그
poprawka PRV | fix PRV | 수정 PRV
poprawka | fix | 수정
Z próby przywrócenia | From an attempted restoration | 복원 시도에서 나온 아이템
łatka 2.03 | patch 2.03 | 패치 2.03
za zabicie Draków w kopalni | for killing the Drakes in the mine | 광산의 드레이크 퇴치 보상
za list Orgela z Youli | for Orgel's Letter from Youla | 율라의 오르겔의 편지와 교환
za 5 Klejnotów Światła | for 5 Light Gems | 빛의 보석 5개와 교환
za jego plecak | for his pack | 배낭을 찾아준 보상
za błoto z Tamu | for Mud from Tamu | 타무의 고운 진흙과 교환
po walce z hienami | after the fight with Blink Dogs | 블링크독과 싸운 뒤
za jego kostur (laska 8), Rybę Pirapi i 100 szt. złota | for his staff (Abel Staff), a Pirapi Fish and 100 gold | 아벨스태프, 피로피 물고기, 100골드와 교환
(500 szt. złota u Garona w Youli) | (500 gold from Garon in Youla) | (율라의 가론에게서 500골드)
Ożywiony ogień | Living Fire | 꺼지지 않는 불
Filar Ducha Wiatru | Wind Spirit Pillar | 바람정령의 기둥
za | for | 대가:
od | from | 준 사람:
albo | or | 또는
odsprzedaż | resale | 되팔기
i | and | 및
po rozmowie z | after talking to | 대화 후:
Przejście na wsch. od Ayal | Passage east of Ayal | 아얄 동쪽 통로
Ołtarz Vara | Vara's Altar | 바라의 제단
Ołtarz Numa | Numa's Altar | 누마의 제단
Ołtarz Harassa | Harass's Altar | 하라스의 제단
Ołtarz Nieba | Altar of the Sky | 하늘의 제단
Ołtarz Ziemi | Altar of the Earth | 땅의 제단
czar | spell | 마법
czary | spells | 마법
Drzwi | Door | 문
Dom Starszego | Elder's house | 장로의 집
fałszywa orchidea | Fake Orchid | 가짜 난초
za wszystkie pięć | for all five | 5개 모두와 교환
Jego brat | His brother | 형제:
Drzewo Shatry | Shatra Tree | 샤트라 나무
Grób | Grave | 무덤
Zwłoki Savana | Savan's corpse | 사반의 시체
Zwłoki księcia | Prince's corpse | 왕자의 시체
Zwłoki Księciunia | Prince's corpse | 왕자의 시체
Przejście przez płomienie | Way through the flames | 불길 통과
potem | then | 이후
po oddaniu dziennika | after giving the diary | 일지를 준 뒤
Źródło ducha | Spirit spring | 정령의 샘
list krawca | Tailor's Letter | 재봉장이의 편지
list do Mariosa | letter to Marios | 마리오스에게 보내는 편지
Kojec | Chicken pen | 닭장
Gniazdo | Nest | 둥지
podkowa | horseshoe | 편자
dokument | document | 문서
przejście na Wodną Wyspę | passage to Water Island | 물의 섬으로 이동
Przejście na Wodną Wyspę | Passage to Water Island | 물의 섬으로 이동
Brama Tworzenia | Door of Creation | 창조의 문
Brama Ochotników | Door of Keeping | 유지의 문
Brama Zniszczenia | Door of Destruction | 파괴의 문
Lodowe ściany | Ice walls | 얼음벽
Księżycowe ołtarze | Moonstone altars | 월석 제단
Księżycowy Ołtarz | Moonstone altar | 월석 제단
Ołtarze Cierpienia | Bone altars | 유골 제단
Popioły lochu Kościejów 1-4 | Lich Dungeon Ashes 1-4 | 고대인의 유골 1-4
Popioły lochu Kościejów 1 | Lich Dungeon Ashes 1 | 고대인의 유골 1
Popioły lochu Kościejów 2 | Lich Dungeon Ashes 2 | 고대인의 유골 2
Popioły lochu Kościejów 3 | Lich Dungeon Ashes 3 | 고대인의 유골 3
Popioły lochu Kościejów 4 | Lich Dungeon Ashes 4 | 고대인의 유골 4
Ściany Bestii | Beast walls | 눈알 벽
Ściana Bestii | Beast wall | 눈알 벽
Ołtarz Krwi | Blood altar | 피의 제단
Ołtarz Mięsa | Flesh altar | 살의 제단
Kamienne statuy | Stone statues | 석상
Drugi ołtarz | Second altar | 두 번째 제단
Krąg filarów | Ring of pillars | 기둥의 원
Brama Posłańca | Door of the Dead | 사자의 문
Przejście do sali Harassa | Way to Harass's hall | 하라스의 방으로 가는 길
Oddana za zapłatą | Handed over for payment | 돈을 받고 줌
Oddana Hakamowi | Handed over to Hakam | 하캄에게 줌
Sprzedana Mallattowi | Sold to Mallatt | 말라트에게 팜
Oddany za dopłatą | Handed over for extra payment | 추가 돈을 받고 줌
Oddana | Handed over | 줌
Oddany | Handed over | 줌
Oddane | Handed over | 줌
Sprzedana | Sold | 팜
Sprzedany | Sold | 팜
Sprzedane | Sold | 팜
Zatrzymana | Kept | 가짐
Wypity | Drunk | 마심
Z góry | In advance | 선불
Bez zapłaty | Without payment | 보수 없이
Za zapłatą | For payment | 보수를 받고
Prawdziwa orchidea | Real orchid | 진짜 난초
Zapłata po zadaniu | Paid after the quest | 완료 후 보수
Zapłata z góry | Paid in advance | 선불 보수
Podziękowanie za rady | Thanks for the advice | 조언에 감사
Pochwała egoizmu | Praise of selfishness | 이기심을 칭찬
Potem kłamstwo Hakamowi | Then a lie to Hakam | 그 뒤 하캄에게 거짓말
Po zabiciu herszta | After killing the chief | 산적두목을 죽인 뒤
Kłamstwo, że już po nim | Lie that he is dead | 죽였다고 거짓말
Zniszczone ołtarze | Altars destroyed | 제단 파괴
Dziennik | Diary | 일지
Zniszczona Kula Zła | Evil Orb destroyed | 악의 오브 파괴
Rum dla Balpuna | Rum for Balpun | 발푼에게 럼주
Zezwolenie dla Sgaryi | Permit for Sgarya | 스갸라에게 문서
Jajo | Egg | 알
Król Bercuss | King Bercuss | 베르쿠스 국왕
Łapówka albo oddanie straży | Bribe, or handing over to the guards | 뇌물 또는 경비대에 넘김
Wydanie Sharatta | Giving up Sharatt | 샤라트를 넘김
U Gagaba | At Gagab's | 가가브에게서
U Dupana | At Dupan's | 듀판에게서
dom Yassa Hena | Yass Hen's house | 야스 헨의 집
Duch | Ghost | 유령
Ksiądz z Watykanu | Priest of the Papal Court | 교황청 사제
Minister | Minister | 대신
Przejście | Passage | 이동
Teleport | Teleport | 텔레포트
Daje | Gives | 획득
Zabiera | Takes | 잃음
Uruchamia zdarzenie | Starts event | 이벤트 실행
Kładzie na ziemi | Drops on the ground | 땅에 놓음
Rozmowa | Dialog | 대화
Scenka | Scene | 장면
Zmienia obiekty na mapie | Changes objects on the map | 맵 오브젝트 변경
Zatrzymuje potwory | Stops monsters | 몬스터 정지
Uruchamia potwory | Starts monsters | 몬스터 활성화
Zabija wszystkie potwory | Kills all monsters | 모든 몬스터 제거
Koniec gry | End of the game | 게임 종료
Czyści dziennik | Clears the journal | 일지 삭제
Flaga misji | Quest flag | 퀘스트 플래그
Flaga końca zdarzenia | End of event flag | 이벤트 종료 플래그
Przypadek domyślny | Default case | 기본 경우
Przypadek ogólny | General case | 일반적인 경우
Pałac | Castle: | 왕성:
Dołącza | Joins: | 합류:
Pole teleportu | Teleport tile | 텔레포트 지점
10 000 szt. złota | 10 000 gold | 10 000 골드
Wszystkie czary | All spells | 모든 마법
Wyłącza ciemność w lochach | Turns off the darkness in dungeons | 던젼의 어둠 끄기
Włącza ciemność | Turns the darkness on | 어둠 켜기
Włącza krew | Turns blood on | 피 효과 켜기
Wyłącza krew | Turns blood off | 피 효과 끄기
Legenda | Legend | 범례
Znaki | Symbols | 기호
Przedmioty i miejsca | Items and places | 아이템과 장소
Przejścia | Passages | 이동
Bossowie | Bosses | 보스
Potwory | Monsters | 몬스터
Czarno-biała | Black and white | 흑백
Ciemne tło | Dark background | 어두운 배경
Pokaż mapę źródłową | Show the source map | 원본 지도 보기
Źródło: | Source: | 출처:
pliki gry | game files | 게임 파일
obrazki | pictures | 그림
animacje | animations | 애니메이션
Wejście / wyjście | Entrance / exit | 입구 / 출구
Wyjście | Exit | 출구
Wejście | Entrance | 입구
Zejście niżej | Way down | 내려가는 길
Wejście wyżej | Way up | 올라가는 길
Teleport / portal | Teleport / portal | 텔레포트 / 포탈
Portal - kreski pokazują położenie dźwigni | Portal - the lines show the position of the levers | 포탈 - 선은 레버의 위치를 표시
Ołtarz | Altar | 제단
Filar | Pillar | 기둥
Brama, drzwi lub przeszkoda | Gate, door or obstacle | 문 또는 장애물
Brama | Gate | 문
Koniec korytarza | End of the corridor | 막다른 길
Wejście na 1 poziom | Up to level 1 | 1층으로
Wejście na 2 poziom | Up to level 2 | 2층으로
Zejście na 2 poziom | Down to level 2 | 2층으로
Zejście na 3 poziom | Down to level 3 | 3층으로
Bramy od lewej: Tworzenia, Ochotników, Zniszczenia - każda ma swój klucz | Doors from the left: Creation, Keeping, Destruction - each has its own key | 왼쪽부터 창조의 문, 유지의 문, 파괴의 문 - 문마다 열쇠가 다름
Klucz | Key | 열쇠
Grobowiec | Tomb | 무덤
Przejście oznaczone przez Kuczego cyfrą 1 | Passage marked 1 by Kuczy | Kuczy가 1로 표시한 통로
Kamienna statuetka (zardzewiały sierp) - obie otwierają filary przy zejściu | Stone statue (Rusty Sickle) - both open the pillars at the way down | 석상 (녹슨 낫) - 둘 다 내려가는 길의 기둥을 연다
Dwie dźwignie - otwierają krąg filarów w tej sali | Two levers - they open the ring of pillars in this room | 레버 2개 - 이 방의 기둥을 연다
Teleporty jednokierunkowe | One-way teleports | 일방통행 텔레포트
Teleporty | Teleports | 텔레포트
Ołtarz (tu wbić miecz) | Altar (put the sword here) | 제단 (검을 꽂는 곳)
Teleport 1 działa dopiero po użyciu ołtarza 2 | Teleport 1 works only after altar 2 is used | 텔레포트 1은 제단 2를 사용한 뒤에 작동
Ołtarz Nieba (lewy, Klejnot Nieba) i Ołtarz Ziemi (prawy, Klejnot Ziemi) | Altar of the Sky (left, Sky Gem) and Altar of the Earth (right, Earth Gem) | 하늘의 제단 (왼쪽, 하늘의 보석)과 땅의 제단 (오른쪽, 땅의 보석)
Oczy | Eyes | 눈
Serce Harassa | Harass's Heart | 하라스의 심장
Oba ołtarze | Both altars | 두 제단
Teleport: tu trafia się z | Teleport: arrival from | 텔레포트 도착점:
(potrzebna korona posłańca) | (Dead Man's Crown needed) | (사자의 관 필요)
Portal z dźwigniami: jedna przesunięta → jedna z czterech sal, wszystkie → sala najdalej po prawej | Portal with levers: one moved → one of four rooms, all → the room farthest right | 레버가 있는 포탈: 하나를 당기면 → 네 방 중 하나, 모두 당기면 → 맨 오른쪽 방
Wyjście na powierzchnię | Exit to the surface | 지상으로 나가는 출구
Drzwi (wyżej) i brama (niżej) | Door (above) and gate (below) | 문 (위)과 관문 (아래)
Lodowa ściana | Ice wall | 얼음벽
Diabelski OV | Evil Orb | 악의 오브
Diabelski Ogień | Evil Fire | 악마의 불
Filar z Kości | Bone pillar | 뼈의 기둥
Ołtarz Cierpienia - od lewej na popioły 1, 2, 3, 4 | Bone altars - from the left for ashes 1, 2, 3, 4 | 유골 제단 - 왼쪽부터 유골 1, 2, 3, 4
Brama Tronowa | Throne gate | 왕좌의 문
Cztery dźwignie: dwie skrajne otwierają filary gargulców, dwie środkowe filar w korytarzu | Four levers: the outer two open the gargoyle pillars, the inner two the pillar in the corridor | 레버 4개: 바깥 2개는 가고일 기둥, 안쪽 2개는 통로의 기둥을 연다
Drzwi - otwierają je oba ołtarze | Door - opened by both altars | 문 - 두 제단이 연다
Ściana Bestii i klejnot gałki ocznej | Beast wall and Eye Gem | 눈알 벽과 눈알보석
Portal ↔ 2 poziom Lochu Balroka (po użyciu trzech ścian Bestii) | Portal ↔ Balrog Dungeon, level 2 (after using three Beast walls) | 포탈 ↔ 발록의 던젼 2층 (눈알 벽 3개를 사용한 뒤)
Portal | Portal | 포탈
REQ | REQ | REQ
na początku gry | at the start of the game | 게임 시작 시
Odsprzedaż | Resale | 되팔기
Zamek w | Castle in | 왕성
za Kartę Światła Tarota | for the Light Tarot | 빛의 탈롯카드와 교환
''')

# Journal entries: number | English, translated from the Korean title in Quest.scr (the Polish title is sometimes different).
JOURNAL = {int(n): en for n, en in read('''
1 | Goblin Hunt
2 | Goblin Hunt
3 | Debate with the Sage
4 | Debate with the Sage
5 | The Sage's Lost Book
7 | The Thief's Secret Request
8 | The Merchant's Armlet
11 | Bandit Hunt
13 | The Best Horseshoes
15 | The Elder's Corruption
21 | Chakra's Gauntlet
23 | The Craftsman's Hammer
28 | Ebony Sword
29 | Erets, King of the Earth
30 | Dman Chronicle
32 | Mhudin's Pack
33 | Orchid of the Gods
35 | Fake Orchid
36 | Hero of Light
38 | Light Lantern
40 | Spy in the Castle
42 | The Soldier's Letter
44 | Bone Shield
45 | Water Island
47 | Maim, Queen of the Water
48 | The Minstrel's Lute
49 | Shatra Leaf
50 | Orgel's Wish
52 | Drake Hunt
53 | The Dark Mage's Research
54 | Dragon Scale
55 | Yeti Gone Mad
58 | The Gypsy's Tarot Cards
61 | Web Robe
62 | Dragon Scale Armor
66 | Magic Dyes
70 | Bulova, the Legendary Axe
71 | Leather Mace, Former Captain of the Knights
75 | The Archmage's Relic
76 | Prince Hendon
79 | The Noble's Luxury
81 | Puru, King of the Fire Spirits
82 | Devil's Cube
84 | Magic Badge of Protection
88 | Bird Feather
89 | Minotaur the Monster
93 | Knight's License
94 | Lich, King of the Ancient Kingdom
98 | Basilisk Egg
99 | The Dark Warrior's Scythe
100 | The King's Will
103 | The Eccentric Old Man
109 | Truth Mirror
110 | The Fishery Keeper
112 | The Cursed Adventurer
113 | The Prince's Revolt
114 | White Bear Paw Dish
115 | Spooky Corn's Dungeon
116 | Shem's Request
151 | Uncle Ron's Letter
152 | Castle Pass
153 | Entering the Castle
154 | Audience with King Fredric
155 | Kasan's House
156 | Meeting with Rewa Chkel
157 | Papal Court Pass
158 | Entering the Papal Court
159 | Pure Virtue Meeting
160 | Mark of Shereg
161 | Entering Shereg Castle
162 | Audience with the King of Shereg
163 | The Great Sage of the Continent
164 | The Old Man in the Ruins
165 | Piach, the Unlucky Illegitimate Son
166 | King Fredric's Request
167 | Ronin's Request
168 | Spirit Stones of the Three Great Gods
169 | Ghost of the Ancient Priest
170 | Where the Three Spirit Stones Are
171 | The Sky Gem and the Earth Gem
172 | Garden of Light
173 | Facing the White Dragon
174 | Huntlery the Priest and the Dream Staff
175 | Halom's Trial
176 | The White Dragon's Promise
177 | The Immortal Dragon
178 | Trial of the Dead
179 | Harass Incarnate
264 | Mclibo: Medical Supplies (Komae)
''')}
# Entries about teachers and merchants repeat one pattern, "Jaken, Topica: Pirapi Fish"; the parts, as the Korean titles spell them.
GOODS = {'눈의 수정': 'Snow Crystal', '피로피 물고기': 'Pirapi Fish', '슬라임 럼주': 'Slime Rum', '고운 진흙': 'Mud', '고급 약재': 'Medical Supplies', '만년설': 'Eternal Snow',
         '퍼셉션 기술': 'Perception', '락픽 기술': 'Lockpick', '해글 기술': 'Haggle', '픽포켓 기술': 'Pickpocket', '디스암 트랩 기술': 'Disarm Trap', '디스암 트랩': 'Disarm Trap'}
# Quests in the Blog that have no journal title of their own.
QUESTS = read('''
Spotkanie z Rewą Chkel (Ilem) | Pure Virtue Meeting (Ilem) | 퓨어 버츄 회의
Papież Piach | Pope Piach | 교황 피아치
Król Wiatru Anemos | Anemos, King of the Wind | 바람의 정령왕 아네모스
''')

# Korean for names in BLOG_ALSO that are not item names themselves.
ALSO_KOREAN = {'Bandit': '산적', 'Skeleton': '스켈레톤', 'Eye Gems': '눈알보석', 'Runestone': '룬스톤', 'White Dragon': '화이트 드래곤'}
# Teachers and merchants whose name in a journal title is spelled differently than in the character files.
TITLE_PEOPLE = {'크란츠': 'Kranz', '파키츠': 'Pakizz', '셀런': 'Sallun'}
MAP_LABELS = read('''
barajel | varagel | Varagel
fetae | fetae | Fetae
jeya | jeya | Jeya
jaken | jaken | Jaken
komae | komae | Komae
rehem | lehem | Lehem
guard camp | obóz straży | -
mountain kardia | góra kardia | Mount Kardia
remains of gods | szczątki bogów | -
gnome's cave | jaskinia goblinów | Gnomes' Cave
goblins' cave | jaskinia Nhom | Goblins' Cave
garden of light | ogród światła | Garden of Light
vara's altar | ołtarz Vary | Vara's Altar
dungeon of seals | loch pieczęci | Dungeon of Seals
bandits' cave | jaskinia bandytów | Bandits' Cave
lawa | lawa | Lawa
kokaf | kokav | Kokav
ayal | ayal | Ayal
youla | youla | Youla
fnewma | fnewma | Pnewma
illem | ilem | Ilem
halom's sactuary | sanktuarium Halroma | -
white dragon's lair | legowisko Białego Smoka | White Dragon's Lair
mystic statues | mistyczna statua | -
numa's altar | ołtarz Numy | Numa's Altar
abandoned mine | opuszczona kopalnia | Abandoned Mine
halom's cave | jaskinia Haloma | Halom's Cave
wolve's cave | jaskinia wilków | Wolves' Cave
yeti's cave | jama Yeti | Yeti's Cave
yas's house | dom Yassa | Yass Hen's house
abandoned town | opuszczone miasto | -
mainomai's cave | jaskinia Mainomaia | Mainomai's Cave
yale | yale | Yale
simha | simha | Sima
hala | hala | Hala
nahashi | nahashi | Nahashi
kohale | kohale | Kohale
tamu | tamu | Tamu
harl | harl | Harl
reddragon's lair | Czerwony Smok | Red Dragon's Lair
cones' sanctuary | sanktuarium Conrnów | Corns' Sanctuary
biteworm's cave | jama Kąsających Robaków | Biteworm's Cave
haras's altar | ołtarz Harassa | Harass's Altar
minotaur's cave | jama Minotaura | Minotaur's Cave
maze of darkness | labirynt Ciemności | Maze of Darkness
hill of earth | wzgórze ziemi | Hill of Earth
''')

# Whole sentences of the Blog, as they stand between two links; a change in the Polish text needs a change here too.
SENTENCES = read('''
Współczynniki broni, zbroi i pozostałego ekwipunku odnoszą się tylko do poziomu podstawowego. | The stats of weapons, armour and other equipment are for the basic level only. | 무기, 방어구, 장비의 능력치는 기본 레벨 기준입니다.
Współczynniki czarów odnoszą się tylko do poziomu podstawowego. Każdy poziom umiejętności magicznej obniża koszt o 2 PM (najmniej do 5), dodaje 3 do obrażeń lub leczenia i 5% do trafienia. Do obrażeń i leczenia dochodzi też 40% mocy magicznej (MAG). Cel traci od 70% do 100% podanych obrażeń. „MAG do 300” oznacza, że czar nie działa na cele z większą mocą magiczną. | The stats of spells are for the basic level only. Every level of the magic skill lowers the cost by 2 MP (to no less than 5) and adds 3 to damage or healing and 5% to hit. 40% of magic power (MGP) is also added to damage and healing. The target loses 70% to 100% of the damage given here. "MGP up to 300" means that the spell does not work on targets with higher magic power. | 마법의 능력치는 기본 레벨 기준입니다. 마법 레벨이 1 오를 때마다 소모 MP가 2 줄고(최소 5), 피해나 회복량이 3, 명중이 5% 늘어납니다. 피해와 회복량에는 MGP의 40%도 더해집니다. 대상은 표시된 피해의 70~100%를 입습니다. "MGP 최대 300"은 MGP가 그보다 높은 대상에게는 효과가 없다는 뜻입니다.
Gra losuje współczynniki każdego potwora z podanego zakresu. Złoto wypada średnio z co drugiego potwora. Wskaż wiersz, aby zobaczyć potwora w ruchu. Przeciągnij potwora w bok, aby go obrócić, albo kliknij, aby zobaczyć, jak ginie. Kolejne kliknięcie go ożywia. | The game picks the stats of every monster at random from the given range. On average every second monster drops gold. Point at a row to see the monster move. Drag the monster sideways to turn it, or click to see it die. Another click brings it back to life. | 몬스터의 능력치는 표시된 범위에서 무작위로 정해집니다. 골드는 평균 두 마리 중 한 마리가 떨어뜨립니다. 행을 가리키면 몬스터가 움직입니다. 옆으로 끌면 돌고, 누르면 죽는 모습이 나옵니다. 다시 누르면 살아납니다.
Wszystkie ceny są w sztukach złota, bez targowania się. Najkorzystniejsza cena jest pogrubiona. | All prices are in gold, without haggling. The best price is in bold. | 모든 가격은 골드이며 흥정하지 않은 값입니다. 가장 좋은 가격은 굵게 표시했습니다.
Poziom umiejętności wynosi od 0 do 100. Poza kieszonkowstwem jest to po prostu szansa powodzenia w procentach. | A skill level is between 0 and 100. Except for Pickpocket, it is simply the chance of success in percent. | 기술 레벨은 0부터 100까지입니다. 픽포켓을 제외하면 그대로 성공 확률(%)입니다.
Szansa na utargowanie ceny w sklepie. Im wyższy poziom, tym większa zniżka | Chance to haggle over a price in a shop. The higher the level, the bigger the discount | 상점에서 흥정에 성공할 확률. 레벨이 높을수록 할인이 크다
Szansa na zauważenie pułapki, zanim zadziała | Chance to notice a trap before it goes off | 함정이 작동하기 전에 발견할 확률
Szansa na rozbrojenie zauważonej pułapki. Po nieudanej próbie pułapka działa | Chance to disarm a trap you noticed. After a failed attempt the trap goes off | 발견한 함정을 해제할 확률. 실패하면 함정이 작동한다
Szansa na otwarcie zamka wytrychem. Po nieudanej próbie wytrych się łamie | Chance to open a lock with a Master Key. After a failed attempt the key breaks | 만능 열쇠로 자물쇠를 열 확률. 실패하면 열쇠가 부러진다
Szansa na kradzież wynosi od 11% na poziomie 0 do 86% na poziomie 100. Każda próba kosztuje 1 morale | The chance to steal is from 11% at level 0 to 86% at level 100. Every attempt costs 1 morale | 훔칠 확률은 레벨 0에서 11%, 레벨 100에서 86%. 시도할 때마다 MORAL이 1 줄어든다
Zwykły nauczyciel uczy do poziomu 80, a mistrz dopiero od poziomu 81. Lekcje można powtarzać. | An ordinary teacher teaches up to level 80, a master only from level 81. Lessons can be repeated. | 일반 스승은 레벨 80까지, 대가는 레벨 81부터 가르칩니다. 수업은 반복할 수 있습니다.
Udane targowanie obniża cenę kupna i tak samo podnosi cenę sprzedaży. Nieudane nic nie kosztuje, a po ponownym wybraniu towaru można spróbować jeszcze raz. | Successful haggling lowers the buying price and raises the selling price by the same amount. A failed attempt costs nothing, and you can try again after choosing the goods again. | 흥정에 성공하면 구입 가격이 내려가고 판매 가격은 그만큼 올라갑니다. 실패해도 손해는 없으며, 물건을 다시 고르면 또 시도할 수 있습니다.
Ci kupcy stoją poza sklepami i handlują jednym towarem, po jednej sztuce. Z nimi nie można się targować. | These merchants stand outside the shops and trade in one kind of goods, one piece at a time. You cannot haggle with them. | 이 상인들은 상점 밖에 있으며 한 가지 물건만 한 개씩 거래합니다. 흥정은 할 수 없습니다.
Każdy sklep odkupuje przedmioty za połowę swojej ceny. | Every shop buys items back for half of its price. | 모든 상점은 자기 가격의 절반에 물건을 사들입니다.
Ulepszenie udaje się zawsze, gdy przedmiot ma dość wytrzymałości (WYT w | An upgrade always succeeds when the item has enough durability (DUR in the | 장비의 내구력이 충분하면 강화는 항상 성공합니다 (DUR:
Zbrojowni | Armoury | 무기와 방어구
). Gdy jej zabraknie, przepadają i przedmiot, i składniki. | ). When it runs out, both the item and the ingredients are lost. | ). 부족하면 장비와 재료가 모두 사라집니다.
Każdy składnik zmniejsza WYT ulepszanego przedmiotu, a koszty się sumują. | Every ingredient lowers the DUR of the upgraded item, and the costs add up. | 재료마다 강화할 장비의 DUR이 줄어들며, 비용은 합산됩니다.
TRF i UNK nie mogą przekroczyć 100. | ToH and ToD cannot go above 100. | ToH와 ToD는 100을 넘을 수 없습니다.
Nocleg przywraca pełne PZ i PM całej drużynie. | A night's stay restores full HP and MP to the whole party. | 숙박하면 파티 전원의 HP와 MP가 완전히 회복됩니다.
PD to punkty doświadczenia. Gdy zadanie można zakończyć na kilka sposobów, każda nagroda jest podana osobno. Pliki to skrypty zdarzeń z folderu | EXP means experience points. When a quest can end in several ways, every reward is listed separately. The files are event scripts from the folder | 결말이 여러 가지인 퀘스트는 보상을 따로 적었습니다. 파일은 게임의 이벤트 스크립트입니다. 폴더:
gry. | of the game. | .
Zanieś list królowi Fredricowi do zamku w Jaken. Bez listu straż nie wpuści. | Take the letter to King Fredric in the castle in Jaken. Without it the guards will not let you in. | 쟈켄 왕성의 프레드릭 국왕에게 편지를 전한다. 편지가 없으면 병사가 들여보내지 않는다.
Odszukaj Rewę Chkel: najpierw dom Kasana, na płn.-zach. od Fetae, potem spotkanie na płd. od Jeya. | Find Rewa Chkel: first Kasan's house, northwest of Fetae, then the meeting south of Jeya. | 르와 츠켈을 찾는다. 먼저 페테 북서쪽 카산의 집, 그다음 제야 남쪽에서 만난다.
Z kartą dworu wejdź do Watykanu. Uwolnij dusze we wszystkich grobach papieży | Enter the Papal Court with the court card. Free the souls in all the popes' tombs | 교황청 신표로 교황청에 들어간다. 모든 교황의 묘에서 영혼을 해방한다
Potem spotkaj się z Rewą w Ilem (Shereg). | Then meet Rewa in Ilem (Shereg). | 그 뒤 일렘(쉐레그)에서 르와를 만난다.
Ze znakiem pałacu idź do zamku w Youli i porozmawiaj z Jusenem Henem, bratem Yassa. | Go to the castle in Youla with the palace mark and talk to Jusen Hen, Yass's brother. | 왕성 마크를 가지고 율라 왕성에 가서 야스의 형제 주센 헨과 대화한다.
Zanieś wisiorek do Yassa Hena, na płd. od Kokav. | Take the pendant to Yass Hen, south of Kokav. | 코카프 남쪽의 야스 헨에게 팬던트를 가져간다.
Porozmawiaj ze starcem Tatto Senem w ruinach Miasta Świętych, na wsch. od Youli, i wróć do Yassa. | Talk to the old man Tatto Sen in the ruins of the priests' town, east of Youla, and go back to Yass. | 율라 동쪽 폐허가 된 제사장의 마을에서 노인 타토 센과 대화하고 야스에게 돌아간다.
Opowiedz wszystko królowi Fredricowi w Jaken. | Tell King Fredric in Jaken everything. | 쟈켄의 프레드릭 국왕에게 모든 것을 알린다.
Szukaj księcia Casry w Watykanie, a potem idź na Górę Kardia, na zach. od Jeya. | Look for Prince Casra in the Papal Court, then go to Mount Kardia, west of Jeya. | 교황청에서 캬스라 왕자를 찾은 뒤 제야 서쪽 카르디라 산으로 간다.
Wróć do Yassa Hena. Od morale zależy, którą stroną potoczy się dalej gra. | Go back to Yass Hen. Your morale decides which side the game takes from here. | 야스 헨에게 돌아간다. MORAL에 따라 이후의 길이 정해진다.
Zapytaj Parte Allenso w Tamu (Yam), gdzie są kamienie. | Ask Parte Allenso in Tamu (Yam) where the stones are. | 타무(얌)의 파르테 엘렌소에게 신석의 위치를 묻는다.
Zdobądź trzy kamienie i połóż je na ołtarzach. | Get the three stones and put them on the altars. | 신석 세 개를 얻어 제단에 놓는다.
Vary: Barlog | Vara's: Balrog | 바라의 신석: 발록
Numy: Ogród Światła. Ołtarz: | Numa's: Garden of Light. Altar: | 누마의 신석: 빛의 정원. 제단:
Harassa: Biały smok. Ołtarz: | Harass's: White Dragon. Altar: | 하라스의 신석: 화이트 드래곤. 제단:
Poznaj zaklęcie i wejdź do ogrodu na Farmie Bogów. | Learn the magic word and enter the garden in the Farm of the Gods. | 주문을 배우고 신들의 농원에 있는 정원에 들어간다.
Smok chce zgody Halroma. Idź do Huntlery'ego w Ayal. | The dragon wants Halom's consent. Go to Huntlery in Ayal. | 드래곤은 할롬의 인정을 원한다. 아얄의 헌틀리에게 간다.
Z laską przejdź przez tajemny znak, na wsch. od Ayal. | With the staff, walk through the secret sign east of Ayal. | 지팡이를 가지고 아얄 동쪽의 비밀 표식을 통과한다.
Przejdź | Go through | 통과:
, porozmawiaj z Halromem i wróć do Białego smoka. | , talk to Halom and go back to the White Dragon. | , 할롬과 대화하고 화이트 드래곤에게 돌아간다.
Spotkaj smoka w Aesh, na płn.-zach. od Varagel. | Meet the dragon in Aesh, northwest of Varagel. | 에쉬 바라젤 북서쪽에서 드래곤을 만난다.
Zapytaj Parte Allenso w Tamu (Yam), gdzie są klejnoty. | Ask Parte Allenso in Tamu (Yam) where the gems are. | 타무(얌)의 파르테 엘렌소에게 보석의 위치를 묻는다.
Zdobądź dwa klejnoty i połóż je na ołtarzach | Get the two gems and put them on the altars | 보석 두 개를 얻어 제단에 놓는다
Nieba: Czerwony smok | Sky Gem: Red Dragon | 하늘의 보석: 레드 드래곤
Ziemi: skrzynia | Earth Gem: chest | 땅의 보석: 상자
Zdobądź Koronę posłańca | Get the Dead Man's Crown | 사자의 관을 얻는다
, i wróć do sali Harassa. | , and go back to Harass's hall. | , 하라스의 방으로 돌아간다.
Pokonaj Papieża Piacha w dworze papieskim. Zakończenie zależy od wybranej strony. | Defeat Pope Piach in the Papal Court. The ending depends on the side you chose. | 교황청에서 교황 피아치를 쓰러뜨린다. 결말은 선택한 길에 따라 다르다.
Zabij Króla Goblinów | Kill the Goblin King | 고블린킹을 처치한다
Porozmawiaj z nim o przygodach. | Talk to him about adventures. | 모험에 대해 대화한다.
Znajdź Księgę Mędrców - leży na ziemi, na płn.-zach. od Jaken. | Find the Master's Book - it lies on the ground northwest of Jaken. | 현자의 책을 찾는다 - 쟈켄 북서쪽 땅 위에 있다.
Zabierz klucz pijanemu Garry'emu w gospodzie w Jaken i weź naszyjnik ze skrzyni w jego domu. | Take the key from the drunk Garry in the inn in Jaken and get the necklace from the chest in his house. | 쟈켄 주점의 취한 개리에게서 열쇠를 빼내 그의 집 상자에서 목걸이를 가져온다.
Odbierz bransoletę bandytom, na zach. od Lehem. Mallatt, na płd. od Jaken, chce ją odkupić. | Take the armlet back from the bandits west of Lehem. Mallatt, south of Jaken, wants to buy it. | 레헴 서쪽의 산적에게서 팔찌를 되찾는다. 쟈켄 남쪽의 말라트가 사고 싶어 한다.
Zabij Herszta bandy | Kill the Bandit King | 산적두목을 처치한다
Yachz daje klucz do drzwi. | Yachz gives you the key to the door. | 야츠가 문 열쇠를 준다.
Weź podkowę od Skima, na płn.-zach. od Varagel, za rybę Pirapi. | Get the horseshoes from Skim, northwest of Varagel, for a Pirapi Fish. | 바라젤 북서쪽의 스킴에게 피로피 물고기를 주고 편자를 받는다.
Znajdź rękawicę w obozowisku Orków, na płd. od Fetae. | Find the gauntlet in the Orc camp south of Fetae. | 페테 남쪽 오크 야영지에서 건틀릿을 찾는다.
Znajdź Ziemski medal | Find the Earth Medal | 대지의 메달을 찾는다
, i połóż go na ołtarzu na Schodach Ziemi, Yam, na płd.-zach. od Tamu. | , and put it on the altar on the Hill of Earth, Yam, southwest of Tamu. | , 얌 타무 남서쪽 대지의 언덕 제단에 놓는다.
Odzyskaj plecak ze skrzyni | Get the pack back from the chest | 상자에서 배낭을 되찾는다
Przynieś Orchideę Bogów z Farmy Bogów, na płn. od Jeya. | Bring the Orchid of the Gods from the Farm of the Gods, north of Jeya. | 제야 북쪽 신들의 농원에서 신의 난초를 가져온다.
Sprzedaj mu Orchideę Bogów. Fałszywą możesz oddać Shuwelowi. | Sell him the Orchid of the Gods. You can give the fake one to Shuwel. | 신의 난초를 판다. 가짜 난초는 슈웰에게 줄 수 있다.
Zbierz pięć Klejnotów Światła: | Collect five Light Gems: | 빛의 보석 5개를 모은다:
Przynieś Wilczy Kieł | Bring the Wolf's Tooth | 늑대의 송곳니를 가져온다
Zapytaj o Królową Wody mędrca Simanę w Jeya, a potem przynieś Koditto Wieczny Śnieg od kupców. | Ask the sage Simana in Jeya about the Queen of the Water, then bring Koditto Eternal Snow from the merchants. | 제야의 현자 시마나에게 물의 여왕에 대해 묻고, 상인에게서 만년설을 사서 코디토에게 가져간다.
Przynieś Maskę Maim | Bring the Mask of Maim | 마임의 가면을 가져온다
Znajdź Lethera Maisa w Simie (Yam) i wróć. | Find Leather Mace in Sima (Yam) and come back. | 심하(얌)에서 레더 메이스를 찾고 돌아온다.
Odbierz buławę Esrze, na płn.-wsch. od Ilem. Najpierw trzeba pokonać jego hieny. | Take the Bulova from Esra, northeast of Ilem. First you have to defeat his Blink Dogs. | 일렘 북동쪽의 에스라에게서 블로바를 빼앗는다. 먼저 블링크독을 쓰러뜨려야 한다.
Znajdź Lek Mądrości | Find the Wisdom Potion | 지혜의 물약을 찾는다
Znajdź Rhoot (przedmiot: Wędrowny minstrel Ryutt) w skrzyni, na płn. od Ayal. | Find the Minstrel's Lute in a chest north of Ayal. | 아얄 북쪽 상자에서 음유시인의 류트를 찾는다.
Weź liść z drzewa Shatry, na płn.-zach. od Pnewmy. | Take a leaf from the Shatra Tree, northwest of Pnewma. | 프뉴마 북서쪽 샤트라 나무에서 나뭇잎을 얻는다.
Przynieś prochy jego ojca z grobu, na płn. od Pnewmy. | Bring his father's ashes from the grave north of Pnewma. | 프뉴마 북쪽 무덤에서 아버지의 유골을 가져온다.
Zanieś mu list Orgela. | Take Orgel's Letter to him. | 오르겔의 편지를 전한다.
Znajdź zwłoki księcia i zniszcz cztery księżycowe ołtarze Szklanym Młotem | Find the prince's corpse and destroy the four moonstone altars with the Crystal Hammer | 왕자의 시체를 찾고 유리 망치로 월석 제단 4개를 파괴한다
Przynieś lecznicze błoto od kupców, np. z Tamu (Yam). | Bring Mud from the merchants, e.g. from Tamu (Yam). | 상인에게서 고운 진흙을 가져온다 (예: 얌 타무).
Kup jedną z dwóch kart od Garona, na płn. od Youli: Kartę Światła (500 szt. złota) albo Kartę Śmierci (100). Tylko Karta Światła przywraca wzrok. | Buy one of two cards from Garon, north of Youla: Light Tarot (500 gold) or Death Tarot (100). Only the Light Tarot restores sight. | 율라 북쪽의 가론에게서 카드 한 장을 산다: 빛의 탈롯카드(500골드) 또는 죽음의 탈롯카드(100골드). 빛의 카드만 시력을 되찾아 준다.
Zabij wszystkie Draki | Kill all the Drakes | 모든 드레이크를 처치한다
Przynieś Rękę Ożywieńca. Ma ją jeden Zombie na cmentarzu, na płn. od Pnewmy. | Bring the Undead Arm. One Zombie in the graveyard north of Pnewma has it. | 언데드의 팔을 가져온다. 프뉴마 북쪽 묘지의 좀비 하나가 가지고 있다.
Przynieś Łuskę Smoka | Bring the White Dragon Scale | 드래곤 스케일을 가져온다
, a potem Łuskę Czerwonego Smoka | , then the Red Dragon Scale | , 그다음 레드 드래곤 스케일
. Ta sama łuska jest potrzebna w zadaniu Smocza zbroja łuskowa. | . The same scale is needed in the quest Dragon Scale Armor. | . 같은 스케일이 드래곤 스케일 아머 퀘스트에도 필요하다.
Znajdź dziennik przy zwłokach Savana | Find the diary by Savan's corpse | 사반의 시체에서 일지를 찾는다
Potem weź od Garii Zaginione serce, przejdź przez płomienie i zniszcz Kulę Zła. | Then take the Frozen Heart from Garia, go through the flames and destroy the Evil Orb. | 그 뒤 가리어에게서 얼어버린 심장을 받고 불길을 지나 악의 오브를 파괴한다.
Znajdź Lodowy Wisiorek | Find the Ice Pendant | 얼음의 팬던트를 찾는다
Użyj go przy źródle ducha, przy wejściu do Lochu Wilka, a zdobytym ogniem rozpal wieczny ogień, na wsch. od Lawy. | Use it at the spirit spring, at the entrance to Wolves' Cave, and light the Living Fire east of Lawa with the fire you get. | 늑대 던젼 입구의 정령의 샘에서 사용하고, 얻은 불씨로 라와 동쪽의 꺼지지 않는 불을 밝힌다.
Znajdź kostkę w skrzyni, na płn. od Kohale. | Find the cube in a chest north of Kohale. | 코하일 북쪽 상자에서 큐브를 찾는다.
Weź kurze pióro z kojca, na płn.-zach. od Yale. | Take a Chicken Feather from the pen northwest of Yale. | 얄 북서쪽 닭장에서 닭의 깃털을 얻는다.
Znajdź herb w skrzyni, na zach. od Harl. | Find the license in a chest west of Harl. | 할 서쪽 상자에서 증명패를 찾는다.
Zdobądź zezwolenie od Balpuna w Harl za Szlamowy Rum. | Get the permit from Balpun in Harl for Slime Rum. | 할의 발푼에게 슬라임 럼주를 주고 문서를 얻는다.
Weź jajo z gniazda, na płd.-zach. od Hali. | Take the egg from the nest southwest of Hala. | 하라 남서쪽 둥지에서 알을 가져온다.
Znajdź kosę w skrzyni w Labiryncie Ciemności. | Find the scythe in a chest in the Maze of Darkness. | 어둠의 미로 상자에서 낫을 찾는다.
Przyjdź do niego po rozmowie z Bercussem w Ilem. Testament jest w zamkniętej skrzyni w zamku w Yale. Potem odwiedź nowego króla Bercusse w Yale. | Come to him after talking to Bercuss in Ilem. The will is in a locked chest in the castle in Yale. Then visit the new king Bercuss in Yale. | 일렘의 베르쿠스와 대화한 뒤 찾아간다. 유언장은 얄 왕성의 잠긴 상자에 있다. 그 뒤 얄의 새 국왕 베르쿠스를 찾아간다.
Znajdź jego kostur (Laska 8) w skrzyni, na płn.-wsch. od Simy, a potem daj mu rybę Pirapi i 100 szt. złota. | Find his staff (Abel Staff) in a chest northeast of Sima, then give him a Pirapi Fish and 100 gold. | 심하 북동쪽 상자에서 그의 지팡이(아벨스태프)를 찾고, 피로피 물고기와 100골드를 준다.
Kup zwierciadło w sklepie z akcesoriami. | Buy the mirror in an item shop. | 아이템점에서 거울을 산다.
Znajdź pierścień rodziny królewskiej w skrzyni, na płd.-zach. od Hali. | Find the Royal Family Ring in a chest southwest of Hala. | 하라 남서쪽 상자에서 왕족의 반지를 찾는다.
Przynieś podeszwę stopy białego niedźwiedzia. Ma ją jeden z nich, Shereg, na wsch. od Ayal. | Bring the White Bear Paws. One of the bears has them, Shereg, east of Ayal. | 백곰의 발바닥을 가져온다. 쉐레그 아얄 동쪽의 백곰 하나가 가지고 있다.
Znajdź Wskaźnik Duchów Wiatru | Find the Wind Spirit Vane | 바람정령 바람개비를 찾는다
, i umieść go na Filarze Ducha Wiatru, na płn. od Nahashi. | , and put it on the Wind Spirit Pillar, north of Nahashi. | , 나하시 북쪽 바람정령의 기둥에 놓는다.
Daj mu Szlamowy Rum i porozmawiaj z Elbą, na płn. od Komae. Możesz wziąć łapówkę albo odmówić, dostać od Sharatta klucz do domu Elby i oddać Starszego straży. | Give him Slime Rum and talk to Elba, north of Komae. You can take the bribe, or refuse, get the key to Elba's house from Sharatt and hand the Elder over to the guards. | 슬라임 럼주를 주고 코마에 북쪽의 엘바와 대화한다. 뇌물을 받거나, 거절하고 샤라트에게서 엘바의 집 열쇠를 받아 장로를 경비대에 넘길 수 있다.
Zanieś list jego bratu w Simie (Yam) i wróć. | Take the letter to his brother in Sima (Yam) and come back. | 심하(얌)의 형제에게 편지를 전하고 돌아온다.
Zanieś barwiące pigułki i list Gagabowi, Shereg, na płd.-zach. od Kokav, i wróć z magicznymi barwionymi pigułkami. | Take the Dyes and the letter to Gagab, Shereg, southwest of Kokav, and come back with the Magic Dyes. | 염색약과 편지를 쉐레그 코카프 남서쪽의 가가브에게 전하고 마법의 염색약을 받아 돌아온다.
Dotrzyj do kryształu z duszą jej córki | Reach the crystal with her daughter's soul | 딸의 영혼이 갇힌 수정을 찾는다
, i wróć. | , and come back. | , 돌아온다.
Uwolnij małego Czterorożca | Free the little Quadcorn | 어린 쿼드콘을 풀어 준다
Odzyskanie skradzionego młota rzemieślnika. | Getting back the stolen Craftsman's Hammer. | 도난당한 장인의 망치를 되찾는다.
Miecz z Hebanowego Kamienia. | A sword made of the Ebony Stone. | 에보니 스톤으로 만드는 검.
Wypożyczenie księgi historycznej z Watykanu. | Borrowing the chronicle from the Papal Court. | 교황청에서 역사서를 빌린다.
Odebranie lampy Kościejowi z Farmy Bogów. | Taking the lantern from the Lich of the Farm of the Gods. | 신들의 농원 리치에게서 랜턴을 되찾는다.
Znalezienie żołnierza, który zdradza tajemnice Watykanowi. | Finding the soldier who gives secrets away to the Papal Court. | 교황청에 비밀을 넘기는 병사를 찾는다.
Przepędzenie Kościejów. | Driving the Liches away. | 리치를 몰아낸다.
Odszukanie przyjaciela porwanego przez Kościeja. | Finding a friend kidnapped by a Lich. | 리치에게 납치된 친구를 찾는다.
Dostarczenie listu do Atol w Varagel. | Delivering a letter to Atol in Varagel. | 바라젤의 아톨에게 편지를 전한다.
Shem | Shem | 쉠
W grze naciśnij Enter, wpisz komendę i zatwierdź ją klawiszem Enter. Wielkość liter i odstępy muszą się zgadzać. W komendach z nawiasem podaj wszystkie liczby, bo bez nich gra może się zawiesić. Najpierw zapisz grę. | In the game press Enter, type the command and confirm it with Enter. Capital letters and spaces must match. In commands with brackets give all the numbers, because without them the game may crash. Save the game first. | 게임에서 Enter를 누르고 명령어를 입력한 뒤 다시 Enter를 누릅니다. 대소문자와 띄어쓰기가 정확해야 합니다. 괄호가 있는 명령어는 숫자를 모두 넣어야 하며, 빠뜨리면 게임이 멈출 수 있습니다. 먼저 저장하세요.
Kondycja i mądrość 999, a z nimi więcej PZ i PM | Constitution and wisdom 999, and with them more HP and MP | CON과 WIS 999, 그에 따라 HP와 MP도 증가
W miejsce n wpisz liczbę, najlepiej do 100 naraz. Większe są bezpieczne przy złocie, doświadczeniu i czterech cechach. | Put a number in place of n, best up to 100 at a time. Bigger ones are safe for gold, experience and the four attributes. | n 자리에 숫자를 넣습니다. 한 번에 100 이하가 좋습니다. 골드, 경험치, 네 가지 능력치는 더 큰 수도 안전합니다.
Dodaje n szt. złota | Adds n gold | n 골드 추가
Dodaje n punktów doświadczenia | Adds n experience points | 경험치 n 추가
Dodaje n do morale (od -100 do 100) | Adds n to morale (from -100 to 100) | MORAL에 n 추가 (-100~100)
Dodaje n do siły (do 999) | Adds n to strength (up to 999) | STR에 n 추가 (최대 999)
Dodaje n do zwinności (do 999) | Adds n to agility (up to 999) | AGI에 n 추가 (최대 999)
Dodaje n do kondycji (do 999) | Adds n to constitution (up to 999) | CON에 n 추가 (최대 999)
Dodaje n do mądrości (do 999) | Adds n to wisdom (up to 999) | WIS에 n 추가 (최대 999)
Doświadczenie w broni krawędziowej; każde 100 to jeden poziom | Experience with edged weapons; every 100 is one level | 검류 경험치; 100마다 1레벨
To samo dla broni obuchowej | The same for blunt weapons | 도끼류도 같음
To samo dla broni drzewcowej | The same for polearms | 창도 같음
To samo dla łuków | The same for bows | 활도 같음
To samo dla magii prostej | The same for normal magic | 일반마법도 같음
To samo dla magii świętej | The same for holy magic | 선한마법도 같음
To samo dla czarnej magii | The same for dark magic | 악한마법도 같음
Dodaje n do targowania się (do 100) | Adds n to Haggle (up to 100) | 해글에 n 추가 (최대 100)
Dodaje n do percepcji (do 100) | Adds n to Perception (up to 100) | 퍼셉션에 n 추가 (최대 100)
Dodaje n do rozbrajania pułapek (do 100) | Adds n to Disarm Trap (up to 100) | 디스암 트랩에 n 추가 (최대 100)
Dodaje n do kieszonkowstwa (do 100) | Adds n to Pickpocket (up to 100) | 픽포켓에 n 추가 (최대 100)
Dodaje n do włamywania (do 100) | Adds n to Lockpick (up to 100) | 락픽에 n 추가 (최대 100)
Daje przedmiot: k - rodzaj, p - numer, o - obrazek. Gotowe komendy są na | Gives an item: k - kind, p - number, o - picture. Ready commands are in the | 아이템 획득: k - 종류, p - 번호, o - 그림. 완성된 명령어:
liście przedmiotów | list of items | 아이템 목록
Uruchamia zdarzenie n, nawet jeśli już było. Numery są na | Starts event n, even if it already happened. The numbers are in the | 이미 일어났더라도 이벤트 n을 실행. 번호:
liście zdarzeń | list of events | 이벤트 목록
Przenosi na pole x,y tej samej mapy; obie liczby większe od 0 | Moves you to tile x,y of the same map; both numbers above 0 | 같은 맵의 x,y 위치로 이동; 두 수 모두 0보다 커야 함
Stawia obok towarzysza n: | Puts companion n next to you: | 동료 n을 옆에 놓음:
Przywołuje drużynę do bohatera | Calls the party to the hero | 파티를 주인공 곁으로 부름
Oznacza wpis n w dzienniku jako zakończony, jeśli już w nim jest. Numery są na | Marks journal entry n as finished, if it is already there. The numbers are in the | 일지에 이미 있는 항목 n을 완료로 표시. 번호:
liście wpisów | list of entries | 항목 목록
Wczytuje od nowa Event.ini - gra zapomina, które zdarzenia już były | Reloads Event.ini - the game forgets which events already happened | Event.ini를 다시 읽음 - 이미 일어난 이벤트를 잊음
Wczytuje od nowa obiekty na mapie, np. skrzynie i drzwi | Reloads the objects on the map, e.g. chests and doors | 상자, 문 등 맵 오브젝트를 다시 읽음
Wczytuje od nowa postacie na mapie | Reloads the characters on the map | 맵의 인물을 다시 읽음
Pokazuje na polach numery zdarzeń | Shows event numbers on the tiles | 타일에 이벤트 번호 표시
Ukrywa numery zdarzeń | Hides event numbers | 이벤트 번호 숨김
Pokazuje na polach, co je zajmuje | Shows on the tiles what occupies them | 타일을 차지한 것을 표시
Ukrywa zajęte pola | Hides occupied tiles | 점유 타일 숨김
Pokazuje na polach numery budynków | Shows building numbers on the tiles | 타일에 건물 번호 표시
Ukrywa numery budynków | Hides building numbers | 건물 번호 숨김
Włącza lub wyłącza licznik klatek na sekundę | Turns the frames per second counter on or off | 초당 프레임 표시 켜기/끄기
Ustawia limit klatek na sekundę | Sets the limit of frames per second | 초당 프레임 제한 설정
Podnosi limit o 1 | Raises the limit by 1 | 제한을 1 올림
Obniża limit o 1 (najmniej do 1) | Lowers the limit by 1 (to no less than 1) | 제한을 1 내림 (최소 1)
Każda komenda daje jedną sztukę. | Every command gives one piece. | 명령어마다 한 개를 줍니다.
Komenda pomija warunki, od których gra zwykle uzależnia zdarzenie. Część zdarzeń ma sens tylko na swojej mapie i może popsuć przebieg zadań. Gdy zdarzenie ma kilka wariantów, podane są skutki wszystkich. Zdarzeń, które same nic nie robią, nie ma na liście. | The command skips the conditions the game normally checks. Some events make sense only on their own map and can break quests. When an event has several variants, the effects of all are listed. Events that do nothing by themselves are left out. | 이 명령어는 게임이 보통 확인하는 조건을 건너뜁니다. 일부 이벤트는 해당 맵에서만 의미가 있고 퀘스트 진행을 망칠 수 있습니다. 이벤트에 여러 경우가 있으면 모든 효과를 적었습니다. 스스로 아무것도 하지 않는 이벤트는 목록에 없습니다.
''')

# Notes in Lista zdarzeń.
EVENTS = read('''
Zdarzenie wyzwolenia grobów poprzednich papieży | Freeing the former popes' tombs | 선대교황의 묘 해방 이벤트
Zakończono akcję wyzwolenia grobów poprzednich papieży | All former popes' tombs freed | 선대교황의 묘 해방 완료
Rozmowa z Parte, Strona Dobra | Talk with Parte, good side | 파르테와 대화, 선의 길
Rozmowa z Parte, Strona Zła | Talk with Parte, evil side | 파르테와 대화, 악의 길
Flaga informująca, czy dostałeś zaklęcie, aby wejść do Ogrodu Światła | Flag: whether you got the magic word for the Garden of Light | 빛의 정원에 들어가는 주문을 받았는지 나타내는 플래그
Konfrontacja z Białym Smokiem | Facing the White Dragon | 화이트 드래곤과의 대면
Poznaj mnicha, który służy Halon | Meeting the priest who serves Halom | 할롬을 섬기는 제사장과의 만남
Zdarzenie teleportacyjne związane z Wyspą Snów | Teleport of the Island of Dreams | 꿈의 섬 관련 텔레포트 이벤트
Rozmowa z bogiem snu Halonem | Talk with Halom, god of dreams | 꿈의 신 할롬과 대화
Drugie spotkanie z Białym Smokiem | Second meeting with the White Dragon | 화이트 드래곤과의 두 번째 만남
Wyzwolenie Ołtarza Vary | Freeing Vara's Altar | 바라의 제단 해방
Wyzwolenie Ołtarza Numy | Freeing Numa's Altar | 누마의 제단 해방
Wyzwolenie Ołtarza Harasa | Freeing Harass's Altar | 하라스의 제단 해방
Spotkanie z duchem Haras | Meeting the spirit of Harass | 하라스의 영혼과의 만남
Zdarzenie testowe lwa | Test event for the Trial of the Dead | 사자의 시험 이벤트
Druga rozmowa z Harasem | Second talk with Harass | 하라스와의 두 번째 대화
Sprawdzenie rozmowy z Parte | Checks the talk with Parte | 파르테와의 대화 확인
Wydarzenie kończące grę | Event that ends the game | 게임을 끝내는 이벤트
Wydarzenie, które odbywa się po wejściu do Świętego Biskupstwa | Event after entering the Papal Court | 교황청에 들어간 뒤의 이벤트
Zdarzenie wykonywane po załadowaniu mapy | Event after loading the map: | 맵을 불러온 뒤 실행:
Flaga wydarzenia | Event flag | 이벤트 플래그
Przy składaniu deklaracji | When you make the promise | 약속할 때
Sprawdzenie, czy Król Goblinów nie żyje | Checks whether the Goblin King is dead | 고블린킹이 죽었는지 확인
Sprawdzenie, czy umowa została przyjęta i zakończona | Checks whether the deal was accepted and completed | 제안을 수락하고 완료했는지 확인
Pochwała cnoty | Praise of virtue | 미덕을 칭찬
Odrzucenie cnoty | Rejection of virtue | 미덕을 부정
Związane z dziennikiem | Related to the journal | 일지 관련
Czy przyniesiono księgę | Whether the book was brought | 책을 가져왔는지 여부
Prośba o pieniądze | Asking for money | 돈을 요구
Zdobycie naszyjnika z wykorzystaniem percepcji | Getting the necklace using Perception | 퍼셉션으로 목걸이 획득
Sprawdź, czy przywiozłeś Naszyjnik Bogactwa | Checks whether you brought the Rich Man's Necklace | 부자의 목걸이를 가져왔는지 확인
Część sprawy | Part of the matter | 사건의 일부
Zdarzenie, które określa, czy bransoletka została sprzedana poszukiwaczowi przygód | Decides whether the armlet was sold to the adventurer | 팔찌를 모험가에게 팔았는지 판정
Przypadek spotkania kupca po sprzedaży poszukiwaczowi przygód | Case: meeting the merchant after selling to the adventurer | 모험가에게 판 뒤 상인을 만난 경우
Sprawdzenie czy masz bransoletkę podczas rozmowy z poszukiwaczami przygód | Checks whether you have the armlet when talking to the adventurer | 모험가와 대화할 때 팔찌가 있는지 확인
Sprawdzenie czy masz bransoletkę | Checks whether you have the armlet | 팔찌가 있는지 확인
Sprzedaż bransoletki poszukiwaczom przygód | Selling the armlet to the adventurer | 모험가에게 팔찌 판매
Przyjęcie misji i zdobycie klucza bandytów | Accepting the quest and getting the Bandit Key | 퀘스트를 수락하고 산적의 열쇠 획득
Przypadek kłamstwa | Case: a lie | 거짓말한 경우
Sprawdzenie czy misja została ukończona | Checks whether the quest was completed | 퀘스트 완료 여부 확인
Sprawdzenie czy herszt bandytów nie żyje | Checks whether the Bandit King is dead | 산적두목이 죽었는지 확인
Czy podkowa została zabrana | Whether the horseshoes were taken | 편자를 가져갔는지 여부
Sprawdzenie, czy Skim poprosił o rybę | Checks whether Skim asked for the fish | 스킴이 물고기를 부탁했는지 확인
Nabycie podkowy | Getting the horseshoes | 편자 획득
Sprawdzenie czy masz podkowę | Checks whether you have the horseshoes | 편자가 있는지 확인
Czy Skim prosił o przyniesienie ryby | Whether Skim asked you to bring the fish | 스킴이 물고기를 가져오라고 부탁했는지 여부
Sprawdź czy masz rybę | Checks whether you have the fish | 물고기가 있는지 확인
Przypadek podkowy | Case: horseshoes | 편자의 경우
Flaga do kupowania rumu szlamowego | Flag for buying Slime Rum | 슬라임 럼주 구입 플래그
Sprawdzenie czy masz szlamowy rum | Checks whether you have Slime Rum | 슬라임 럼주가 있는지 확인
Pogłoska o korupcji Starszyzny | Rumour about the Elder's corruption | 장로의 비리에 대한 소문
Flaga odrzucenia oferty Starszego | Flag: the Elder's offer rejected | 장로의 제안 거절 플래그
Sprawdzenie, czy przyjęto ofertę | Checks whether the offer was accepted | 제안을 수락했는지 확인
Sprawdzenie, czy odrzucono ofertę | Checks whether the offer was rejected | 제안을 거절했는지 확인
Zdarzenie, w którym poznaje się imię pijaka | Learning the drunk's name | 주정뱅이의 이름을 알게 되는 이벤트
Kompromis ze Starszyzną i zakończenie misji | Deal with the Elder and the end of the quest | 장로와 타협하고 퀘스트 종료
Starszy zostaje aresztowany i misja się kończy | The Elder is arrested and the quest ends | 장로가 체포되고 퀘스트 종료
Sprawdzenie, czy zdobyto klucz | Checks whether you got the key | 열쇠를 얻었는지 확인
Sprawdzenie czy masz rękawicę | Checks whether you have the gauntlet | 건틀릿이 있는지 확인
Aby ustalić, czy to koniec kłamstwa | Checks whether the lie is over | 거짓말이 끝났는지 확인
Przyjęcie oferty Neila | Accepting Neil's offer | 닐의 제안 수락
Sprawdzenie czy prawda nie została ujawniona | Checks whether the truth stayed hidden | 사실이 밝혀지지 않았는지 확인
Sprawdzenie młotka podczas rozmowy z | Checks for the hammer when talking to | 망치 확인, 대화 상대:
Wzrost morale po odrzuceniu oferty Neila | Morale rises after rejecting Neil's offer | 닐의 제안을 거절하여 MORAL 상승
Przypadki i zdarzenia, w których fakty nie zostały ujawnione | Cases where the truth was not revealed | 사실이 밝혀지지 않은 경우
Po zaakceptowaniu oferty Neila decyduje czy misja dobiegła końca | After accepting Neil's offer, decides whether the quest is over | 닐의 제안을 수락한 뒤 퀘스트 종료 여부 판정
Sprawdzenie czy oferta Neila została przyjęta | Checks whether Neil's offer was accepted | 닐의 제안을 수락했는지 확인
Sprawdzenie, czy oferta Neila została przyjęta w misji Młota Artisana | Checks whether Neil's offer was accepted in the quest The Craftsman's Hammer | 장인의 망치 퀘스트에서 닐의 제안을 수락했는지 확인
Sprawdzenie posiadania młotka | Checks whether you have the hammer | 망치가 있는지 확인
Wzrost morale zależne od odpowiedzi | Morale rises, depending on the answer | 대답에 따른 MORAL 상승
Spadek morale zależne od odpowiedzi | Morale drops, depending on the answer | 대답에 따른 MORAL 하락
Sprawdzenie końca zdarzenia | Checks the end of the event | 이벤트 종료 확인
Sprawdzenie czy masz księgę historyczną | Checks whether you have the chronicle | 역사서가 있는지 확인
Sprawdzenie czy masz plecak | Checks whether you have the pack | 배낭이 있는지 확인
Sprawdzenie czy masz orchideę | Checks whether you have the orchid | 난초가 있는지 확인
Kara za posiadanie fałszywej orchidei | Penalty for having the fake orchid | 가짜 난초를 가진 벌
Sprawdzenie czy została sprzedana poszukiwaczowi przygód | Checks whether it was sold to the adventurer | 모험가에게 팔았는지 확인
Sprawdzenie czy misja została zakończona przez podanie podróbki | Checks whether the quest was finished with the fake | 가짜를 주고 퀘스트를 끝냈는지 확인
Sprawdzenie przypadku wręczania i odbierania podróbek | Checks the case of handing over the fake | 가짜를 주고받은 경우 확인
Sprawdzenie posiadania Orchidei Bogów | Checks whether you have the Orchid of the Gods | 신의 난초가 있는지 확인
Wypada Orchidea Bogów | The Orchid of the Gods drops | 신의 난초가 떨어짐
Sprawdź czy masz wszystkie klejnoty | Checks whether you have all the gems | 보석을 모두 가지고 있는지 확인
Sprawdzenie morale | Checks morale | MORAL 확인
Powodzenie | Success | 성공
Sprawdzenie czy rzeczywiście został doniesiony | Checks whether it was really delivered | 실제로 전달되었는지 확인
Aby ustalić, czy masz list | Checks whether you have the letter | 편지가 있는지 확인
Zdarzenie w sprawie, otrzymane od żołnierzy | Quest event started by the soldiers | 병사에게서 받는 퀘스트 이벤트
Sprawdzenie posiadania wilczego zęba | Checks whether you have the Wolf's Tooth | 늑대의 송곳니가 있는지 확인
Zdarzenie na Wyspie Wodnej | Event on Water Island | 물의 섬 이벤트
Sprawdzenie czy masz Rhoot | Checks whether you have the lute | 류트가 있는지 확인
Sprawdzenie czy masz liść | Checks whether you have the leaf | 나뭇잎이 있는지 확인
Sprawdzenie czy wnioskowano o więcej spraw | Checks whether you asked for more | 추가로 요구했는지 확인
Spadnięcie liścia | The leaf falls | 나뭇잎이 떨어짐
Wzrost wartości | Higher price | 가격 인상
Dodatkowe zdarzenie | Extra event | 추가 이벤트
Sprawdzenie czy masz piopioły | Checks whether you have the ashes | 유골이 있는지 확인
Sprawdzenie podjęcia się misji | Checks whether the quest was taken | 퀘스트를 받았는지 확인
Sprawdzenie podjęcia misji | Checks whether the quest was taken | 퀘스트를 받았는지 확인
Misja po prochy z cmentarza | Quest for the ashes from the graveyard | 묘지의 유골을 찾는 퀘스트
Odszkodowanie wyrównawcze | Compensation | 보상금
Nagroda przy wnioskowaniu o misję | Reward if you asked for payment | 보수를 요구한 경우의 보상
Nagroda domyślna | Default reward | 기본 보상
Zdarzenie uniemożliwiające wejście | Event that blocks the entrance | 입장을 막는 이벤트
Sprawdzenie eksterminacji | Checks whether all are killed | 전멸 여부 확인
Za każdym razem gdy zginie potwór, sprawdź eksterminację | Checks whether all are killed each time a monster dies | 몬스터가 죽을 때마다 전멸 여부 확인
Czy masz ramię ożywieńca | Whether you have the Undead Arm | 언데드의 팔이 있는지 여부
Sprawdzenie czy masz Smoczą Łuskę | Checks whether you have the dragon scale | 드래곤 스케일이 있는지 확인
Oddanie Smoczej Łuski | Handing over the dragon scale | 드래곤 스케일을 줌
Jeśli nie została oddana | If it was not handed over | 주지 않은 경우
Czy dziennik został wyniesiony | Whether the diary was taken out | 일지를 가지고 나왔는지 여부
Czy pozbyć się Kuli Zła | Whether to destroy the Evil Orb | 악의 오브를 없앨지 여부
Czy masz dziennik | Whether you have the diary | 일지가 있는지 여부
Pozbycie się Kuli Zła | Getting rid of the Evil Orb | 악의 오브 제거
Czy Kula Zła została usunięta | Whether the Evil Orb was destroyed | 악의 오브가 제거되었는지 여부
Flaga usunięcia Kuli Zła | Flag: Evil Orb destroyed | 악의 오브 제거 플래그
Jeśli masz Zamrożone Serce | If you have the Frozen Heart | 얼어버린 심장이 있는 경우
Po rozbiciu Kuli Zła | After breaking the Evil Orb | 악의 오브를 부순 뒤
Czy masz kartę światła | Whether you have the Light Tarot | 빛의 탈롯카드가 있는지 여부
Czy masz kartę śmierci | Whether you have the Death Tarot | 죽음의 탈롯카드가 있는지 여부
Sprawdzenie, czy oddano kartę światła | Checks whether the Light Tarot was handed over | 빛의 탈롯카드를 주었는지 확인
Oddanie karty światła | Handing over the Light Tarot | 빛의 탈롯카드를 줌
Oddanie karty śmierci | Handing over the Death Tarot | 죽음의 탈롯카드를 줌
Kupno karty światła | Buying the Light Tarot | 빛의 탈롯카드 구입
Kupno karty śmierci | Buying the Death Tarot | 죽음의 탈롯카드 구입
Sprawdzenie, czy starczy pieniędzy na kartę światła | Checks whether you can afford the Light Tarot | 빛의 탈롯카드를 살 돈이 있는지 확인
Sprawdzenie, czy starczy pieniędzy na kartę śmierci | Checks whether you can afford the Death Tarot | 죽음의 탈롯카드를 살 돈이 있는지 확인
Posiadanie listu Orgela | Having Orgel's Letter | 오르겔의 편지 소지
Otrzymanie togi plecionej | Getting the Web Robe | 웹 로브 획득
Czy masz Smoczą Łuskę | Whether you have the dragon scale | 드래곤 스케일이 있는지 여부
Czy masz łuskę Czerwonego Smoka | Whether you have the Red Dragon Scale | 레드 드래곤 스케일이 있는지 여부
Zdobycie łuski w Smoczej Skale | Getting the scale at the dragon's rock | 드래곤의 바위에서 스케일 획득
Nabycie pancerza z łuski Czerwonego Smoka | Getting the Red Dragon Armor | 레드 드래곤 아머 획득
Czy masz list krawca | Whether you have the Tailor's Letter | 재봉장이의 편지가 있는지 여부
Czy masz barwiącą pigułkę | Whether you have the Dyes | 염색약이 있는지 여부
Otrzymanie magicznej barwionej pigułki | Getting the Magic Dyes | 마법의 염색약 획득
Czy masz magiczną barwioną pigułkę | Whether you have the Magic Dyes | 마법의 염색약이 있는지 여부
Czy masz buławę | Whether you have the Bulova | 블로바가 있는지 여부
Otrzymanie buławy | Handing over the Bulova | 블로바를 전달
Odmowa oddania buławy | Refusing to hand over the Bulova | 블로바를 주지 않음
Czy spotkałeś Lether Mais | Whether you met Leather Mace | 레더 메이스를 만났는지 여부
Czy masz eliksir wiedzy | Whether you have the Wisdom Potion | 지혜의 물약이 있는지 여부
Czy został oddany, czy nie | Whether it was handed over or not | 주었는지 여부
Otrzymanie | Received | 받음
Wypicie | Drinking it | 마심
Czy masz naszyjnik księżniczki | Whether you have the Prince's Necklace | 왕자의 목걸이가 있는지 여부
Znalezienie naszyjnika księżniczki | Finding the Prince's Necklace | 왕자의 목걸이 발견
Czy naszyjnik książęcy został przywieziony | Whether the Prince's Necklace was brought | 왕자의 목걸이를 가져왔는지 여부
Czy zniszczono 4 kamienie księżycowe | Whether the 4 moonstones were destroyed | 월석 4개를 파괴했는지 여부
Jeśli zniszczono kamienie księżycowe | If the moonstones were destroyed | 월석을 파괴한 경우
Czy kupione za pieniądze | Whether it was bought with money | 돈으로 샀는지 여부
Czy masz błoto | Whether you have the Mud | 고운 진흙이 있는지 여부
Oddanie błota | Handing over the Mud | 고운 진흙을 줌
Sprzedaż błota | Selling the Mud | 고운 진흙 판매
Flaga spotkania ducha ognia | Flag: met the fire spirit | 불의 정령과 만난 플래그
Czy otrzymałeś w prezencie Szatę Możliwości | Whether you were given the Robe of Possibility | 가능성의 로브를 선물받았는지 여부
Sprawdzenie, czy masz Diabelską Kostkę | Checks whether you have the Devil's Cube | 악마의 큐브가 있는지 확인
Czy masz Szatę Możliwości | Whether you have the Robe of Possibility | 가능성의 로브가 있는지 여부
Otrzymanie szaty w prezencie | Getting the robe as a gift | 로브를 선물로 받음
W przypadku kłamstwa | If you lie | 거짓말한 경우
Oddanie bez targowania | Handing over without bargaining | 흥정 없이 줌
Oddawanie bez targowania | Handing over without bargaining | 흥정 없이 줌
Czy masz pióra kurczaka | Whether you have the Chicken Feather | 닭의 깃털이 있는지 여부
Misja po kurze pióra | Quest for the Chicken Feather | 닭의 깃털 퀘스트
Ocalenie duszy dziewczyny | Saving the girl's soul | 소녀의 영혼 구출
Rozmowa z matką w przypadku wchłonięcia duszy dziewczynki | Talk with the mother if the girl's soul was absorbed | 소녀의 영혼을 흡수한 경우 어머니와 대화
Czy dziewczynka została uratowana przed powierzeniem misji | Whether the girl was saved before the quest was given | 퀘스트를 받기 전에 소녀를 구했는지 여부
Czy dziewczynka została wchłonięta przed podjęciem misji | Whether the girl was absorbed before the quest was taken | 퀘스트를 받기 전에 소녀를 흡수했는지 여부
Czy dziewczynka została uratowana po podjęciu misji | Whether the girl was saved after the quest was taken | 퀘스트를 받은 뒤 소녀를 구했는지 여부
Czy dziewczynka została wchłonięta po podjęciu misji | Whether the girl was absorbed after the quest was taken | 퀘스트를 받은 뒤 소녀를 흡수했는지 여부
Czy masz herb | Whether you have the license | 증명패가 있는지 여부
Przypadek sprzedaży | Case: sold | 판매한 경우
Czy został sprzedany | Whether it was sold | 팔았는지 여부
Czy Lich nie żyje | Whether the Lich is dead | 리치가 죽었는지 여부
Czy Richie nie żyje | Whether the Lich is dead | 리치가 죽었는지 여부
Jajko bazyliszka znalezione | Basilisk Egg found | 바실리스크의 알 발견
Czy masz jajo bazyliszka | Whether you have the Basilisk Egg | 바실리스크의 알이 있는지 여부
Czy masz kosę | Whether you have the scythe | 낫이 있는지 여부
Oddaj kosę i sprawdź czy to już koniec | Hands over the scythe and checks whether this is the end | 낫을 주고 끝났는지 확인
Przypadek oddania kosy | Case: scythe handed over | 낫을 준 경우
Przypadek odmowy oddania kosy | Case: refusing to hand over the scythe | 낫을 주지 않은 경우
Podczas rozmowy z Bercusem | When talking to Bercuss | 베르쿠스와 대화할 때
Czy masz testament | Whether you have the will | 유언장이 있는지 여부
W przypadku otrzymania zlecenia od Lether Mais | If Leather Mace gave you the task | 레더 메이스의 의뢰를 받은 경우
Misja ekscentrycznego starca | Quest of the eccentric old man | 괴팍한 노인의 퀘스트
Czy zakończenie misji wręczeniem laski | Whether the quest ended with handing over the staff | 지팡이를 주고 퀘스트를 끝냈는지 여부
Czy masz laskę numer 8 | Whether you have the Abel Staff | 아벨스태프가 있는지 여부
Daj laskę numer 8 | Handing over the Abel Staff | 아벨스태프를 줌
Czy dałeś rybę | Whether you gave the fish | 물고기를 주었는지 여부
Czy to ryba pirapi | Whether it is a Pirapi Fish | 피로피 물고기인지 여부
Oddanie ryby | Handing over the fish | 물고기를 줌
Czy za 100 złotych | Whether for 100 gold | 100골드에 했는지 여부
Jeśli już wszystkiego wysłuchałeś | If you have listened to everything | 이야기를 모두 들은 경우
Czy wysłuchałeś wszystkiego | Whether you listened to everything | 이야기를 모두 들었는지 여부
Czy masz zwierciadło prawdy | Whether you have the Truth Mirror | 진실의 거울이 있는지 여부
Podjęcie misji | Taking the quest | 퀘스트 수락
Czy masz dokument od Zarządcy Połowów | Whether you have the Fishery Note | 어장 관리인의 문서가 있는지 여부
Wydanie dokumentu | Handing over the document | 문서를 줌
Ustawienie warunku Szlamowego Rumu | Sets the condition: Slime Rum | 슬라임 럼주 조건 설정
Czy masz szlamowy rum | Whether you have Slime Rum | 슬라임 럼주가 있는지 여부
Wymiana dokumentu za szlamowy rum | Trading Slime Rum for the document | 슬라임 럼주와 문서 교환
Czy była prośba o Szlamowy Rum | Whether Slime Rum was asked for | 슬라임 럼주를 부탁받았는지 여부
Czy masz pierścień królewski | Whether you have the Royal Family Ring | 왕족의 반지가 있는지 여부
Czy masz podeszwę stopy niedźwiedzia | Whether you have the White Bear Paws | 백곰의 발바닥이 있는지 여부
Zdarzenie, w którym rożec skłania do odszukania małego czwororożca | The Corn asks you to find the little Quadcorn | 콘이 어린 쿼드콘을 찾아 달라고 부탁하는 이벤트
Czy wyszedł mały czwororożec | Whether the little Quadcorn came out | 어린 쿼드콘이 나왔는지 여부
Spotkanie z duchem Króla Ziemi | Facing the King of the Earth | 대지의 왕과의 대면
Spotkanie z duchem Królowej Wody | Facing the Queen of the Water | 물의 여왕과의 대면
Spotkanie z duchem Króla Ognia | Facing the King of the Fire | 불의 정령왕과의 대면
Spotkanie z duchem Króla Wiatru | Facing the King of the Wind | 바람의 정령왕과의 대면
Dołączenie do drużyny | Joining the party | 파티 합류
Sprawdź czy może dołączyć | Checks whether they can join | 합류할 수 있는지 확인
Rozstanie | Parting | 이별
Odchodzi | Leaves: | 떠남:
Ołtarz Zmartwychwstania | Altar of rebirth | 부활의 제단
Wskrzesza | Revives | 부활
Zatrucie przy wchodzeniu na określony obszar | Poisoning when entering a certain area | 특정 지역에 들어갈 때 중독
Uszkodzenia podczas nadepnięcia na ogień w lochu | Damage from stepping on fire in a dungeon | 던젼에서 불을 밟을 때의 피해
Wezwanie straży | Calling the guards | 경비병 호출
Wzywa straż | Calls the guards | 경비병을 부름
Blokada pałacu papieskiego | Papal Court blocked | 교황청 봉쇄
Drzwi otwierają się automatycznie po wyciągnięciu miecza | The door opens by itself after the sword is pulled out | 검을 뽑으면 문이 자동으로 열림
Flaga gałki ocznej | Eye flag | 눈알 플래그
Zniszczenie kamienia księżycowego | Destroying a moonstone | 월석 파괴
Ciało księcia | Prince's corpse | 왕자의 시체
Zwłoki poszukiwacza przygód | Adventurer's corpse | 모험가의 시체
Blokada wejścia | Entrance blocked | 입구 봉쇄
4 dźwignie | 4 levers | 레버 4개
Ołtarz Krwi i Ciała | Altars of blood and flesh | 피와 살의 제단
3 ściany bestii | 3 Beast walls | 눈알 벽 3개
Po teleporcie, 2 poziom | After the teleport, level 2 | 텔레포트 후, 2층
4 ołtarze | 4 altars | 제단 4개
''')
