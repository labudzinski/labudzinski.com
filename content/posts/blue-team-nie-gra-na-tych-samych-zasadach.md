---
date: 2026-12-12T18:36:22+01:00
description: Od kiedy prowadzę DataLeakTracker, coraz częściej zastanawiam się, co sam zrobiłbym na miejscu ludzi, którzy mieli nie dopuścić do wycieku.
draft: false
pgp_key_fingerprint: 9670 B378 988E 18A5 B30E 75D7 5CDE 946A 4160 C229
pgp_signature: |
  -----BEGIN PGP SIGNATURE-----

  iQJoBAABCABSFiEElnCzeJiOGKWzDnXXXN6UakFgwikFAmsdmgAbFIAAAAAABAAO
  bWFudTIsMi41KzEuMTIsMCwzGBxkb21pbmlrQGxhYnVkemluc2tpLmNvbQAKCRBc
  3pRqQWDCKX0MEACegaCbTM/w1Vx37mrIdYbcS2ze/gZ0kX6tm6Y/SUkhqgCJqq/O
  XX6xvuwYMOQ74kLzGMxzmLXwNv7K4lmja4jxX+NodS75yhywlalAeCPP9yYsfVC9
  WZNzceVeJsiEalWE3vRzgw4uyywL1FoBVmv4Sncb6Cgb/HgJIYiWuDNMh4P4cgnS
  SlHYUZYWYHB5k09UiKKpchCAhMCVLR2gOMeZnt+w6HD0SoQH1xWcu8TYjo2nuzma
  noHekXEvKYe3Bs4orRAOzfxW5sx//EJQF2UYEpN5L6juq+74rBW9sXXUxvQnKM4k
  u3QRujg85ICZ73+70KkbFayD2/mI8gDMq5/hvaDdPd2GBxQI4tJSzir9IJYr3r8R
  ZlXlXhDbk+urm0O7bn3D1hOY4aRKUaqaIEJB0zTrBbeXfORyXeV5ElYz9wLANv+z
  eJ9a2tYEWVA9Ppu/p4sLt5CRjmVnp+SfL44deM1diEkgkS6B2XThB5bKtf7Ae4zg
  7GJ2hI3EJLef00y7aMI+A0M61ys9IekfBST/g4TCXluB2pv3xW5A6ZKzzH1htPHN
  Tyi9laJqVQfjpzlQvo/83AkwHNxezcj9+PEkl05i8FaWLEFWP1VwbpHBDgaXQcPs
  mU/bOcv/S4egkN74ULxoNTYAFaSt3Nvd27kuri+ji0KmgZVMhLEBrKl9ew==
  =rvB9
  -----END PGP SIGNATURE-----
tags:
  - bezpieczeństwo
  - Blue Team
  - AI
  - wycieki
  - DataLeakTracker
title: Blue Team nie gra na tych samych zasadach
toc: false
---

Od jakiegoś czasu zastanawiam się, ile razy moje dane już wyciekły.

I w zasadzie dopiero gdy napisałem to zdanie, dotarło do mnie, że zapytałem „ile razy”, a nawet przez chwilę nie zastanowiłem się nad tym, czy w ogóle wyciekły, bo to, że wyciekły jest już pewne, choć nigdy nie dostałem formalnej informacji, że tak się stało.

Od jakiegoś czasu na [DataLeakTracker.org](https://dataleaktracker.org/pl/) publikuję wyniki własnych analiz OSINT dotyczących wycieków danych. Czytam komunikaty firm, przekopuję się przez publicznie dostępne materiały i próbuję oddzielić to, co udało się potwierdzić, od tego, co ktoś gdzieś napisał, a cała reszta zdążyła już po nim powtórzyć.

W chwili, kiedy piszę ten tekst, mam w rejestrze 140 incydentów, z czego 97 potwierdzonych. Na stronie głównej widać osiem z nich. Jest tam taka kolumna „Osoby”. Wpisuję w niej, ilu ludzi dotyczył dany incydent, o ile uda mi się to ustalić.

Przy wszystkich ośmiu mam kreskę. Osiem razy „nie wiem”. Osiem najnowszych incydentów bez informacji o dotkniętych osobach.

Nie ma tygodnia, żebym nie trafił na informację o tym, że komuś wyciekły dane osobowe. Imiona, nazwiska, adresy zamieszkania, numery telefonów, PESEL-e, czasami dokumentacja medyczna, czasami informacje o finansach. Przecież o wyciekach czytałem na długo przed tym, zanim zabrałem się za pisanie DataLeakTrackera. A jednak dopiero kiedy zacząłem zbierać te informacje w jednym miejscu, przeraziła mnie skala tego zjawiska.

Mam też pewien problem z pisaniem o cudzych włamaniach. Czytam opis incydentu i łapię się na tym, że już po kilku zdaniach wiem, co na ich miejscu zrobiłbym lepiej. Znam już skutek, czasami znam przyczynę, mogę sobie spokojnie poczytać, co na ten temat napisali inni i z całą tą wiedzą zabrać się za ocenianie człowieka, który musiał podjąć decyzję, zanim się tego wszystkiego dowiedział.

Jestem ciekawy co sam napiszę, jeżeli któregoś dnia przyjdzie mi opisywać włamanie do systemu, za którego bezpieczeństwo sam odpowiadam.

Nie mam najmniejszych podstaw, żeby twierdzić, że mi się to nie przytrafi. I chyba właśnie dlatego czytając o kolejnych wyciekach, coraz częściej zastanawiam się, co ja bym zrobił na miejscu ludzi, którzy mieli do nich nie dopuścić.

## Podobno AI też się myli

Kiedy pisałem [o następcach script kiddie](/posts/od-script-kiddie-do-prompt-kiddie/), trochę sobie z nich pożartowałem. Zresztą nadal bawi mnie przekonanie, że człowiek, który nie rozumie odpowiedzi na zadane przez siebie pytanie, staje się specjalistą w danej dziedzinie z chwilą, w której tę odpowiedź otrzymał.

Dużo mniej mnie to bawi, kiedy pomyślę, że do wyrządzenia mi szkody ten człowiek wcale nie musi zostać specjalistą.

Coraz częściej czytam o wykorzystaniu agentów AI do przeprowadzania ataków. 5 listopada 2026 roku [CERT-EU opisał kampanie, w których przestępcy korzystali z ARTEX](https://cert.europa.eu/blog/from-penetration-testing-to-cyber-threat-beware-of-artex). To narzędzie do automatyzacji testów penetracyjnych. W części przypadków opisanych przez [Check Point Research](https://research.checkpoint.com/2026/hacking-on-autopilot-inside-artex-cybercrime-campaigns/) po określeniu celu przez człowieka agenci samodzielnie decydowali o dalszym przebiegu działań.

Badacze znaleźli 2557 systemów, na których działały panele ARTEX. W chwili badania 1608 z nich było aktywnych i publicznie dostępnych.

I znowu mam dwie bardzo konkretne liczby, z którymi niewiele mogę zrobić. Gdyby ktoś mnie zapytał, jak skuteczny jest ARTEX, musiałbym odpowiedzieć, że nie wiem. Z liczby znalezionych paneli nie wywnioskuję, ile prób podjęto, ile z nich zakończyło się włamaniem ani przy ilu potrzebna była pomoc człowieka. Tym bardziej nie mam pojęcia, przy ilu wyciekach, które sam opisałem, ktoś w ogóle korzystał z AI. Jednak z własnych testów mogę tylko domniemywać, że jego skuteczność rośnie wraz z czasem i tym, kto faktycznie wydaje polecenia.

Próbuję się czasami pocieszać tym, że przecież wiem, jakie bzdury potrafią wygenerować modele językowe. Każdy, kto trochę dłużej wykorzystuje je do programowania, miał zapewne okazję poświęcić na poprawianie tych bzdur więcej czasu niż zajęłoby mu samodzielne napisanie kawałka kodu.

Tyle że ja, zanim uruchomię taki kod na produkcji, chciałbym się upewnić, że niczego mi tam nie zepsuje. Człowiek, który próbuje się do mnie włamać, może sobie pozwolić na to, żeby jego agent się pomylił. Nawet wielokrotnie, bo robi to u mnie, w moim środowisku, a co gorsze, nie musi się tym przejmować.

I tu, cholera, kończę się pocieszać.

## Sam bym sobie na to nie pozwolił

Gdybym jutro zaproponował, żebyśmy dali agentowi AI dostęp do całej naszej infrastruktury produkcyjnej i pozwolili mu samodzielnie sprawdzić, do których systemów uda mu się włamać, chętnie zobaczyłbym miny osób, którym przedstawiłbym taki plan testów do akceptacji.

Chociaż, jak się nad tym dłużej zastanawiam, wystarczyłoby mi lustro.

Sam chciałbym wiedzieć, co ten agent będzie robił, do jakich danych uzyska dostęp, co może przy okazji uszkodzić i w jaki sposób zamierzamy nad tym wszystkim zapanować. A gdyby w grę wchodziła jeszcze infrastruktura któregoś z naszych dostawców, to podejrzewam, że dostawca również miałby w tej sprawie coś do powiedzenia.

Człowiek, który zamierza się do nas włamać, może przeprowadzić taki eksperyment bez pytania mnie o zdanie. Co gorsza, jeżeli w trakcie tego eksperymentu coś u mnie przestanie działać, to ja będę miał awarię i będzie to mój problem, nie jego.

Zdaję sobie sprawę, że przestępcy mieli w głębokim poważaniu moją zgodę na długo przed pojawieniem się AI. Automatyzacja ataków też jest mniej więcej taką nowością jak ja w branży IT. Zastanawia mnie natomiast, ile razy ktoś, kto utknął i zwyczajnie nie wiedział, co dalej zrobić, dał sobie w końcu spokój. I ile razy dzisiaj w tym samym miejscu agent poradzi sobie bez niego.

Ta niewiadoma jest dla mnie cholernie przerażająca.

No dobrze, przecież my też możemy korzystać z AI. Możemy, korzystamy i byłbym ostatnim człowiekiem, który namawiałby kogokolwiek do ręcznego przekopywania się przez gigabajty logów, jeżeli można sobie tę pracę zautomatyzować.

Spróbujmy jednak pójść odrobinę dalej. Skoro ufam agentowi na tyle, żeby na podstawie analizy tych logów obudził mnie w środku nocy, bo jego zdaniem ktoś właśnie wyciąga dane z mojego systemu, to dlaczego właściwie ma mnie budzić? Niech odetnie dostęp.

I już w trakcie pisania poprzedniego zdania zacząłem się zastanawiać, komu, do czego i co jeszcze przy okazji przestanie działać.

Wróciłem do szacowania ryzyka. Cholera. Nawet pisząc ten felieton nie udało mi się tego uniknąć, cóż za chichot losu, nieprawdaż?

## Ryzyko do zaakceptowania

Mam ochotę napisać, że w momencie, w którym ktoś właśnie kopiuje sobie bazę z danymi moich klientów, wszystkie te szkolenia, certyfikaty, audyty, normy, a na dokładkę całe RODO mogę sobie wsadzić w…

I zaraz sam ze sobą zaczynam się kłócić, bo przecież gdybym dostał informację, że wyciekły moje dane, sam zacząłbym sprawdzać, czy firma dopełniła swoich obowiązków. Mało tego, zapewne bardzo chciałbym się dowiedzieć, kto w tej firmie uznał, że takie ryzyko jest do zaakceptowania. I czyje właściwie ryzyko miał na myśli.

Jakoś znacznie łatwiej przychodzi mi akceptowanie ryzyka, kiedy siedzę po tej stronie biurka, po której wypełnia się stosowną rubrykę.

Nie chciałbym, żeby człowiek odpowiedzialny za bezpieczeństwo moich danych mógł sobie pozwolić na taką samą dowolność jak człowiek, który zamierza je ukraść. Sam od niego wymagam, żeby przestrzegał prawa, stosował się do standardów i zastanowił się nad konsekwencjami swoich decyzji. A chwilę później, już jako członek Blue Teamu, zastanawiam się, jakim cudem mamy z tym drugim walczyć jak równy z równym.

I żebyśmy się dobrze zrozumieli. Gdyby ktoś zapytał mnie, co można zrobić, żeby lepiej zabezpieczyć konkretny system, pewnie przegadalibyśmy pół nocy. Podejrzewam zresztą, że o kilka rzeczy zdążylibyśmy się po drodze pokłócić.

Gdybym jednak uważał, że to wszystko nie ma sensu, szkoda byłoby mi tej nocy.

Dlatego wracam myślami do tego, co napisałbym w DataLeakTrackerze, gdyby kiedyś przyszło mi opisać włamanie do własnego systemu. Obawiam się, że byłby to jeden z dłuższych tekstów w serwisie. Wreszcie wiedziałbym, dlaczego tylu rzeczy, które po włamaniu wydają się oczywiste, nie zrobiliśmy przed włamaniem.

I ta łatwość, z jaką potrafiłbym to wszystko po fakcie wytłumaczyć, trochę mnie przeraża.

Bo dzisiaj, kiedy jeszcze mogę coś zrobić, siedzę nad znacznie krótszym pytaniem.

**Jak się skutecznie bronić?**
