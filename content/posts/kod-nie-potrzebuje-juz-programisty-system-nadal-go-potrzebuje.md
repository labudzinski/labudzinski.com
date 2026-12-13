---
date: 2026-12-13T17:26:34+01:00
description: O sztucznej inteligencji, inżynierii oprogramowania i pewnym nieporozumieniu, które zaczyna być coraz bardziej widoczne w branży IT.
draft: false
pgp_key_fingerprint: 9670 B378 988E 18A5 B30E 75D7 5CDE 946A 4160 C229
pgp_signature: |
  -----BEGIN PGP SIGNATURE-----

  iQJoBAABCABSFiEElnCzeJiOGKWzDnXXXN6UakFgwikFAmse24sbFIAAAAAABAAO
  bWFudTIsMi41KzEuMTIsMCwzGBxkb21pbmlrQGxhYnVkemluc2tpLmNvbQAKCRBc
  3pRqQWDCKVrWD/96ydtlB5S6HWPSPNcNd9CKUNeHS1WTOoPWuOaNiCFWNyQGcSIC
  qqPwvsJRUMEWKz9MG63SpazAkt2B5PSzjejKcs2WA6Smxp45wvp/TA1C7Dys/HVE
  x2ojZPJRIFHpFfxGhw7jPM/Tof6/ilir3k4PGWsE4Ru86JAqU/mM4n6tXLg5as4g
  eF5nW9fpsQG/T/uA4BYLK6OUMsgCtPGH9iDt6914fStKL2e9wyYdd7T9M5SLBmsb
  /XTZBfRxhbTPF2tApl6ol0J0yjYgzXhxx1K83ai5G4QAV35d+iNn4KRcNzUgCEuO
  Y3IW8VeTH7tunsDpTXTxJ1dpwsvWYD70j0lc+yMAm0LjhRsgVGd2KZ0/0dFU3zPg
  TDRnypaly5+aQcvbe5t6ei112xUfFzXDNylw1sF+rbKc8cmAbA40g+tItjcujOGF
  baZmitWSVS81jUYrHFA1sjXVt7O/0XjVKBRbEmZBJ5Fcd59b/U2JxBVCFwRXX2Zz
  bzEAj7/jRtiww7D2XCj4RxRA0gl89Ga3zmCFHcpQnqy5aYkDpk8WC6y0ND38B2Bu
  xdv8eh1OVCcx/wIg1XLtdXhh0koUe4Uzf83A8n6ZDCkPeZUgWOIzx17yH3RHlJYm
  IJRarC05ItMdGPMk9Hjtl1xukKD3laC5a/PVhvY5QuFM3gqU+ZAFWAj2Hw==
  =kLYp
  -----END PGP SIGNATURE-----
tags:
  - AI
  - programowanie
  - architektura
title: Kod nie potrzebuje już programisty. System nadal go potrzebuje.
toc: true
---

Jest coś interesującego w sposobie, w jaki część branży IT zaczęła opowiadać o rewolucji sztucznej inteligencji. Jeszcze niedawno programowanie było przedstawiane jako dziedzina wymagająca specjalistycznej wiedzy, wieloletniego doświadczenia, znajomości architektury systemów, algorytmów i języków programowania. Dzisiaj wystarczy zobaczyć kilka demonstracji modelu językowego, żeby usłyszeć, że większość tych kompetencji przestała mieć znaczenie. W końcu model potrafi napisać aplikację, stworzyć API, zaprojektować bazę danych, przygotować interfejs, skonfigurować kontenery, a nawet wygenerować dokumentację.

Wystarczy opisać mu problem. Resztę zrobi sam.

W tej narracji mylimy jednak umiejętność wytworzenia kodu z umiejętnością projektowania, rozwijania i utrzymywania oprogramowania.

To mniej więcej tak, jakbyśmy uznali, że skoro współczesna obrabiarka CNC potrafi wyprodukować skomplikowany element metalowy na podstawie projektu, to przestaliśmy potrzebować inżynierów mechaników, technologów, konstruktorów i ludzi rozumiejących proces produkcyjny. Operator maszyny może wykonać wiele rzeczy, które kiedyś wymagały specjalistycznych umiejętności. Nie oznacza to, że potrafi zaprojektować urządzenie, określić jego wymagania, przewidzieć sposób eksploatacji i wziąć odpowiedzialność za to, że będzie działało zgodnie z przeznaczeniem.

W oprogramowaniu jest ten sam problem, tylko znacznie łatwiej go przeoczyć, bo rezultat pracy nie ma postaci fizycznego przedmiotu. Kod można wygenerować w kilka sekund, skopiować, uruchomić i pokazać na ekranie. Wrażenie postępu jest natychmiastowe. Konsekwencje decyzji architektonicznych, organizacyjnych i technicznych mogą natomiast ujawnić się dopiero po miesiącach.

Nie mam wątpliwości, że AI potrafi napisać funkcję, przygotować endpointy czy wygenerować panel administracyjny. Interesuje mnie, kto rozumie to, co powstało, i kto podejmuje decyzje, kiedy system przestaje zachowywać się zgodnie z oczekiwaniami.

## Koniec religii nie oznacza końca inżynierii

Zacznę od rzeczy, z którą trudno mi polemizować. Z niektórych zasad programowania zrobiliśmy sobie religię. Kto choć raz próbował podyskutować o sensie zastosowania jakiegoś wzorca i w odpowiedzi dowiedział się, w którym rozdziale której książki jest ten wzorzec opisany, ten wie, o czym piszę.

Był sobie dość prosty problem. Wiadomo było, jak go rozwiązać, ale przy okazji ktoś wpadł na pomysł, że dobrze byłoby się przygotować również na ewentualność, gdyby za jakiś czas trzeba go było rozwiązać zupełnie inaczej. Powstawała więc abstrakcja. Później, na wszelki wypadek, jeszcze jedna warstwa pośrednia. Z biznesowego punktu widzenia nadal mieliśmy do zrobienia dokładnie to samo.

I tak rozwiązywanie problemu, który mieliśmy, schodziło na dalszy plan. Znacznie więcej uwagi poświęcaliśmy temu, którego jeszcze nie było.

Później, kiedy człowiek chciał się dowiedzieć, gdzie właściwie odbywa się ta jedna, dość prosta operacja, miał okazję zapoznać się z całym tym dobrodziejstwem. Zanim przebrnął przez interfejsy, fabryki i strategie, zdążył się już kilka razy zastanowić, czy szybciej by tego sam nie napisał.

Czego tu bronić?

Tylko jak z tego wyprowadzić wniosek, że możemy sobie darować całą inżynierię oprogramowania?

Z podobnymi problemami przy projektowaniu oprogramowania spotykali się przede mną inni programiści. Ktoś sobie z takim problemem poradził, ktoś inny zauważył, że ten sam pomysł sprawdza się również w innych systemach. Ktoś w końcu go nazwał i opisał. Kiedy myślę o strategii, wiem, jak oddzielić to, co może się zmieniać, od kodu, który z tego korzysta. Adapter pozwala mi odizolować resztę systemu od szczegółów zewnętrznego interfejsu. Wzorzec obserwatora podpowiada, jak powiadamiać inne komponenty o zmianach.

Od samego umieszczenia wzorca w kodzie moja implementacja nie stanie się lepsza. Mogę żadnego z nich w danym projekcie nie użyć. Przynajmniej jednak mam z czego wybierać.

Mam też z krytyką wzorców pewien kłopot. Jeżeli zarzucam komuś, że bezmyślnie zastosował jakiś wzorzec, powinienem umieć mu powiedzieć, do czego ten wzorzec służy i dlaczego akurat u niego niczego nie ułatwi. Z abstrakcją sprawa bywa jeszcze ciekawsza. Jej nadmiar czasem widać od razu, a tego, że w którymś miejscu mi jej zabrakło, mogę się dowiedzieć dopiero przy pierwszej próbie zmiany kodu.

Z SOLID-em można sobie w ten sposób dość szybko poradzić. Wystarczy koledze wytknąć, którą zasadę złamał, i uznać sprawę za załatwioną. Gdybym był tym kolegą, bardziej przydałaby mi się informacja, przy jakiej zmianie będę później przez to klął i dlaczego. Ile interfejsów musiałbym dopisać do aplikacji, żeby uznać, że już wystarczająco dobrze podzieliłem odpowiedzialność między komponenty? O tym, że źle ją podzieliłem, dowiem się najczęściej wtedy, kiedy przyjdzie mi coś w tej aplikacji zmienić. Podobnie z Clean Code. Chcę wiedzieć, w którym miejscu ktoś przestał rozumieć napisaną przeze mnie funkcję. Ile ma linijek, mogę sobie sprawdzić w edytorze.

Nie trzeba być wyznawcą żadnej z tych koncepcji, żeby rozumieć, dlaczego powstały. Zastrzegam sobie zresztą prawo do niezgadzania się z autorami nawet bardzo popularnych książek o programowaniu. Z tego, że ktoś przed laty napisał dobrą książkę, nie wynika, że do końca życia mam robić wszystko tak, jak mi w niej zalecił.

Mogę znać wzorzec i przez długi czas nie mieć powodu, żeby go zastosować. A kiedy w końcu trafię na problem, który ten wzorzec rozwiązuje, nadal muszę się zastanowić, czy więcej pracy nie przysporzę sobie, wprowadzając go do projektu. W obu przypadkach, kiedy po wzorzec sięgam i kiedy z niego rezygnuję, przydaje mi się dokładnie ta sama wiedza.

Możemy sobie zafundować długą dyskusję o tym, czy aby na pewno potrzebowaliśmy architektury heksagonalnej, CQRS, komunikacji asynchronicznej i kilkunastu bounded contexts. Być może bez żadnego z tych pomysłów niczego by nam nie brakowało. Skoro jednak z taką pewnością z nich rezygnujemy, powinniśmy wiedzieć, co każdy z nich miał nam ułatwić.

Z argumentem, że w tym konkretnym projekcie dany wzorzec do niczego się nie przyda, mogę się zgodzić. Argument, że model potrafi napisać kod bez wzorców, trochę mnie bawi. Przecież my też potrafiliśmy.

Jeśli mam do wyboru utrzymywanie dziesięciu mikroserwisów albo jednego modułu, który równie dobrze załatwi sprawę, z przyjemnością zostanę przy module. W małej aplikacji chcę móc za jakiś czas bez żalu wyrzucić część dzisiejszej implementacji i napisać ją od nowa, już z lepszą znajomością wymagań. Dość łatwo napisać kod, który później chętnie by się wyrzuciło. Znacznie trudniej napisać go tak, żeby dało się to zrobić bez ruszania połowy aplikacji.

Raz uznam więc, że warto dopisać jeszcze jedną warstwę, a innym razem, że najlepiej będzie ją usunąć. Moda na konkretną architekturę w tym wyborze nie pomoże.

Jeszcze niedawno trzeba było czasami tłumaczyć, dlaczego do rozwiązania prostego problemu wystarczy prosta implementacja. Dziś, kiedy tę implementację w kilka chwil potrafi przygotować AI, dla odmiany trzeba się tłumaczyć, po co w ogóle zastanawiałem się nad projektem. Między innymi po to, żeby się dowiedzieć, że w tym konkretnym przypadku mogę sobie darować całą resztę.

## Programowanie to nie tylko pisanie kodu

Kiedy czytam niektóre wypowiedzi o tym, jak AI zastąpi programistów, odnoszę wrażenie, że przez cały dzień siedzimy z otwartym edytorem i wpisujemy w nim kolejne linijki kodu.

Owszem, zdarza nam się i to.

Zanim napiszę pierwszą linijkę, muszę wiedzieć, jaki właściwie problem mam rozwiązać. Wydawałoby się, że wystarczy przeczytać wymagania. Tyle że w projektach biznesowych bardzo często już w pierwszym zdaniu dostaję propozycję rozwiązania. Ktoś w ten sposób próbuje mi wytłumaczyć, czego potrzebuje, i ma prawo nie wiedzieć, co jego propozycja oznacza dla organizacji i z czym się wiąże od strony technicznej.

Muszę się więc dowiedzieć, jak ten proces przebiega, kto w nim uczestniczy, z jakich danych korzysta i co go ogranicza. Który z systemów jest źródłem prawdy? Gdzie przebiegają granice domeny? Za którą operację odpowiada każdy z systemów i po czym poznam, że cały proces zakończył się poprawnie?

Dopiero teraz mogę się zabrać za podział systemu na komponenty. Gdzie zaczyna się i kończy transakcja? W których miejscach mogę sobie pozwolić na eventual consistency? Od tego zależy, jak te komponenty będą się ze sobą komunikowały, co zagwarantujemy w kontraktach i jak się zachowamy, gdy któryś z zewnętrznych systemów zawiedzie.

A przecież trzeba to jeszcze napisać, przetestować i wdrożyć. Zadbać o obserwowalność systemu, monitorować go, reagować na awarie. Przyjrzeć się, jak ludzie rzeczywiście korzystają z aplikacji, i na tej podstawie dalej ją rozwijać.

Jak z tego wszystkiego wyliczyć, ile czasu zajęło mi samo pisanie kodu?

Pytam, bo akurat koszt i czas napisania sporej części implementacji AI potrafi dziś radykalnie zmniejszyć. Bardzo się z tego cieszę. Zastanawiam się tylko, gdzie w tych wyliczeniach podziała się reszta mojej pracy.

Wygenerowanie endpointu API zajmie mi chwilę. Ustalenie, czy ten endpoint jest nam w ogóle potrzebny, może zająć znacznie dłużej. Podobnie ze schematem bazy danych i zrozumieniem tego, jak działa firma, której dane w tej bazie będę przechowywał. A jeżeli poproszę model o napisanie obsługi komunikatów, muszę jeszcze wiedzieć, co się stanie, kiedy ten sam komunikat dostanę drugi raz. Albo z opóźnieniem. Albo gdy dwa procesy jednocześnie zabiorą się za jego obsługę.

Oczywiście mogę od razu poprosić model, żeby wygenerował mi całą aplikację. Załóżmy nawet, że się udało.

Za jakiś czas ktoś w tej aplikacji coś zmieni. Powinien wiedzieć, do czego zdążyli się przyzwyczaić użytkownicy i od których elementów aplikacji zależy działanie innych systemów. Z tego, że kod się kompiluje, się tego nie dowie.

Ilekroć więc słyszę, że udało się wygenerować rozwiązanie, pytam, czy ktoś już sprawdził, czy rozwiązało ono problem, z którym przyszedł do nas użytkownik.

## AI potrafi wykonać zadanie. Ktoś musi wiedzieć, czy to było właściwe zadanie

Jeszcze do niedawna, chcąc sprawdzić jakiś pomysł, musiałem najpierw przekopać się przez dokumentację, porównać kilka bibliotek i napisać dość dużo kodu, żeby w ogóle mieć na czym eksperymentować. Dzięki dużym modelom językowym sporą część tej pracy mogę sobie dziś oszczędzić. Opisuję, co chcę osiągnąć, i po chwili już sprawdzam, czy to, co podpowiedział mi model, ma sens.

Doceniam to szczególnie wtedy, kiedy na tyle dobrze znam temat, że potrafię ocenić, co dostałem.

Czasem przydałby mi się drugi programista do przedyskutowania pomysłu. Innym razem mam już dość dobrze opisany kontrakt i chętnie zleciłbym komuś jego implementację. W obu sytuacjach mogę skorzystać z AI. Mogę też poprosić model o kilka wariantów architektury i porównać je z wymaganiami projektu albo zwyczajnie dać mu do napisania testy, migracje, adaptery, szkielet aplikacji czy dokumentację.

Kiedy znam temat, na pytaniu o to, jak coś zaimplementować, nie kończę. Pytam, co model przyjął za pewnik, za co ma odpowiadać każdy z proponowanych komponentów i co się stanie, jeżeli któreś z tych założeń okaże się błędne. Potrafię mu też powiedzieć, że to, co zaproponował, do tego konkretnego projektu się nie nadaje. Czegoś zabrakło, coś sobie założył, choć nie miał do tego podstaw. Czasami wystarczy się przyjrzeć, ile przy okazji pozmieniał w komponentach, których w ogóle nie miał ruszać, albo sprawdzić, co zostało z przyjętego przez nas podziału odpowiedzialności.

Jeżeli wiem, co chcę zrobić, z AI uporam się z tym znacznie szybciej.

Gorzej, jeżeli sam jeszcze nie bardzo wiem, jak działa system, w którym tę zmianę mam wprowadzić. Na jakiej podstawie uznam, że model dobrze zrozumiał, co ma zrobić, skoro nie potrafię prześledzić, którędy w tym systemie wędrują dane?

Zapytam go. Przy okazji poproszę, żeby sprawdził, czy się gdzieś nie pomylił. Dostanę odpowiedź, być może również poprawioną wersję kodu. Mogę jeszcze dopytać, czy teraz wszystko jest już w porządku, i dostać potwierdzenie.

No dobrze. Ile razy sprawdziłem kod?

Bo z tego, co sam przed chwilą napisałem, wynika jedynie, że kilka razy zapytałem o niego ten sam model. To dość osobliwe podejście do niezależnej weryfikacji. Owszem, dostałem też uzasadnienie, dlaczego akurat tak należało rozwiązać problem. Czytając je, mogę nawet dojść do wniosku, że na miejscu modelu zrobiłbym dokładnie to samo.

Tylko że chwilę wcześniej przyznałem, że sam nie bardzo wiem, jak to działa. Co takiego zdążyło się w międzyczasie zmienić, że teraz już potrafię ocenić, czy dobrze to sprawdził?

Być może po prostu się dowiedziałem. Piszę to zupełnie poważnie. Zdarza się, że dopiero kiedy model zwróci mi uwagę na coś, co wcześniej pominąłem, zaczynam rozumieć, w czym rzecz. Jestem w stanie prześledzić jego rozumowanie, sprawdzić, czy miał rację, i podjąć własną decyzję.

Ale równie dobrze mogłem po raz kolejny zaakceptować to, co mi podpowiedział. Gdybym poprosił o kilka rozwiązań i nie wiedział, na czym w tym projekcie najbardziej mi zależy, wybrałbym to, które model najładniej uzasadnił. Niewykluczone, że trafiłbym dobrze. Co z tego, skoro przy następnej okazji znowu byłbym zdany na to, jak przekonująco zabrzmi odpowiedź?

Gdyby ktoś zaglądał mi przez ramię, miałby kłopot z odróżnieniem jednej sytuacji od drugiej. Różnica wychodzi dopiero wtedy, kiedy trzeba przerwać rozmowę z modelem i wytłumaczyć mu, dlaczego się z nim nie zgadzam.

Sama wprawa w pisaniu poleceń tu nie wystarczy. Czasem więcej trzeba wiedzieć, żeby w ogóle zadać pytanie, niż żeby później na nie odpowiedzieć. Jak się przyjrzeć dobrze napisanemu promptowi, to często znajdziemy w nim całkiem zgrabną, skróconą specyfikację. Jest opis sytuacji, są ograniczenia i kryteria akceptacji. Skądś trzeba wiedzieć, co w tej specyfikacji uwzględnić.

Oczywiście napisanie promptu dla jednego modelu mogę zlecić drugiemu. Później do pracy zabiorą się agenci. Jeden przygotuje specyfikację, kolejny plan, dalej powstanie kod, testy i dokumentacja. Ten łańcuszek można dowolnie wydłużać.

Do którego miejsca w tym łańcuszku będę musiał się cofnąć, jeżeli po obejrzeniu gotowej aplikacji dojdę do wniosku, że zupełnie o co innego mi chodziło?

I kto, poza mną, miałby to zauważyć?

## Znikają bariery wejścia, ale nie znika próg odpowiedzialności

Bardzo mi się podoba, że ktoś bez przygotowania informatycznego może dziś sam napisać aplikację, do której jeszcze kilka lat temu musiałby zatrudnić programistę.

Ile dobrych pomysłów nigdy nie wyszło poza rozmowę o tym, ile kosztowałoby ich sprawdzenie? Komuś zabrakło pieniędzy, komuś czasu, ktoś inny doskonale wiedział, jak rozwiązać swój problem, ale nie potrafił napisać programu. Dzisiaj przynajmniej może spróbować.

Zanim zdążyłbym się zorientować, przy czym księgowy traci czas, on dawno miałby już pomysł, jak sobie tę pracę ułatwić. Analityk wie, co chce zrobić z danymi, pracownik sklepu zna swój magazyn, lekarz może na prototypie sprawdzić, jak najwygodniej uporządkować informacje. Właściciela małej firmy być może po raz pierwszy stać na sprawdzenie własnego pomysłu.

To zresztą nic nowego. Ile oprogramowania powstało przez lata w arkuszach kalkulacyjnych? Nikt się specjalnie nie zastanawiał, czy człowiek, który zautomatyzował sobie przygotowywanie raportu, zna całe techniczne zaplecze tego, z czego właśnie skorzystał. Podobnie było z kreatorami stron, gotowymi komponentami czy platformami no-code.

Mielibyśmy teraz pilnować, żeby do kodu nie dotknął się ktoś bez odpowiedniego tytułu? To byłoby absurdalne. Jako samouk kiepsko nadawałbym się zresztą do sprawdzania dyplomów.

Tyle że z AI można zajść znacznie dalej niż z arkuszem. Od własnego skryptu, formularza czy prostego katalogu produktów do prototypu aplikacji, na której chciałbym oprzeć swój biznes, droga potrafi być zaskakująco krótka.

Trudno więc poznać, kiedy skończył się prototyp. Jeszcze jakiś czas temu autor korzystał z niego sam, na własne potrzeby. Dzisiaj w tym samym programie firma prowadzi rozliczenia, przechowuje dane klientów i bez niego rano nie bardzo ma jak zacząć pracę. Użytkowników mogło mu przybyć niewielu. Zdarza się, że znacznie łatwiej rozwijać dużą aplikację, w której wiadomo, co do czego służy i kto za co odpowiada, niż takie małe, niewinne narzędzie.

W takiej sytuacji zadaję sobie jedno niewygodne pytanie. Kto poza mną odczuje skutki mojej pomyłki?

Pisząc skrypt do porządkowania własnych plików, mogę sobie pozwolić na sporą dowolność. Przy rozliczaniu cudzych pieniędzy, obsłudze sprzedaży czy przetwarzaniu danych klientów mam już znacznie mniej fantazji.

Jeśli ktoś dopatruje się w tym programistycznego snobizmu, to przypomnę, że w pierwszym przypadku pretensje mogę mieć co najwyżej do siebie. W pozostałych ktoś będzie je miał do mnie. Wolę zawczasu się zorientować, czy wiem wystarczająco dużo, żeby brać na siebie taką odpowiedzialność.

Równie absurdalne jak sprawdzanie tytułów wydaje mi się więc założenie, że skoro ktoś z pomocą modelu napisał aplikację, to od jutra można mu powierzyć zaprojektowanie i utrzymanie systemu produkcyjnego.

Od księgowego nie będę wymagał znajomości algorytmów, struktur danych i wewnętrznych mechanizmów frameworka. Wolę, żeby mi wytłumaczył, jak mają działać rozliczenia. Z jego wiedzą i z pomocą kogoś, kto zna się na technicznej stronie przedsięwzięcia, może powstać bardzo przydatny program.

Jeżeli jednak mam samodzielnie odpowiadać za system, od którego tak wiele zależy, muszę się najpierw dowiedzieć, z czym się ta odpowiedzialność wiąże, i nauczyć się tego, czego jeszcze nie umiem. Czy na studiach, w pracy, czy po godzinach nad własnym projektem, nie ma znaczenia.

## Największym problemem nie jest AI, ale iluzja kompetencji

Jest coś zdradliwego w korzystaniu z coraz lepszych narzędzi. Po pewnym czasie człowiek zaczyna sobie przypisywać część tego, co tak dobrze wychodzi narzędziu.

Dość dobrze rozumiem, w jaki sposób komuś, kto do tej pory nie programował, udało się wytłumaczyć modelowi, czego potrzebuje, i z jego pomocą uruchomić pierwszą aplikację. Umknął mi natomiast moment, w którym przy tej okazji zdążył się jeszcze nauczyć projektowania baz danych, skalowania systemów rozproszonych i bezpieczeństwa aplikacji. Bo z pewności, z jaką czasem zabiera głos w tych sprawach, wynikałoby, że zdążył.

Nie piszę tego z wyższością. Sam łatwo przeceniłbym swoją znajomość infrastruktury, gdyby model przygotował mi konfigurację klastra Kubernetes i wszystko od razu ruszyło.

W naszej branży efekt potrafi wyglądać wyjątkowo przekonująco. Uruchamiam aplikację, wypełniam formularz, zapisuję dane. Po odświeżeniu strony widzę dokładnie to, co przed chwilą wpisałem. Mam już wszystko, czego potrzebuję, żeby nagrać demonstrację, zrobić kilka zrzutów ekranu i pochwalić się nowym projektem.

Spróbujcie teraz na tym nagraniu znaleźć początek i koniec transakcji. Albo ustalić, jakie ograniczenia narzuciłem sobie, projektując bazę, i od czego zależy powodzenie integracji. Ile razy następny programista będzie wracał do tego formularza, kiedy dojdzie nowy typ użytkownika, w firmie zmieni się sposób pracy i trzeba będzie ustalić, które moduły mają z tym coś wspólnego?

Z tego nagrania wiem, że autorowi udało się uruchomić aplikację i zapisać dane z formularza. O tym, jak dobrze zna się na inżynierii oprogramowania, nadal wiem bardzo niewiele. A gdybym na nagraniu pokazał własną aplikację, wiedzielibyście o mnie dokładnie tyle samo.

Kiedyś można było polec już na składni języka, obsłudze narzędzi czy próbie uruchomienia projektu w obcym środowisku. Dzisiaj sporą część tych kłopotów bierze na siebie model, więc przy pierwszym uruchomieniu aplikacji coraz trudniej odróżnić amatora od profesjonalisty.

AI jest przy tym znacznie bardziej przekonująca niż wcześniejsze narzędzia, bo z modelem mogę porozmawiać. Dopytać, dlaczego proponuje akurat takie rozwiązanie, poprosić, żeby je uzasadnił, i dostać odpowiedź, która brzmi tak, jakby udzielił mi jej specjalista w tej dziedzinie.

W którymś momencie może mi się wydawać, że skoro tak dobrze mi się z nim o tym rozmawia, to ja też się już na tym znam.

Przecież potrafię komuś wytłumaczyć, dlaczego wybrałem taki model danych. W rozmowie o architekturze systemów rozproszonych swobodnie posługuję się pojęciami, które jeszcze niedawno sam musiałem sobie wyjaśnić z pomocą AI. Pamiętam argumenty, jakie mnie przekonały, i potrafię je powtórzyć. Mogę to wszystko mówić w najlepszej wierze.

Tylko skąd mam wiedzieć, ile mi jeszcze umknęło?

Póki rozmawiamy o przykładzie, który wspólnie z modelem przeanalizowałem, idzie mi całkiem dobrze. A gdyby tak zmienić jedno z założeń? Czy nadal wybrałbym ten sam model danych? Co po zmianie kontraktu przestanie działać w aplikacji, którą ktoś napisał kilka lat temu? Jak się zabiorę za szukanie przyczyny błędu, jeżeli w wymaganiach nikt nawet nie wspomniał o takim przypadku?

Piszę o sobie, bo każdy z nas kiedyś po raz pierwszy usłyszał o rzeczach, które dzisiaj wydają mu się oczywiste.

Z tym, że czegoś nie wiem, mogę sobie poradzić. Znacznie gorzej, jeżeli nawet nie przyjdzie mi do głowy, że mam się jeszcze czego uczyć, bo przecież model już mi wszystko wyjaśnił.

## Doświadczenie to nie liczba napisanych linijek

Gdyby doświadczenie mierzyć liczbą napisanych linijek, to od czasu pojawienia się AI mielibyśmy niezły kłopot z liczeniem.

Można napisać miliony linijek kodu, latami poruszając się po tym samym fragmencie aplikacji. Całkiem dobrze znać framework, a przy tym nigdy nie zaglądać do mechanizmów, na których opiera się jego działanie. Dostawać gotowe wymagania, realizować je i ani razu nie uczestniczyć w ustalaniu, co ma się dziać na styku kilku systemów. Nazwa stanowiska w CV też niewiele mi powie.

A ktoś inny przez kilka lat projektował systemy i później sam utrzymywał je na produkcji. Mógł się tego nauczyć sam, przy okazji kilkudziesięciu projektów i kilkuset własnych błędów.

Dostając wymaganie, z którego wynika, co ma się wyświetlić użytkownikowi, taki człowiek zacznie od ustalenia, co wcześniej musi się udać, żeby w ogóle wolno było mu to pokazać.

Wie chociażby, że poza kodem odziedziczył po poprzednim zespole całkiem sporo zobowiązań. Ze starszych wersji aplikacji nadal ktoś korzysta. Ktoś po drugiej stronie API zdążył już uzależnić działanie swojej usługi od tego, co mu od kilku lat w odpowiedzi wysyłamy.

I nagle przy pozornie prostej zmianie jest o co pytać.

Jest jeszcze ta mniej przyjemna część zdobywania doświadczenia. Człowiek podejmuje decyzję, a po jakimś czasie sam musi dojść do tego, dlaczego rozwiązanie, które zaproponował, zawiodło. Przy okazji dowiaduje się, w którym miejscu się pomylił i co zbyt pochopnie uznał za oczywiste.

Tę część doświadczenia szczególnie sobie cenię. Gdybym miał się czegoś dowiedzieć o czyimś doświadczeniu, zapytałbym, z którym z własnych błędów miał później najwięcej pracy. I czy w ogóle miał okazję się dowiedzieć, co wynikło z decyzji, którą kiedyś podjął.

Z AI do wielu rzeczy dojdzie szybciej. Na skutki części swoich decyzji i tak sobie poczeka.

Daleki jestem od idealizowania programistów z wieloletnim stażem. Seniorzy też popełniają błędy. Za którymś razem, kiedy trafiam na podobny problem, coś mi już jednak w tym pierwszym, dość oczywistym rozwiązaniu nie pasuje. Wiem, o co dopytać, zanim się za nie zabiorę. Czasami przy okazji okazuje się, że mamy do rozwiązania zupełnie inny problem.

Właśnie taki programista może szczególnie dużo zyskać, korzystając z AI. Pamięć do szczegółów składni przyda mu się rzadziej. Napisanie sporej części integracji może zlecić modelowi, a samemu przyjrzeć się temu, co go w niej od początku niepokoiło.

Komuś, kto się z tym nigdy nie zetknął, może nawet nie przyjść do głowy, że akurat o to warto zapytać.

Dlatego nie przekonuje mnie żadna z dwóch skrajności. Z jednej strony dowiaduję się, że wiedza techniczna przestała mi być potrzebna, z drugiej, że dla udowodnienia kompetencji najlepiej byłoby, gdybym nadal wszystko pisał ręcznie. Gdyby ktoś policzył, jaki procent kodu każdy z nas wpisał do edytora osobiście, najlepszy programista w zespole mógłby przegrać z juniorem. W czasie, kiedy junior pisał kod, jego starszy kolega ustalał z resztą zespołu, jak podzielić odpowiedzialność między moduły, uzgadniał kontrakty i sprawdzał, czym ryzykujemy, wprowadzając zmianę. Później jeszcze zajrzał do tego, co napisali pozostali, łącznie z agentami AI.

Którą z tych czynności miałby sobie darować, żeby poprawić wynik? I przy której właściwie przestał być programistą?

## Systemy mają przyszłość, a kod ma historię

Niepokoi mnie, jak rzadko przy okazji dyskusji o generowaniu kodu rozmawiamy o tym, kto i jak będzie ten kod później utrzymywał.

Na prezentacji z reguły mamy ten komfort, że zaczynamy od zera. W pracy znacznie częściej zaczynam w miejscu, w którym ktoś inny skończył. A od tego czasu zdążyły się zmienić przepisy, infrastruktura, sposób pracy w firmie, czasami nawet pomysł na to, na czym firma ma zarabiać.

System, który dzisiaj obsługuje jeden proces, za rok może obsługiwać pięć. Z wewnętrznego narzędzia z czasem mogą korzystać tysiące klientów. A od drobnej integracji, której początkowo nikt nie poświęcał specjalnej uwagi, może zależeć wymiana danych między kilkoma firmami.

Niewiele z tego wiemy, kiedy podejmujemy pierwsze decyzje dotyczące projektu.

Zdarza się, że od początku wiem, że to, co właśnie piszę, za jakiś czas trzeba będzie zmienić. Firma potrzebuje czegoś na tyle pilnie, że decydujemy się na prostsze, tymczasowe rozwiązanie i godzimy się z jego ograniczeniami. Nie ma w tym nic złego, o ile wiem, do czego się w ten sposób zobowiązuję. Jak długo mogę sobie pozwolić na taki kompromis i w którym momencie zacznie mi on przeszkadzać w rozwijaniu produktu?

Za napisanie kodu płacę raz. Za to, że ten kod mam w systemie, mogę płacić jeszcze przez lata.

To dlatego w dojrzałych projektach tak wiele uwagi poświęca się kontraktom, odpowiedzialnościom modułów, migracjom, kompatybilności, wersjonowaniu i dokumentowaniu decyzji. Zamiłowanie inżynierów do pisania dokumentacji ma z tym niewiele wspólnego. Jeżeli mam zmienić coś, z czego korzysta inny zespół, muszę wiedzieć, co mu kiedyś obiecaliśmy i co się u niego stanie, jeżeli tej obietnicy nie dotrzymamy.

Łatwo policzyć, ile czasu zaoszczędziłem, skoro to, na co jeszcze niedawno potrzebowałem kilku godzin, mam gotowe w kilka minut. Znacznie trudniej policzyć koszt decyzji, której konsekwencje pojawią się po roku.

Na pierwszej prezentacji aplikacji nie dowiem się, co autor uznał za oczywiste przy projektowaniu bazy danych. Nie wiem, czy dobrze zrozumiał kontrakt zewnętrznego systemu. Mogę nawet nie zauważyć, jak bardzo uprościł proces, który obsługują użytkownicy.

Najwięcej dowiem się przy pierwszej drobnej poprawce.

Drobnej, bo tak mi się przynajmniej wydawało, dopóki nie zacząłem sprawdzać, w ilu miejscach trzeba ją wprowadzić. Po drodze okazuje się, że jeden komponent korzysta ze szczegółów implementacji drugiego, a na pytanie o źródło prawdy dostaję kilka różnych odpowiedzi. Nadal nie wiem, który moduł odpowiada za te dane. O tym, czy zachowanie, które właśnie zamierzam poprawić, ktoś kiedyś celowo zaprojektował, mogę już tylko zgadywać.

Do zrobienia takiego bałaganu nigdy nie potrzebowaliśmy modeli językowych. Sami radziliśmy sobie z tym całkiem dobrze.

Z AI możemy w tym samym czasie wprowadzić znacznie więcej zmian. Jeżeli panujemy nad tym, co trafia do projektu, rzeczywiście szybciej go rozwijamy. Jeżeli już wcześniej mieliśmy z tym kłopot, to teraz znacznie szybciej przybędzie nam decyzji, których za jakiś czas nikt nie będzie potrafił wyjaśnić. Łatwiej będzie dopisać do aplikacji kolejną rzecz niż komukolwiek wytłumaczyć, jak ona właściwie działa.

AI może pomóc tę wiedzę zachować. Może analizować istniejące repozytorium, przygotowywać dokumentację, aktualizować kontrakty i wskazywać miejsca zależne od konkretnej zmiany. Ktoś musi jednak wiedzieć, co jest ważne i co powinno zostać zachowane.

Dlatego dziwi mnie, kiedy dyskusja o opłacalności korzystania z AI kończy się na pytaniu, ile godzin zaoszczędziliśmy na implementacji. Za każdą kolejną zmianę, integrację czy migrację też ktoś zapłaci. Do tego dochodzi utrzymanie, wdrożenia, awarie, szkolenia i przekazywanie systemu kolejnym osobom. Ile kosztuje firmę to, że o jakimś fragmencie aplikacji wszystko wie tylko jeden człowiek? Albo to, że decyzję podjęliśmy, nie bardzo rozumiejąc, czego dotyczyła?

Te koszty też trzeba uwzględnić, kiedy decydujemy, jak dalej rozwijać oprogramowanie.

## Odpowiedzialności nie da się wydelegować do modelu

Przy okazji liczenia zaoszczędzonych godzin umyka nam jeszcze jedna kwestia. Kto za to wszystko odpowiada?

Łatwo mi przychodzi pisanie o modelu tak, jakbym miał w zespole jeszcze jednego programistę, architekta czy administratora. W końcu mogę mu zlecić pracę, przedyskutować z nim kilka pomysłów, poprosić, żeby coś dla mnie przeanalizował.

Przy awarii też skorzystam z jego pomocy. Tyle że jeżeli dojdziemy wspólnie do wniosku, że trzeba wycofać wdrożoną zmianę, z całego tego naszego zespołu przed klientem czy zarządem będę się tłumaczył sam. Również z tego, dlaczego wcześniej tak kiepsko oszacowałem ryzyko.

Nie ma przy tym znaczenia, czy napisałem ten kod osobiście, wygenerowałem go w całości, czy posłużyłem się modelem przy kilku funkcjach. Jeżeli akceptuję wygenerowany kod, decyzja o włączeniu go do projektu jest moja. To my w firmie uznaliśmy, że tę wersję możemy już oddać w ręce ludzi, którzy będą na niej pracowali.

Kiedy ktoś zapyta, co zrobiliśmy z danymi klientów, w jaki sposób rozliczyliśmy ich pieniądze albo dlaczego przestała działać część infrastruktury, za której utrzymanie nam płaci, będzie oczekiwał konkretnego wyjaśnienia.

Wyobrażam sobie jego minę, gdyby usłyszał, że „tak wygenerowało AI”.

Spotkałem się z opinią, że skoro programista opisał, co chce osiągnąć, a całą implementację wygenerował model, to o autorstwie w tradycyjnym rozumieniu trudno w ogóle mówić. To ciekawa dyskusja, ale mnie interesuje odpowiedzialność za produkt. Kiedy zaglądam do repozytorium i próbuję się dowiedzieć, skąd się w nim wziął konkretny fragment kodu, to, czy ktoś go wpisał ręcznie, wygenerował, czy jeszcze później kazał agentowi przerobić, interesuje mnie najmniej.

Chcę porozmawiać z człowiekiem, który uznał, że ten fragment powinien się tam znaleźć. Co miał robić i z czego wynikało takie wymaganie? Dlaczego zdecydowaliśmy się właśnie tak połączyć go z resztą aplikacji? Kto sprawdził, jak się zachowuje po tej zmianie cały system? Na jakiej podstawie uznaliśmy, że możemy go wdrożyć?

Gorzej, jeżeli po tych wszystkich rozmowach wrócę z informacją, którego modelu użyto.

Nie oczekuję, że ktoś będzie zaglądał agentom przez ramię za każdym razem, kiedy jeden skończy pracę i przekaże ją następnemu. Gdybym miał osobiście dopilnować każdej z tych czynności, zacząłbym się zastanawiać, po co je automatyzuję.

Muszę natomiast wiedzieć, w którym miejscu ktoś uprawniony do podjęcia decyzji uznał, że wynik można zaakceptować. I co mu dało tę pewność.

W małym projekcie to mogę być ja. Sam ustalam, jak aplikacja ma działać, sprawdzam, czy działa, a po wdrożeniu sam się nią zajmuję. Przy większym systemie z każdym z tych pytań mogę trafić do innego człowieka.

Bylebym tylko miał do kogo trafić.

## Dobrze używana AI nie zastępuje inżyniera. Daje mu większy zasięg

Do tej pory pisałem głównie o tym, co się nie zmieniło. Tymczasem gdyby ktoś mnie zapytał o najważniejsze zmiany w programowaniu w ciągu ostatnich kilkudziesięciu lat, AI wymieniłbym jako jedną z pierwszych.

Już dziś z pracą, do której jeszcze niedawno trzeba by zaangażować kilka osób, potrafi sobie poradzić jeden programista. Prototyp mogę mieć po kilku godzinach. Na integrację wystarczy mi czasem jeden dzień.

Najbardziej podoba mi się, że taki prototyp mogę wyrzucić. Jeżeli mam kilka pomysłów na rozwiązanie problemu, sprawdzenie każdego z nich kosztuje mnie na tyle mało czasu, że mogę sobie wreszcie pozwolić na eksperymenty, które wcześniej bym sobie darował.

Trudno mi sobie wyobrazić, żebyśmy za chwilę o tym zapomnieli i wrócili do poprzedniego sposobu pracy.

Zastanawiam się za to, kto zdąży przejrzeć kod, który w tym czasie powstanie. Już choćby przy przeglądach kodu trzeba będzie inaczej podzielić się pracą. Za tym pójdą zmiany w organizacji projektów, w obowiązkach poszczególnych osób, zapewne też w tym, jak uczymy programowania.

Najmniej mnie przy tym przekonuje pomysł, żeby wszystkich inżynierów zastąpić ludźmi, którzy nauczyli się obsługiwać model. Znacznie bardziej ciekawi mnie, co z takim narzędziem potrafi zrobić ktoś, kto zna się na inżynierii oprogramowania.

Programista może wreszcie wypróbować kilka własnych pomysłów, architekt porównać warianty projektu, zanim zdecyduje się na jeden z nich. Analitykowi model pomoże przygotować specyfikację i scenariusze testowe, testerowi podpowie, jakie przypadki brzegowe warto sprawdzić. Przy pracy nad infrastrukturą przyda się choćby do analizy konfiguracji i pisania narzędzi, które automatyzują powtarzalne czynności w pracy zespołu DevOps.

W miarę jak przybywa komponentów, coraz bardziej interesuje mnie, co je ze sobą łączy. Wygenerowanie następnego bardzo ułatwia mi pracę, o ile jeszcze wiem, gdzie jest jego miejsce w całym systemie. Żeby to ustalić, przydaje mi się zarówno znajomość architektury, jak i wiedza o tym, czym zajmuje się firma. A czasami najbardziej przydaje się to, czego dowiedziałem się o aplikacji, kiedy przyszło mi ją utrzymywać na produkcji.

Mnie w tym wszystkim najbardziej interesują problemy, które do tej pory trzeba było odłożyć na później, bo zwyczajnie nie było kiedy się nimi zająć. Po całym dniu pracy seniora z AI pytam więc, ile pomysłów zdążył sprawdzić, co z tego przydało się użytkownikom i czy wreszcie miał czas zająć się tym, do czego potrzebne było jego doświadczenie.

## Junior developer nadal musi się czegoś nauczyć

Jedna rzecz nie daje mi przy tym spokoju. Skąd za kilka lat weźmiemy tych doświadczonych programistów, którym tak chętnie powierzylibyśmy dzisiaj sprawdzanie kodu wygenerowanego przez AI?

Przecież sporą część zadań, od których jeszcze do niedawna zaczynał pracę junior, możemy już zlecić modelowi. Rozumiem, dlaczego ktoś, kto ma tę pracę do wykonania, z tej możliwości skorzysta.

Z drugiej strony, ile o doświadczeniu początkującego programisty dowiem się z samej liczby zadań, które zniknęły z backlogu? Znacznie więcej powie mi to, czy potrafi już sam dojść do przyczyny błędu, czy wie, co w systemie od czego zależy i za jaką część tego systemu może już sam odpowiadać.

I tu mam z AI pewien problem. Z jej pomocą można się sporo nauczyć, ale równie dobrze można sobie oszczędzić akurat tę część pracy, przy której najwięcej byśmy się nauczyli.

Za każdym razem, kiedy program zachowuje się inaczej, niż się spodziewam, opisuję modelowi, co poszło nie tak, i proszę o poprawkę. Za którymś razem program zaczyna działać. Coraz sprawniej tłumaczę modelowi, czego chcę, choć nadal mogę nie mieć pojęcia, dlaczego pierwsza wersja nie działała. A jeżeli od początku błędnie coś założyłem, skąd będę wiedział, że przy następnej okazji popełniam dokładnie ten sam błąd?

Cała różnica może się sprowadzać do tego, o co poproszę model, kiedy po raz pierwszy coś mi nie wyjdzie.

Mógłbym przecież, zanim poproszę o poprawkę, spróbować samemu dojść do tego, dlaczego mój kod zachowuje się inaczej, niż się spodziewam. Poprosić o wyjaśnienie tego, czego nie rozumiem, napisać własną wersję i dopiero wtedy porównać ją z tym, co zaproponował model.

Skoro już mam z kim podyskutować, mogę też zapytać, gdzie w moim rozumowaniu jest błąd, co przemawia przeciwko mojej propozycji i jak jeszcze można się do tego zabrać. Jako samouk pewnie nieraz żałowałbym, że wcześniej nie miałem kogo w ten sposób zamęczać pytaniami.

Tylko po przeczytaniu odpowiedzi trzeba jeszcze wrócić do własnego kodu. Dopiero tam się przekonam, czy rzeczywiście zrozumiałem, co zrobiłem źle.

Od samego przeklejania kolejnych wersji do repozytorium nabiorę co najwyżej wprawy w przeklejaniu.

Nie wiem jeszcze, jak sami zamierzamy uczyć programowania, skoro z góry wiadomo, że uczeń będzie miał pod ręką AI. Nadal zależałoby mi na tym, żeby poznał podstawy. Za to po oddaniu zadania znacznie chętniej zajrzałbym z nim do wersji, która mu nie działała. Dowiedziałbym się chociaż, jak doszedł do rozwiązania i co zrobił, żeby je sprawdzić.

Za kilka lat, kiedy przyjdzie mi z nim pracować, nawet nie zapytam, ile czasu zajmuje mu napisanie pojedynczej funkcji. Będę chciał wiedzieć, czy z pomocą dostępnych narzędzi poradzi sobie z problemem, który mu powierzę.

## Nie potrzebujemy powrotu do czasów, w których programista był kapłanem

Zdaję sobie sprawę, że po tym wszystkim, co napisałem, dość łatwo przypisać mi tęsknotę za czasami, kiedy programista miał w firmie ostatnie słowo.

Przez lata sami dbaliśmy o to, żeby programowanie uchodziło za zajęcie dla wtajemniczonych. Zdarzało nam się tłumaczyć dość proste rzeczy w taki sposób, że po rozmowie człowiek mógł mieć jeszcze wątpliwości, jak to działa, ale już żadnych co do tego, z jak wybitnym specjalistą miał do czynienia.

Ile przy okazji udało nam się utrącić całkiem sensownych pomysłów, bo nijak nie pasowały do naszej ulubionej architektury? A ile razy tak nas pochłonęło poprawianie wewnętrznej konstrukcji aplikacji, że zapomnieliśmy zapytać, jak się z niej korzysta?

Pod tym względem odrobina konkurencji ze strony AI dobrze nam zrobi.

Ktoś, kto do tej pory musiał nas przekonywać, żebyśmy w ogóle zechcieli przyjrzeć się jego pomysłowi, może się dziś sam nauczyć podstaw, trochę poeksperymentować i przyjść do nas z działającym prototypem. O ile po drodze nie dojdzie do wniosku, że z tym akurat poradził sobie bez nas.

Być może przy okazji częściej będziemy musieli sobie odpowiedzieć na pytanie, co właściwie użytkownik będzie miał z tego, co tak pieczołowicie projektujemy.

Za przywilejem decydowania, komu wolno pisać programy, nie tęsknię. Nie widzę też powodu, żeby z każdego projektu robić akademickie ćwiczenie z inżynierii oprogramowania. Oprogramowanie ma rozwiązywać problemy użytkowników, a ambicje twórców są tu sprawą drugorzędną.

Obawiam się tylko, że z jednej skrajności łatwo popaść w drugą.

Jeśli przesadzaliśmy z komplikowaniem aplikacji, to może teraz w ogóle ich nie projektujmy? Skoro nadużywaliśmy wzorców, po co wiedzieć, do czego służą? A że my, programiści, potrafiliśmy nadużywać swojej pozycji, to teraz każdy, kto ma dostęp do modelu, może z marszu przejąć naszą odpowiedzialność. Nie składa mi się to.

Nie potrzebujemy kultu inżynierów.

Potrzebujemy inżynierii.

## Przyszłość programowania będzie należała do ludzi, którzy rozumieją systemy

Znacznie bardziej niż to, czy za kilka lat będziemy jeszcze potrzebowali programistów, ciekawi mnie, czym ci programiści będą się zajmowali.

Spodziewam się, że coraz większą część naszej pracy zajmie ustalanie, co i jak zbudować, jak połączyć to z resztą systemu i jak sprawdzić, czy całość działa zgodnie z oczekiwaniami. A im bardziej złożony będzie system, tym trudniej będzie nam nad nim zapanować.

Nadal przyda mi się znajomość języka, w którym powstała aplikacja, i frameworka, z którego korzysta. Kiedy przyjdzie mi ustalić, dlaczego działa inaczej, niż się spodziewałem, dobrze będzie wiedzieć, co się dzieje w bazie danych, w sieci, w systemie operacyjnym i w pozostałej części infrastruktury. Zwłaszcza jeżeli to ja mam zdecydować, co z tym fantem zrobić.

Znacznie mniej pewien jestem tego, ile z tej pracy będę wykonywał osobiście.

Jeżeli dziś zlecam modelowi czynność, na którą sam musiałbym poświęcić część dnia, to dlaczego za jakiś czas miałbym mu nie zlecić całego zadania? Zapewne w jednym projekcie będzie też pracowało kilku agentów, którzy coraz rzadziej będą potrzebowali naszej pomocy.

Z mojego punktu widzenia dość wygodna perspektywa.

Dopóki nie przyjdzie mi ustalić, na co właściwie każdemu z tych agentów pozwolić.

Które zmiany może zatwierdzić sam? Przy których wymagam, żeby ktoś jeszcze je przejrzał? Kto połączy efekty pracy kilku agentów i sprawdzi, czy całość spełnia wymagania? A kiedy za jakiś czas wrócimy do projektu, po czym poznamy, co się zmieniło i dlaczego ktoś się na tę zmianę zgodził?

To dobrze znane pytania z zakresu inżynierii oprogramowania.

Tyle że kiedy kolejne zmiany pojawiają się w repozytorium szybciej, mniej mamy czasu na szukanie odpowiedzi. Tym bardziej trzeba je znać zawczasu.

Sądzę więc, że mówiąc o znajomości AI, bardzo szybko przestaniemy mieć na myśli samą umiejętność obsługi konkretnego narzędzia. Trzeba będzie wiedzieć, jak z niego korzystać, kiedy poza mną nad projektem pracuje cały zespół, a firma ma swoje zasady wprowadzania zmian.

Ktoś przecież musi umieć opisać zadanie, wyznaczyć granice zmian, ustalić kontrakty i sprawdzić rezultat.

Trzeba też będzie umieć powiedzieć modelowi, żeby zostawił dany fragment w spokoju, bo jego propozycja narusza jedno z założeń architektonicznych.

Albo że na razie nie potrzebujemy tego wzorca, bo przy tym, co aplikacja ma dziś robić, dokładanie kolejnej abstrakcji zwyczajnie się nie opłaca.

Albo że owszem, w ten sposób spełnimy wymaganie, tyle że musielibyśmy zmienić sposób przetwarzania danych, a na to akurat nie możemy sobie pozwolić.

Gdybym te same uwagi zgłosił koledze w trakcie przeglądu kodu, czy komukolwiek przyszłoby do głowy, że właśnie bronię jakiegoś dogmatu?

## Pytanie, które powinniśmy sobie zadawać

Zastanawiam się czasem, co miałbym odpowiedzieć na pytanie, czy AI zastąpi programistów, gdyby wolno mi było odpowiedzieć tylko „tak” albo „nie”.

Jeżeli pytający ma na myśli część czynności, za które do tej pory płacił programiście, to trochę się z tym pytaniem spóźnił. Część już wykonuje model. Przy innych ten sam programista z pomocą AI potrafi dziś zrobić znacznie więcej. Inaczej będziemy się więc dzielili pracą i innych umiejętności będziemy w zespole potrzebowali.

Po takiej odpowiedzi nadal nie wiedziałby, czy ma mnie zatrudnić.

Na jego miejscu spróbowałbym się przede wszystkim dowiedzieć, czy człowiek, którego zamierzam zatrudnić, rozumie, co właśnie z pomocą modelu zbudował.

Poprosiłbym o prześledzenie drogi, jaką dane przebywają w aplikacji, i o wyjaśnienie, skąd się wziął pomysł, żeby je w ten sposób przechowywać. Poprosiłbym też o fragment, w którym model źle zrozumiał wymaganie. Po czym programista to poznał? Jak sprawdził poprawkę? Co jeszcze zostało mu do sprawdzenia przed wdrożeniem i od czego zacznie, jeżeli na produkcji aplikacja zachowa się w sposób, którego obaj nie przewidzieliśmy?

Mógłbym go też zapytać, dlaczego zrezygnował ze wzorca, który mnie na pierwszy rzut oka wydawał się tu całkiem przydatny. Być może po tej rozmowie sam zacznę się zastanawiać, po co chciałem mu skomplikować dość proste rozwiązanie. A może usłyszę, że jeszcze nie wie i musi to sprawdzić. Bardzo sobie cenię taką odpowiedź, szczególnie u ludzi, którzy później rzeczywiście sprawdzają.

Czy akurat w tym fragmencie kodu pomógł mu Claude, Codex albo Gemini, czy też napisał go sam, ma dla mnie drugorzędne znaczenie.

Gdyby ktoś oczekiwał ode mnie znajomości wszystkich wzorców projektowych i każdej technologii, z którą przyjdzie mi pracować, miałbym spory problem. On ze mną też, gdybym w każdym jego projekcie upierał się przy architekturze heksagonalnej, DDD, CQRS i mikroserwisach.

Oczekiwanie, że potrafię sam przeanalizować problem, dowiedzieć się tego, czego jeszcze nie wiem, i uzasadnić podjęte decyzje, wydaje mi się za to całkiem rozsądne.

Zdarza się przecież, że człowiek doskonale rozumie problem, z którym próbuje sobie poradzić, a dopiero później dowiaduje się, że rozwiązanie ma swoją nazwę i od lat figuruje w katalogu wzorców. Z nieznaną technologią też można się zapoznać, zajrzeć do dokumentacji i sprawdzić jej ograniczenia. Podobnie mogę zlecić modelowi napisanie większości kodu i doskonale wiedzieć, jak działa każda istotna część aplikacji.

Mogę też w tym samym czasie wygenerować całą aplikację i mieć spory kłopot z wyjaśnieniem choćby jednej istotnej decyzji, którą po drodze zaakceptowałem.

Na demonstracji jedno od drugiego trudno odróżnić. Człowiekowi, który zamierza z tego programu korzystać, muszę jednak umieć wyjaśnić, na jakiej podstawie uważam, że może na nim polegać.

Nie jestem przeciwnikiem AI w programowaniu. Korzystam z niej i każdemu bym to doradzał. Sprzeciwiam się jedynie przekonaniu, że skoro każdy może dziś wygenerować kod, to każdy potrafi zaprojektować system.

Być może właśnie przestajemy pytać, kto napisał kod.

I zaczynamy pytać, kto rozumie to, co zostało zbudowane.
