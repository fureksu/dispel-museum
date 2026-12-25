"""Quests for the Zadania section: title (as in the diary), who gives it, what to do, rewards.

Written by hand from the dialogs (NpcInGame/Dlg*.dlg, Pgp*.pgp), scripts (Ref/Event*.scr) and diary (Quest.scr), checked against the
2001 walkthrough (archives/prv/solucja.html). {5} is a link to the map of dungeon 5, | starts a new line.
A reward is (label, parts). A number is an event: gold, experience, morale and items are read from its script by build-quests.py.
Original game only: when the only known script comes from the 2022-23 fan patch and the walkthrough is silent, the reward is NONE.
"""
NONE = 'Nie ustalono'
MAIN = [
    ('Główny wątek', [
        ('List Wuja', 'Wuj Ronin, Lehem (Aesh)', 'Zanieś list królowi Fredricowi do zamku w Jaken. Bez listu straż nie wpuści.', [('', [73])]),
        ('Król Fredric', 'Fredric, zamek w Jaken', 'Odszukaj Rewę Chkel: najpierw dom Kasana, na płn.-zach. od Fetae, potem spotkanie na płd. od Jeya.', [('', [75])]),
        ('Rewa Chkel', 'Rewa Chkel, na płd. od Jeya', 'Z kartą dworu wejdź do Watykanu. Uwolnij dusze we wszystkich grobach papieży - {3}, {4}. Potem spotkaj się z Rewą w Ilem (Shereg).', [('', [88])]),
        ('Narada Czystej Cnoty', 'Rewa Chkel, Ilem (Shereg)', 'Ze znakiem pałacu idź do zamku w Youli i porozmawiaj z Jusenem Henem, bratem Yassa.', [('', [90])]),
        ('Król Shereg', 'Jusen Hen, zamek w Youli', 'Zanieś wisiorek do Yassa Hena, na płd. od Kokav.', [('', ['Kamień Runiczny', 'Pióro Przestrzeni'])]),
        ('Mistrz Yass', 'Yass Hen, na płd. od Kokav', 'Porozmawiaj ze starcem Tatto Senem w ruinach Miasta Świętych, na wsch. od Youli, i wróć do Yassa.', []),
        ('Historia Piacha', 'Yass Hen', 'Opowiedz wszystko królowi Fredricowi w Jaken.', []),
        ('Zaginięcie Casry', 'Fredric, zamek w Jaken', 'Szukaj księcia Casry w Watykanie, a potem idź na Górę Kardia, na zach. od Jeya.', []),
        ('Góra Kardia', 'Ronin Galuc, Góra Kardia', 'Wróć do Yassa Hena. Od morale zależy, którą stroną potoczy się dalej gra.', []),
    ]),
    ('Strona Dobra', [
        ('Kamienie Trzech Bogów', 'Yass Hen', 'Zapytaj Parte Allenso w Tamu (Yam), gdzie są kamienie.', []),
        ('Kamienie Bogów', 'Parte Allenso, Tamu', 'Zdobądź trzy kamienie i połóż je na ołtarzach.|Vary: Barlog - {18}. Ołtarz: Aesh, na płn. od Jeya.|Numy: Ogród Światła. Ołtarz: Shereg, na wsch. od Lawy.|Harassa: Biały smok. Ołtarz: Yam, na płn. od Tamu.', []),
        ('Ogród Światła', 'Diphanui, na płn. od Jeya (Aesh)', 'Poznaj zaklęcie i wejdź do ogrodu na Farmie Bogów.', [('', ['Kamień Ducha Numy'])]),
        ('Spotkanie z Białym Smokiem', 'Biały smok - {8}', 'Smok chce zgody Halroma. Idź do Huntlery\'ego w Ayal.', []),
        ('Laska Snów', 'Huntlery, Ayal', 'Z laską przejdź przez tajemny znak, na wsch. od Ayal.', [('', [104])]),
        ('Test Halroma', 'Halrom', 'Przejdź {6} i {7}, porozmawiaj z Halromem i wróć do Białego smoka.', []),
        ('Obietnica Białego Smoka', 'Biały smok - {8}', 'Spotkaj smoka w Aesh, na płn.-zach. od Varagel.', [('', [110])]),
    ]),
    ('Strona Zła', [
        ('Duch Świętego', 'Duch, dom Yassa Hena', 'Zapytaj Parte Allenso w Tamu (Yam), gdzie są klejnoty.', []),
        ('Klejnoty Nieba i Ziemi', 'Parte Allenso, Tamu', 'Zdobądź dwa klejnoty i połóż je na ołtarzach - {22}.|Nieba: Czerwony smok - {16}.|Ziemi: skrzynia - {14}.', []),
        ('Test posłańca', 'Harass - {22}', 'Zdobądź Koronę posłańca - {25}, i wróć do sali Harassa.', []),
    ]),
    ('Zakończenie', [
        ('Papież Piach', '-', 'Pokonaj Papieża Piacha w dworze papieskim. Zakończenie zależy od wybranej strony.', []),
    ]),
]
SIDE = [
    ('Zadania w Aesh', [
        ('Pozbądź się Goblina', 'Kain, na płn. od Lehem', 'Zabij Króla Goblinów - {1}.', [('Zapłata po zadaniu', ['650 szt. złota', '100 PD', '+5 morale']), ('Zapłata z góry', [202, '100 PD'])]),
        ('Rozmowa z mistrzem', 'Gabu, Lehem', 'Porozmawiaj z nim o przygodach.', [('Podziękowanie za rady', ['+5 morale']), ('Pochwała egoizmu', ['-5 morale'])]),
        ('Zaginiona księga mędrca', 'Roken, na wsch. od Jaken', 'Znajdź Księgę mistrza - leży na ziemi, na płn.-zach. od Jaken.', [('Oddana', [227]), ('Oddana za zapłatą', [228])]),
        ('Prośba złodzieja', 'Huba, Jaken', 'Zabierz klucz pijanemu Garry\'emu w gospodzie w Jaken i weź naszyjnik ze skrzyni w jego domu.', [('', [237])]),
        ('Bransoleta kupca', 'Hakam, na płd. od Jaken', 'Odbierz bransoletę bandytom, na zach. od Lehem. Mallatt, na płd. od Jaken, chce ją odkupić.', [('Oddana Hakamowi', [249]), ('Sprzedana Mallattowi', [248]), ('Potem kłamstwo Hakamowi', [245])]),
        ('Pozbyć się bandytów', 'Yachz, Komae', 'Zabij Herszta bandy - {2}. Yachz daje klucz do drzwi.', [('Po zabiciu herszta', [257]), ('Kłamstwo, że już po nim', [256])]),
        ('Najlepsze podkowy', 'Raodin, na płd.-zach. od Komae', 'Weź podkowę od Skima, na płn.-zach. od Varagel, za rybę Pirapi.', [('', [269])]),
        ('Rękawice Chakry', 'Chakra, Fetae', 'Znajdź rękawicę w obozowisku Orków, na płd. od Fetae.', [('Oddana', [288]), ('Zatrzymana', [287])]),
        ('Król Ziemi Erez', 'Andis, Varagel', 'Znajdź Medal Ziemi - {5}, i połóż go na ołtarzu na Schodach Ziemi, Yam, na płd.-zach. od Tamu.', [('', [810])]),
        ('Plecak Mhudina', 'Mhudin, Varagel', 'Odzyskaj plecak ze skrzyni - {5}.', [('', [339])]),
        ('Lek Boga', 'Shuwel, na płn. od Jeya', 'Przynieś Orchideę Bogów z Farmy Bogów, na płn. od Jeya.', [('Prawdziwa orchidea', [349]), ('Fałszywa orchidea', [348])]),
        ('Fałszywy Lek', 'Dakan, na płn. od Jeya', 'Sprzedaj mu Orchideę Bogów. Fałszywą możesz oddać Shuwelowi.', [('', [353])]),
        ('Bohater Światła', 'Stain, Watykan', 'Zbierz pięć Klejnotów Światła: {2}, {10}, {17}, {19}, {20}.', [('', [369])]),
        ('Kościana Tarcza', 'Nicolss, na wsch. od Varagel', 'Przynieś Wilczy Kieł - {11}.', [('', [409])]),
        ('Wodna Wyspa', 'Koditto, na płd.-wsch. od Varagel', 'Zapytaj o Królową Wody mędrca Simanę w Jeya, a potem przynieś Koditto Wieczny Śnieg od kupców.', [('', ['Przejście na Wodną Wyspę'])]),
        ('Królowa Wody Maim', 'Mantis, Wodna Wyspa', 'Przynieś Maskę Maim - {12}.', [('', [812])]),
    ]),
    ('Zadania w Shereg', [
        ('Kapitan Lether Mais', 'Bercuss Yam, Ilem', 'Znajdź Lethera Maisa w Simie (Yam) i wróć.', [('', [554])]),
        ('Legendarna Buława', 'Shimun, Ilem', 'Odbierz buławę Esrze, na płn.-wsch. od Ilem. Najpierw trzeba pokonać jego hieny.', [('Oddana', [544]), ('Zatrzymana', [545])]),
        ('Eliksir Wiedzy', 'Retrin, na płd.-wsch. od Ilem', 'Znajdź Lek Mądrości - {12}.', [('Oddany', [564]), ('Wypity', [565])]),
        ('Lutnia Barda', 'Gelma, na płn.-wsch. od Youli', 'Znajdź lutnię w skrzyni, na płn. od Ayal.', [('', [439])]),
        ('Liść Shatry', 'Sham, Youla', 'Weź liść z drzewa Shatry, na płn.-zach. od Pnewmy.', [('Oddany', [449, 448]), ('Oddany za dopłatą', [449, 447])]),
        ('Życzenie Orgela', 'Orgel, Youla', 'Przynieś prochy jego ojca z grobu, na płn. od Pnewmy.', [('Bez zapłaty', [459]), ('Za zapłatą', [458])]),
        ('Pleciona Toga', 'Marios, Pnewma', 'Zanieś mu list Orgela.', [('', [513])]),
        ('Książę Hendon', 'Eto, zamek w Youli', 'Znajdź zwłoki księcia i zniszcz cztery księżycowe ołtarze Szklanym Młotem - {11}.', [('Naszyjnik księcia', [573]), ('Zniszczone ołtarze', [576])]),
        ('Wspaniałomyślność', 'Horus, zamek w Youli', 'Przynieś borowinę od kupców, np. z Tamu (Yam).', [('Z góry', [581]), ('Oddana', [584]), ('Sprzedana', [585])]),
        ('Karta Tarota', 'Huma, Pnewma', 'Kup jedną z dwóch kart od Garona, na płn. od Youli: Kartę Światła (500 szt. złota) albo Kartę Śmierci (100). Tylko Karta Światła przywraca wzrok.', [('Karta Światła', [505]), ('Karta Śmierci', [506])]),
        ('Pozbyć się Draków', 'Raff, Ayal', 'Zabij wszystkie Draki - {10}.', [('', [469])]),
        ('Nekromanta', 'Geld, Ayal', 'Przynieś Rękę Ożywieńca. Ma ją jeden Zombie na cmentarzu, na płn. od Pnewmy.', [('', [479])]),
        ('Smocza Zbroja', 'Bubun, Kokav', 'Przynieś Łuskę Białego Smoka - {8}, a potem Czerwonego - {16}.', [('Łuska Białego Smoka', ['Smocza zbroja łuskowa']), ('Łuska Czerwonego Smoka', [527])]),
        ('Łuska Smoka', 'Naga, Lawa', 'Przynieś Łuskę Białego Smoka - {8}. Ta sama łuska jest potrzebna na Smoczą Zbroję.', [('Z góry', [481]), ('Oddana', [484]), ('Zatrzymana', [485])]),
        ('Oszalałe Yeti', 'Garia, Lawa', 'Znajdź dziennik przy zwłokach Savana - {9}. Potem weź od Garii Zamarznięte Serce, przejdź przez płomienie i zniszcz Kulę Zła.', [('Dziennik', [495]), ('Zniszczona Kula Zła', [500])]),
        ('Król Ognia Puru', 'Dpalma, Lawa', 'Znajdź Lodowy Wisiorek - {12}. Użyj go przy źródle ducha, przy wejściu do Lochu Wilka, a zdobytym ogniem rozpal wieczny ogień, na wsch. od Lawy.', [('', [820])]),
    ]),
    ('Zadania w Yam', [
        ('Kostka Diabła', 'Nupec, na płd.-wsch. od Yale', 'Znajdź kostkę w skrzyni, na płn. od Kohale.', [('', [604])]),
        ('Ptasie Pióro', 'Kalito, na płd.-wsch. od Yale', 'Weź kurze pióro z kojca, na płn.-zach. od Yale.', [('', ['Mikstura Leb ×10'])]),
        ('Herb Rycerza', 'Persin, Kohale', 'Znajdź herb w skrzyni, na zach. od Harl.', [('Oddany', [683]), ('Sprzedany', [684])]),
        ('Sieć Szypra', 'Sgarya, Harl', 'Zdobądź zezwolenie od Balpuna w Harl za Szlamowy Rum.', [('Rum dla Balpuna', ['600 szt. złota', '50 PD']), ('Zezwolenie dla Sgaryi', [753])]),
        ('Jajo Bazyliszka', 'Zmana, Nahashi', 'Weź jajo z gniazda, na płd.-zach. od Hali.', [('Z góry', [701]), ('Jajo', [709])]),
        ('Kosa Mrocznego Rycerza', 'Hule, Tamu', 'Znajdź kosę w skrzyni w Labiryncie Ciemności.', [('Oddana', [714]), ('Zatrzymana', [715])]),
        ('Testament Króla', 'Lether Mais, Sima', 'Przyjdź do niego po rozmowie z Bercussem w Ilem. Testament jest w zamkniętej skrzyni w zamku w Yale. Potem odwiedź nowego króla Bercusse w Yale.', [('Lether Mais', [726]), ('Król Bercuss', [724])]),
        ('Ekscentryczny Starzec', 'Gelma, Sima', 'Znajdź jego kostur (Laska 8) w skrzyni, na płn.-wsch. od Simy, a potem daj mu rybę Pirapi i 100 szt. złota.', [('', [741])]),
        ('Zwierciadło Prawdy', 'Legin, Hala', 'Kup zwierciadło w sklepie z akcesoriami.', [('Oddane', [745]), ('Sprzedane', [746])]),
        ('Bunt Księcia', 'Edler Yam, zamek w Yale', 'Znajdź pierścień rodziny królewskiej w skrzyni, na płd.-zach. od Hali.', [('', [773])]),
        ('Łapy Białego Niedźwiedzia', 'Shgal, zamek w Yale', 'Ma je jeden z białych niedźwiedzi, Shereg, na wsch. od Ayal.', [('', [784])]),
        ('Król Wiatru Anemos', '-', 'Znajdź Wskaźnik Duchów Wiatru - {13}, i umieść go na Filarze Ducha Wiatru, na płn. od Nahashi.', [('', [821])]),
    ]),
]
# at the bottom, in a table of their own; the giver's region is named here
OPEN = [
    ('Nagroda nie ustalona', [
        ('Korupcja Starszego', 'Sharatt, Komae (Aesh)', 'Daj mu Szlamowy Rum i porozmawiaj z Elbą, na płn. od Komae. Możesz wziąć łapówkę albo odmówić, dostać od Sharatta klucz do domu Elby i oddać Starszego straży.', [('Łapówka albo oddanie straży', [NONE]), ('Wydanie Sharatta', [278])]),
        ('List Żołnierza', 'Bread, na płd.-wsch. od Komae (Aesh)', 'Zanieś list jego bratu w Simie (Yam) i wróć.', [('', [NONE])]),
        ('Magiczny Emblemat Ochronny', 'Dupan, na płd. od Yale (Yam)', 'Zanieś eliksiry i list Gagabowi, Shereg, na płd.-zach. od Kokav, i wróć z magicznymi eliksirami.', [('U Gagaba', ['100 PD']), ('U Dupana', [NONE])]),
        ('Potwór Minotaur', 'Maria, Kohale (Yam)', 'Dotrzyj do kryształu z duszą jej córki - {13}, i wróć.', [('', [NONE])]),
        ('Loch Czworożca', 'Czterorożec, przy wejściu do Lochu Rożców Spuki (Yam)', 'Uwolnij małego Czterorożca - {19}, i wróć.', [('', [NONE])]),
    ]),
    # they have a diary entry or people talking about them, but no dialog starts them
    ('Niedostępne w grze', [
        ('Młot kowalski', 'Rigem, na płn. od Fetae (Aesh)', 'Odzyskanie skradzionego młota rzemieślnika.', []),
        ('Hebanowy Miecz', 'Rigem, na płn. od Fetae (Aesh)', 'Miecz z Hebanowego Kamienia.', []),
        ('Kronika Dman', 'Pinkel, Varagel (Aesh)', 'Wypożyczenie kroniki z Watykanu.', []),
        ('Zapalona lampa', 'Ksiądz z Watykanu (Aesh)', 'Odebranie lampy Kościejowi z Farmy Bogów.', []),
        ('Szpieg w królestwie', 'Minister, zamek w Jaken (Aesh)', 'Znalezienie żołnierza, który zdradza tajemnice Watykanowi.', []),
        ('Król Kościejów', 'Nasim, Nahashi (Yam)', 'Przepędzenie Kościejów.', []),
        ('Porwany Awanturnik', 'Sanson, Harl (Yam)', 'Odszukanie przyjaciela porwanego przez Kościeja.', []),
        ('Przychylność Shem', 'Shem', 'Dostarczenie listu do Atol w Varagel.', []),
    ]),
]

# Event scripts of each quest (Ref/EventNNNN.scr), found from the script headings, the dialogs and the map objects.
# A script used by two quests is listed in both. Quests with no script are left out.
FILES = {
    'List Wuja': '70-71 73', 'Król Fredric': '74-75', 'Rewa Chkel': '76-88', 'Narada Czystej Cnoty': '89-90',
    'Król Shereg': '91', 'Mistrz Yass': '92-93', 'Historia Piacha': '94', 'Zaginięcie Casry': '95-96', 'Góra Kardia': '97-98',
    'Kamienie Trzech Bogów': '99 119', 'Kamienie Bogów': '111-113', 'Ogród Światła': '101-102', 'Spotkanie z Białym Smokiem': '103',
    'Laska Snów': '104-106', 'Test Halroma': '107', 'Obietnica Białego Smoka': '108 110',
    'Duch Świętego': '98 100 119', 'Klejnoty Nieba i Ziemi': '114-116', 'Test posłańca': '117-118', 'Papież Piach': '130 148',
    'Pozbądź się Goblina': '201-202 206-207 210', 'Rozmowa z mistrzem': '211-212', 'Zaginiona księga mędrca': '221-222 226-228 230',
    'Prośba złodzieja': '231-232 236-237 240', 'Bransoleta kupca': '241-242 245-250', 'Pozbyć się bandytów': '251 256-260',
    'Najlepsze podkowy': '261-263 265-270', 'Rękawice Chakry': '283 286-290', 'Król Ziemi Erez': '311 320 810',
    'Plecak Mhudina': '331-332 339-340', 'Lek Boga': '341-345 348-350', 'Fałszywy Lek': '351-353 359-360',
    'Bohater Światła': '361-363 369-370', 'Kościana Tarcza': '401-402 409-410', 'Wodna Wyspa': '411-413', 'Królowa Wody Maim': '421-423 812',
    'Kapitan Lether Mais': '551-552 554 560', 'Legendarna Buława': '534-538 541 543-545 548-550', 'Eliksir Wiedzy': '561-565 570',
    'Lutnia Barda': '431-432 439-440', 'Liść Shatry': '441-444 447-450', 'Życzenie Orgela': '451-455 458-460', 'Pleciona Toga': '512-514',
    'Książę Hendon': '571-576 580 1095-1099', 'Wspaniałomyślność': '581-585 590', 'Karta Tarota': '501-511',
    'Pozbyć się Draków': '461 463-464 466 469-470', 'Nekromanta': '471-472 479-480', 'Smocza Zbroja': '522 525-527',
    'Łuska Smoka': '481 483-485 490', 'Oszalałe Yeti': '491-500 1121', 'Król Ognia Puru': '591 819-820',
    'Kostka Diabła': '601-604 606-607 610', 'Ptasie Pióro': '651-654 660', 'Herb Rycerza': '681-685 690', 'Sieć Szypra': '751-757 760',
    'Jajo Bazyliszka': '701-703 709-710', 'Kosa Mrocznego Rycerza': '711-715 720', 'Testament Króla': '721 724-726 730',
    'Ekscentryczny Starzec': '728 731 733-742', 'Zwierciadło Prawdy': '743-747 750', 'Bunt Księcia': '771-773 780',
    'Łapy Białego Niedźwiedzia': '781 783-784 790', 'Król Wiatru Anemos': '821',
    'Korupcja Starszego': '271-281', 'List Żołnierza': '391 393 395 399', 'Magiczny Emblemat Ochronny': '531-533 611-614',
    'Potwór Minotaur': '664-665 668-672', 'Loch Czworożca': '791-792 795-796 800', 'Młot kowalski': '294-296 298-299 301-303',
    'Hebanowy Miecz': '304 306-309', 'Kronika Dman': '322 329', 'Król Kościejów': '696-697', 'Porwany Awanturnik': '761 763-764 770',
}
