"""Quests for the Zadania section: title (as in the diary of the CD version, PL 1.41), who gives it, what to do, rewards.

Written by hand from the dialogs (NpcInGame/Dlg*.dlg, Pgp*.pgp), scripts (Ref/Event*.scr) and diary (Quest.scr), checked against the
2001 walkthrough (archives/prv/solucja.html). {5} is a link to the map of dungeon 5, | starts a new line.
A reward is (label, parts). A number is an event: gold, experience, morale and items are read from its script by build-quests.py.
Names are those of the CD version, not of the 2022-23 fan patch; words in brackets after a title are ours.
Original game only: when the only known script comes from the 2022-23 fan patch and the walkthrough is silent, the reward is NONE.
"""
NONE = 'Nie ustalono'
MAIN = [
    ('Główny wątek', [
        ('List wuja', 'Wuj Ronin, Lehem (Aesh)', 'Zanieś list królowi Fredricowi do zamku w Jaken. Bez listu straż nie wpuści.', [('', [73])]),
        ('Król Fredric', 'Fredric, zamek w Jaken', 'Odszukaj Rewę Chkel: najpierw dom Kasana, na płn.-zach. od Fetae, potem spotkanie na płd. od Jeya.', [('', [75])]),
        ('Spotkanie z Rewą Chkel', 'Rewa Chkel, na płd. od Jeya', 'Z kartą dworu wejdź do Watykanu. Uwolnij dusze we wszystkich grobach papieży - {3}, {4}. Potem spotkaj się z Rewą w Ilem (Shereg).', [('', [88])]),
        ('Spotkanie z Rewą Chkel (Ilem)', 'Rewa Chkel, Ilem (Shereg)', 'Ze znakiem pałacu idź do zamku w Youli i porozmawiaj z Jusenem Henem, bratem Yassa.', [('', [90])]),
        ('Król Shereg', 'Jusen Hen, zamek w Youli', 'Zanieś wisiorek do Yassa Hena, na płd. od Kokav.', [('', ['Kamień Runiczny', 'Pióro Przestrzeni'])]),
        ('Mistrz Yass', 'Yass Hen, na płd. od Kokav', 'Porozmawiaj ze starcem Tatto Senem w ruinach Miasta Świętych, na wsch. od Youli, i wróć do Yassa.', []),
        ('Syn Piach', 'Yass Hen', 'Opowiedz wszystko królowi Fredricowi w Jaken.', []),
        ('Pytanie króla Fredrica', 'Fredric, zamek w Jaken', 'Szukaj księcia Casry w Watykanie, a potem idź na Górę Kardia, na zach. od Jeya.', []),
        ('Pytanie do Ronina', 'Ronin Galuc, Góra Kardia', 'Wróć do Yassa Hena. Od morale zależy, którą stroną potoczy się dalej gra.', []),
    ]),
    ('Strona Dobra', [
        ('Kamienie trzech bogów', 'Yass Hen', 'Zapytaj Parte Allenso w Tamu (Yam), gdzie są kamienie.', []),
        ('Miejsce bogów', 'Parte Allenso, Tamu', 'Zdobądź trzy kamienie i połóż je na ołtarzach.|Vary: Barlog - {18}. Ołtarz: Aesh, na płn. od Jeya.|Numy: Ogród Światła. Ołtarz: Shereg, na wsch. od Lawy.|Harassa: Biały smok. Ołtarz: Yam, na płn. od Tamu.', []),
        ('Ogród światła', 'Diphanui, na płn. od Jeya (Aesh)', 'Poznaj zaklęcie i wejdź do ogrodu na Farmie Bogów.', [('', ['Kamień Duchów Numy'])]),
        ('Spotkanie z Białym Smokiem', 'Biały smok - {8}', 'Smok chce zgody Halroma. Idź do Huntlery\'ego w Ayal.', []),
        ('Pałeczka Huntlery\'a', 'Huntlery, Ayal', 'Z laską przejdź przez tajemny znak, na wsch. od Ayal.', [('', [104])]),
        ('Test Halroma', 'Halrom', 'Przejdź {6} i {7}, porozmawiaj z Halromem i wróć do Białego smoka.', []),
        ('Obietnica Białego smoka', 'Biały smok - {8}', 'Spotkaj smoka w Aesh, na płn.-zach. od Varagel.', [('', [110])]),
    ]),
    ('Strona Zła', [
        ('Duch świętego człowieka', 'Duch, dom Yassa Hena', 'Zapytaj Parte Allenso w Tamu (Yam), gdzie są klejnoty.', []),
        ('Klejnoty nieba i ziemi', 'Parte Allenso, Tamu', 'Zdobądź dwa klejnoty i połóż je na ołtarzach - {22}.|Nieba: Czerwony smok - {16}.|Ziemi: skrzynia - {14}.', []),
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
        ('Zgubiona księga mistrza', 'Roken, na wsch. od Jaken', 'Znajdź Księgę Mędrców - leży na ziemi, na płn.-zach. od Jaken.', [('Oddana', [227]), ('Oddana za zapłatą', [228])]),
        ('Pytanie złodzieja', 'Huba, Jaken', 'Zabierz klucz pijanemu Garry\'emu w gospodzie w Jaken i weź naszyjnik ze skrzyni w jego domu.', [('', [237])]),
        ('Bransoleta kupca', 'Hakam, na płd. od Jaken', 'Odbierz bransoletę bandytom, na zach. od Lehem. Mallatt, na płd. od Jaken, chce ją odkupić.', [('Oddana Hakamowi', [249]), ('Sprzedana Mallattowi', [248]), ('Potem kłamstwo Hakamowi', [245])]),
        ('Pozbyć się bandytów', 'Yachz, Komae', 'Zabij Herszta bandy - {2}. Yachz daje klucz do drzwi.', [('Po zabiciu herszta', [257]), ('Kłamstwo, że już po nim', [256])]),
        ('Najlepsza podkowa', 'Raodin, na płd.-zach. od Komae', 'Weź podkowę od Skima, na płn.-zach. od Varagel, za rybę Pirapi.', [('', [269])]),
        ('Rękawica Chakry', 'Chakra, Fetae', 'Znajdź rękawicę w obozowisku Orków, na płd. od Fetae.', [('Oddana', [288]), ('Zatrzymana', [287])]),
        ('Król Arat', 'Andis, Varagel', 'Znajdź Ziemski medal - {5}, i połóż go na ołtarzu na Schodach Ziemi, Yam, na płd.-zach. od Tamu.', [('', [810])]),
        ('Worek Mudina', 'Mudin, Varagel', 'Odzyskaj plecak ze skrzyni - {5}.', [('', [339])]),
        ('Lek boga', 'Shuwel, na płn. od Jeya', 'Przynieś Orchideę Bogów z Farmy Bogów, na płn. od Jeya.', [('Prawdziwa orchidea', [349]), ('Fałszywa orchidea', [348])]),
        ('Fałszywy lek', 'Dakan, na płn. od Jeya', 'Sprzedaj mu Orchideę Bogów. Fałszywą możesz oddać Shuwelowi.', [('', [353])]),
        ('Bohater Światła', 'Stain, Watykan', 'Zbierz pięć Klejnotów Światła: {2}, {10}, {17}, {19}, {20}.', [('', [369])]),
        ('Kościana Tarcza', 'Nicolss, na wsch. od Varagel', 'Przynieś Wilczy Kieł - {11}.', [('', [409])]),
        ('Wodna Wyspa', 'Koditto, na płd.-wsch. od Varagel', 'Zapytaj o Królową Wody mędrca Simanę w Jeya, a potem przynieś Koditto Wieczny Śnieg od kupców.', [('', ['Przejście na Wodną Wyspę'])]),
        ('Bogini wody', 'Mantis, Wodna Wyspa', 'Przynieś Maskę Maim - {12}.', [('', [812])]),
    ]),
    ('Zadania w Shereg', [
        ('Kapitan rycerzy Lether Mais', 'Bercuss Yam, Ilem', 'Znajdź Lethera Maisa w Simie (Yam) i wróć.', [('', [554])]),
        ('Legendarna Buława', 'Shimun, Ilem', 'Odbierz buławę Esrze, na płn.-wsch. od Ilem. Najpierw trzeba pokonać jego hieny.', [('Oddana', [544]), ('Zatrzymana', [545])]),
        ('Szczątki mędrca', 'Retrin, na płd.-wsch. od Ilem', 'Znajdź Lek Mądrości - {12}.', [('Oddany', [564]), ('Wypity', [565])]),
        ('Rhoot poety', 'Gelma, na płn.-wsch. od Youli', 'Znajdź Rhoot (przedmiot: Wędrowny minstrel Ryutt) w skrzyni, na płn. od Ayal.', [('', [439])]),
        ('Liść Shatry', 'Sham, Youla', 'Weź liść z drzewa Shatry, na płn.-zach. od Pnewmy.', [('Oddany', [449, 448]), ('Oddany za dopłatą', [449, 447])]),
        ('Nadzieja Orgela', 'Orgel, Youla', 'Przynieś prochy jego ojca z grobu, na płn. od Pnewmy.', [('Bez zapłaty', [459]), ('Za zapłatą', [458])]),
        ('Pleciona Toga', 'Marios, Pnewma', 'Zanieś mu list Orgela.', [('', [513])]),
        ('Książę Henden', 'Eto, zamek w Youli', 'Znajdź zwłoki księcia i zniszcz cztery księżycowe ołtarze Szklanym Młotem - {11}.', [('Naszyjnik księżniczki', [573]), ('Zniszczone ołtarze', [576])]),
        ('Wspaniałomyślność', 'Horus, zamek w Youli', 'Przynieś lecznicze błoto od kupców, np. z Tamu (Yam).', [('Z góry', [581]), ('Oddana', [584]), ('Sprzedana', [585])]),
        ('Cygański Tarot', 'Huma, Pnewma', 'Kup jedną z dwóch kart od Garona, na płn. od Youli: Kartę Światła (500 szt. złota) albo Kartę Śmierci (100). Tylko Karta Światła przywraca wzrok.', [('Karta Światła', [505]), ('Karta Śmierci', [506])]),
        ('Pozbyć się Draków', 'Raff, Ayal', 'Zabij wszystkie Draki - {10}.', [('', [469])]),
        ('Badania magów', 'Geld, Ayal', 'Przynieś Rękę Ożywieńca. Ma ją jeden Zombie na cmentarzu, na płn. od Pnewmy.', [('', [479])]),
        ('Smocza zbroja łuskowa', 'Bubun, Kokav', 'Przynieś Łuskę Smoka - {8}, a potem Łuskę Czerwonego Smoka - {16}.', [('Łuska Smoka', ['Smocza zbroja łuskowa']), ('Łuska Czerwonego Smoka', [527])]),
        ('Łuska Smoka', 'Naga, Lawa', 'Przynieś Łuskę Smoka - {8}. Ta sama łuska jest potrzebna w zadaniu Smocza zbroja łuskowa.', [('Z góry', [481]), ('Oddana', [484]), ('Zatrzymana', [485])]),
        ('Oszalały Yeti', 'Garia, Lawa', 'Znajdź dziennik przy zwłokach Savana - {9}. Potem weź od Garii Zaginione serce, przejdź przez płomienie i zniszcz Kulę Zła.', [('Dziennik', [495]), ('Zniszczona Kula Zła', [500])]),
        ('Król ognia, Puru', 'Dpalma, Lawa', 'Znajdź Lodowy Wisiorek - {12}. Użyj go przy źródle ducha, przy wejściu do Lochu Wilka, a zdobytym ogniem rozpal wieczny ogień, na wsch. od Lawy.', [('', [820])]),
    ]),
    ('Zadania w Yam', [
        ('Kostka Diabła', 'Nupec, na płd.-wsch. od Yale', 'Znajdź kostkę w skrzyni, na płn. od Kohale.', [('', [604])]),
        ('Pióro', 'Kalito, na płd.-wsch. od Yale', 'Weź kurze pióro z kojca, na płn.-zach. od Yale.', [('', ['Mikstura Leb ×10'])]),
        ('Herb rycerza', 'Persin, Kohale', 'Znajdź herb w skrzyni, na zach. od Harl.', [('Oddany', [683]), ('Sprzedany', [684])]),
        ('Los szypra', 'Sgarya, Harl', 'Zdobądź zezwolenie od Balpuna w Harl za Szlamowy Rum.', [('Rum dla Balpuna', ['600 szt. złota', '50 PD']), ('Zezwolenie dla Sgaryi', [753])]),
        ('Bazyliszek z Yale', 'Zmana, Nahashi', 'Weź jajo z gniazda, na płd.-zach. od Hali.', [('Z góry', [701]), ('Jajo', [709])]),
        ('Ostrze Mrocznego Rycerza', 'Hule, Tamu', 'Znajdź kosę w skrzyni w Labiryncie Ciemności.', [('Oddana', [714]), ('Zatrzymana', [715])]),
        ('Wola króla', 'Lether Mais, Sima', 'Przyjdź do niego po rozmowie z Bercussem w Ilem. Testament jest w zamkniętej skrzyni w zamku w Yale. Potem odwiedź nowego króla Bercusse w Yale.', [('Lether Mais', [726]), ('Król Bercuss', [724])]),
        ('Starzec', 'Gelma, Sima', 'Znajdź jego kostur (Laska 8) w skrzyni, na płn.-wsch. od Simy, a potem daj mu rybę Pirapi i 100 szt. złota.', [('', [741])]),
        ('Lustro prawdy', 'Legin, Hala', 'Kup zwierciadło w sklepie z akcesoriami.', [('Oddane', [745]), ('Sprzedane', [746])]),
        ('Walka księcia', 'Edler Yam, zamek w Yale', 'Znajdź pierścień rodziny królewskiej w skrzyni, na płd.-zach. od Hali.', [('', [773])]),
        ('Łapa białego niedźwiedzia', 'Shgal, zamek w Yale', 'Przynieś podeszwę stopy białego niedźwiedzia. Ma ją jeden z nich, Shereg, na wsch. od Ayal.', [('', [784])]),
        ('Król Wiatru Anemos', '-', 'Znajdź Wskaźnik Duchów Wiatru - {13}, i umieść go na Filarze Ducha Wiatru, na płn. od Nahashi.', [('', [821])]),
    ]),
]
# at the bottom, in a table of their own; the giver's region is named here
OPEN = [
    ('Nagroda nie ustalona', [
        ('Dwulicowość starszego', 'Sharatt, Komae (Aesh)', 'Daj mu Szlamowy Rum i porozmawiaj z Elbą, na płn. od Komae. Możesz wziąć łapówkę albo odmówić, dostać od Sharatta klucz do domu Elby i oddać Starszego straży.', [('Łapówka albo oddanie straży', [NONE]), ('Wydanie Sharatta', [278])]),
        ('List żołnierza', 'Blead, na płd.-wsch. od Komae (Aesh)', 'Zanieś list jego bratu w Simie (Yam) i wróć.', [('', [NONE])]),
        ('Zbroja Protekcji', 'Dupan, na płd. od Yale (Yam)', 'Zanieś barwiące pigułki i list Gagabowi, Shereg, na płd.-zach. od Kokav, i wróć z magicznymi barwionymi pigułkami.', [('U Gagaba', ['100 PD']), ('U Dupana', [NONE])]),
        ('Minotaur', 'Maria, Kohale (Yam)', 'Dotrzyj do kryształu z duszą jej córki - {13}, i wróć.', [('', [NONE])]),
        ('Loch Spuki', 'Czterorożec, przy wejściu do Lochu Rożców Spuki (Yam)', 'Uwolnij małego Czterorożca - {19}, i wróć.', [('', [NONE])]),
    ]),
    # they have a diary entry or people talking about them, but no dialog starts them
    ('Niedostępne w grze', [
        ('Młot', 'Rigem, na płn. od Fetae (Aesh)', 'Odzyskanie skradzionego młota rzemieślnika.', []),
        ('Hebanowy artefakt', 'Rigem, na płn. od Fetae (Aesh)', 'Miecz z Hebanowego Kamienia.', []),
        ('Historia Dman', 'Pinkel, Varagel (Aesh)', 'Wypożyczenie księgi historycznej z Watykanu.', []),
        ('Zapalona lampa', 'Ksiądz z Watykanu (Aesh)', 'Odebranie lampy Kościejowi z Farmy Bogów.', []),
        ('Szpieg w królestwie', 'Minister, zamek w Jaken (Aesh)', 'Znalezienie żołnierza, który zdradza tajemnice Watykanowi.', []),
        ('Król Kościejów', 'Nasim, Nahashi (Yam)', 'Przepędzenie Kościejów.', []),
        ('Nawiedzony podróżnik', 'Sanson, Harl (Yam)', 'Odszukanie przyjaciela porwanego przez Kościeja.', []),
        ('Przychylność Shem', 'Shem', 'Dostarczenie listu do Atol w Varagel.', []),
    ]),
]

# Event scripts of each quest (Ref/EventNNNN.scr), found from the script headings, the dialogs and the map objects.
# A script used by two quests is listed in both. Quests with no script are left out.
FILES = {
    'List wuja': '70-71 73', 'Król Fredric': '74-75', 'Spotkanie z Rewą Chkel': '76-88', 'Spotkanie z Rewą Chkel (Ilem)': '89-90',
    'Król Shereg': '91', 'Mistrz Yass': '92-93', 'Syn Piach': '94', 'Pytanie króla Fredrica': '95-96', 'Pytanie do Ronina': '97-98',
    'Kamienie trzech bogów': '99 119', 'Miejsce bogów': '111-113', 'Ogród światła': '101-102', 'Spotkanie z Białym Smokiem': '103',
    'Pałeczka Huntlery\'a': '104-106', 'Test Halroma': '107', 'Obietnica Białego smoka': '108 110',
    'Duch świętego człowieka': '98 100 119', 'Klejnoty nieba i ziemi': '114-116', 'Test posłańca': '117-118', 'Papież Piach': '130 148',
    'Pozbądź się Goblina': '201-202 206-207 210', 'Rozmowa z mistrzem': '211-212', 'Zgubiona księga mistrza': '221-222 226-228 230',
    'Pytanie złodzieja': '231-232 236-237 240', 'Bransoleta kupca': '241-242 245-250', 'Pozbyć się bandytów': '251 256-260',
    'Najlepsza podkowa': '261-263 265-270', 'Rękawica Chakry': '283 286-290', 'Król Arat': '311 320 810',
    'Worek Mudina': '331-332 339-340', 'Lek boga': '341-345 348-350', 'Fałszywy lek': '351-353 359-360',
    'Bohater Światła': '361-363 369-370', 'Kościana Tarcza': '401-402 409-410', 'Wodna Wyspa': '411-413', 'Bogini wody': '421-423 812',
    'Kapitan rycerzy Lether Mais': '551-552 554 560', 'Legendarna Buława': '534-538 541 543-545 548-550', 'Szczątki mędrca': '561-565 570',
    'Rhoot poety': '431-432 439-440', 'Liść Shatry': '441-444 447-450', 'Nadzieja Orgela': '451-455 458-460', 'Pleciona Toga': '512-514',
    'Książę Henden': '571-576 580 1095-1099', 'Wspaniałomyślność': '581-585 590', 'Cygański Tarot': '501-511',
    'Pozbyć się Draków': '461 463-464 466 469-470', 'Badania magów': '471-472 479-480', 'Smocza zbroja łuskowa': '522 525-527',
    'Łuska Smoka': '481 483-485 490', 'Oszalały Yeti': '491-500 1121', 'Król ognia, Puru': '591 819-820',
    'Kostka Diabła': '601-604 606-607 610', 'Pióro': '651-654 660', 'Herb rycerza': '681-685 690', 'Los szypra': '751-757 760',
    'Bazyliszek z Yale': '701-703 709-710', 'Ostrze Mrocznego Rycerza': '711-715 720', 'Wola króla': '721 724-726 730',
    'Starzec': '728 731 733-742', 'Lustro prawdy': '743-747 750', 'Walka księcia': '771-773 780',
    'Łapa białego niedźwiedzia': '781 783-784 790', 'Król Wiatru Anemos': '821',
    'Dwulicowość starszego': '271-281', 'List żołnierza': '391 393 395 399', 'Zbroja Protekcji': '531-533 611-614',
    'Minotaur': '664-665 668-672', 'Loch Spuki': '791-792 795-796 800', 'Młot': '294-296 298-299 301-303',
    'Hebanowy artefakt': '304 306-309', 'Historia Dman': '322 329', 'Król Kościejów': '696-697', 'Nawiedzony podróżnik': '761 763-764 770',
}
