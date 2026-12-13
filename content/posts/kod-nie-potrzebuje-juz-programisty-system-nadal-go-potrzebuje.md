---
date: 2026-12-13T17:26:34+01:00
description: O sztucznej inteligencji, inżynierii oprogramowania i pewnym nieporozumieniu, które zaczyna być coraz bardziej widoczne w branży IT.
draft: false
pgp_key_fingerprint: 9670 B378 988E 18A5 B30E 75D7 5CDE 946A 4160 C229
pgp_signature: |
  -----BEGIN PGP SIGNATURE-----

  iQJoBAABCABSFiEElnCzeJiOGKWzDnXXXN6UakFgwikFAmseyZsbFIAAAAAABAAO
  bWFudTIsMi41KzEuMTIsMCwzGBxkb21pbmlrQGxhYnVkemluc2tpLmNvbQAKCRBc
  3pRqQWDCKcLPD/9R28yuMv70laaBv0Gq2Jbzpex7aJkEAKQYaxLfwgFl/86itjJ1
  csrqdKhMkaLJ1lSnVuTeJZPpy9zCFKAUcx1s1qnNcQVWxdRz3zFEYV2uO6QFmkAx
  SXPE02sTKFrV81Vq4MCUv4SwmO+tYSXZXsurDquWUQadAvl+F2fwNTyNe2sP+IB0
  0sJ2GeNNobpkNB70jUP5OGMGm1a/ogT0Af2JUOxVPq9Je1yBSJQ193JzvggrOfJO
  mKB9nuUYDjd1GZxj5enQwjaUQ46I8TVGlKpIXdvvMEyws2K51DhH5MRjrFCmDInV
  V+FG9XHfuWs4t+z00KnBpkSsEJ99nUwZTwI0TzsPkIKC+8PuWDgrDiIY/UBzb4Mf
  5rHbSL+T9/tX8c6l+vcgAL2iGelrI0TYrEyUwpiMPzaVFa22TGRLCB8LwhaRvAFx
  uCOPgsRm68Ae4pL8HUoAPw7ioo97J8OFPmf26sCanNPovy5l0rBnAahp1qedKfgz
  i0g0hVFtz5fz0T1DOp3OVKbKfOk1QP1w9WjinoCr1xrPSxfjPQ/3ibgDr6ip6fQj
  VK2qNxPkCrvU/3fmlKhM5Ogau+4z22PHU5piKby0G/5SD8wSK6+qX33BRfUb4ILE
  fDGcxsz+R7iquK2aND/Nlhf9dPtFcToqpbQJoayp5JMc0rUMtVOMNiSzpg==
  =7orW
  -----END PGP SIGNATURE-----
tags:
  - AI
  - programowanie
  - architektura
title: Kod nie potrzebuje już programisty. System nadal go potrzebuje.
toc: true
---

Jest coś interesującego w sposobie, w jaki część branży IT zaczęła opowiadać o rewolucji sztucznej inteligencji. Jeszcze niedawno programowanie było przedstawiane jako dziedzina wymagająca specjalistycznej wiedzy, wieloletniego doświadczenia, znajomości architektury systemów, algorytmów, języków programowania i całego zestawu zasad, które miały pomagać tworzyć oprogramowanie. Dzisiaj wystarczy zobaczyć kilka demonstracji modelu językowego, żeby usłyszeć, że większość tych kompetencji przestała mieć znaczenie. W końcu model potrafi napisać aplikację, stworzyć API, zaprojektować bazę danych, przygotować interfejs, skonfigurować kontenery, a nawet wygenerować dokumentację.

Wystarczy opisać mu problem. Resztę zrobi sam.

W tej narracji pojawia się jednak pewien zasadniczy błąd. Mieszamy umiejętność wytworzenia kodu z umiejętnością projektowania, rozwijania i utrzymywania oprogramowania. Traktujemy możliwość wygenerowania rozwiązania tak, jakby była równoznaczna z posiadaniem kompetencji potrzebnych do jego zrozumienia. Utożsamiamy dostęp do narzędzia z wiedzą pozwalającą odpowiedzialnie się nim posługiwać.

To mniej więcej tak, jakbyśmy uznali, że skoro współczesna obrabiarka CNC potrafi wyprodukować skomplikowany element metalowy na podstawie projektu, to przestaliśmy potrzebować inżynierów mechaników, technologów, konstruktorów i ludzi rozumiejących proces produkcyjny. Operator maszyny może oczywiście wykonać wiele rzeczy, które kiedyś wymagały specjalistycznych umiejętności. Nie oznacza to jednak, że automatycznie potrafi zaprojektować urządzenie, określić jego wymagania, przewidzieć sposób eksploatacji i wziąć odpowiedzialność za to, że będzie działało zgodnie z przeznaczeniem.

W oprogramowaniu jest dokładnie ten sam problem. Tylko znacznie łatwiej go przeoczyć, bo rezultat pracy nie ma postaci fizycznego przedmiotu. Kod można wygenerować w kilka sekund, skopiować, uruchomić i pokazać na ekranie. Wrażenie postępu jest natychmiastowe. Konsekwencje decyzji architektonicznych, organizacyjnych i technicznych mogą natomiast ujawnić się dopiero po miesiącach.

I właśnie o tym powinniśmy rozmawiać, kiedy mówimy o sztucznej inteligencji w programowaniu. Nie o tym, czy AI potrafi napisać funkcję, której człowiek potrzebowałby pół godziny. Potrafi. Nie o tym, czy potrafi wygenerować kilkanaście plików, przygotować endpointy, skonfigurować ORM czy stworzyć panel administracyjny. Potrafi również. Prawdziwe pytanie brzmi: kto rozumie to, co powstało, kto podejmuje decyzje, kto przewiduje ich następstwa i kto odpowiada za system, kiedy przestaje on zachowywać się zgodnie z oczekiwaniami?

Bo kod może powstać bez udziału człowieka. Odpowiedzialność za oprogramowanie nie znika jednak razem z udziałem człowieka w jego pisaniu.

## Koniec religii nie oznacza końca inżynierii

Zacznę od rzeczy, z którą akurat trudno mi polemizować. Owszem, z niektórych zasad programowania zrobiliśmy sobie religię. Kto choć raz próbował podyskutować o sensie zastosowania jakiegoś wzorca i w odpowiedzi dowiedział się, w którym rozdziale której książki jest ten wzorzec opisany, ten zapewne wie, o czym piszę.

Był sobie dość prosty problem. Wiadomo było, jak go rozwiązać, ale przy okazji ktoś wpadł na pomysł, że dobrze byłoby się przygotować również na ewentualność, gdyby za jakiś czas trzeba go było rozwiązać zupełnie inaczej. Powstawała więc abstrakcja. Później, na wszelki wypadek, jeszcze jedna warstwa pośrednia. Z biznesowego punktu widzenia nadal mieliśmy do zrobienia dokładnie to samo.

I tak rozwiązywanie problemu, który mieliśmy, schodziło na dalszy plan. Znacznie więcej uwagi poświęcaliśmy temu, którego jeszcze nie było.

Później, kiedy człowiek chciał się dowiedzieć, gdzie właściwie odbywa się ta jedna, dość prosta operacja, miał okazję zapoznać się z całym tym dobrodziejstwem. Zanim przebrnął przez interfejsy, fabryki i strategie, zdążył się już kilka razy zastanowić, czy szybciej by tego sam nie napisał.

Czego tu bronić?

Tylko jak z tego wyprowadzić wniosek, że możemy sobie darować całą inżynierię oprogramowania?

Przy okazji mam z tą krytyką pewien kłopot. Jeżeli zarzucam komuś, że bezmyślnie zastosował jakiś wzorzec, wypadałoby, żebym umiał mu powiedzieć, do czego ten wzorzec służy i dlaczego akurat u niego niczego nie ułatwi. Z abstrakcją sprawa bywa jeszcze ciekawsza. Jej nadmiar czasem widać od razu, a tego, że w którymś miejscu mi jej zabrakło, mogę się dowiedzieć dopiero przy pierwszej próbie zmiany kodu.

Zresztą z SOLID-em też można sobie w ten sposób dość szybko poradzić. Wystarczy koledze wytknąć, którą zasadę złamał, i uznać sprawę za załatwioną.

Mnie akurat, gdybym był tym kolegą, bardzo by się przydała jeszcze informacja, przy jakiej zmianie będę później przez to klął i dlaczego. Podobnie z Clean Code. Chętnie się dowiem, w którym miejscu ktoś przestał rozumieć napisaną przeze mnie funkcję. Ile ma linijek, mogę sobie sprawdzić w edytorze.

Nie trzeba być wyznawcą żadnej z tych koncepcji, żeby rozumieć, dlaczego powstały.

Mogę znać wzorzec z książki i przez długi czas nie mieć powodu, żeby go zastosować. A kiedy w końcu trafię na problem, który ten wzorzec rozwiązuje, nadal wypadałoby się zastanowić, czy więcej pracy nie przysporzę sobie, wprowadzając go do projektu.

W zasadzie w obu przypadkach, kiedy po ten wzorzec sięgam i kiedy z niego rezygnuję, przydaje mi się dokładnie ta sama wiedza.

Zawsze mnie więc trochę dziwi, kiedy z całkiem słusznej krytyki nadmiernego komplikowania oprogramowania wyciągamy wniosek, że pora dać sobie spokój z inżynierią.

Jeszcze niedawno trzeba było czasami tłumaczyć, dlaczego do rozwiązania prostego problemu wystarczy prosta implementacja. Dziś, kiedy tę implementację w kilka chwil potrafi przygotować AI, dla odmiany wypadałoby się wytłumaczyć, po co w ogóle zastanawiałem się nad projektem. Otóż między innymi po to, żeby się dowiedzieć, że w tym konkretnym przypadku mogę sobie darować całą resztę.

## Programowanie to nie tylko pisanie kodu

Kiedy czytam niektóre wypowiedzi o tym, jak AI zastąpi programistów, odnoszę wrażenie, że przez cały dzień siedzimy z otwartym edytorem i wpisujemy w nim kolejne linijki kodu.

Owszem, zdarza nam się i to.

Zanim napiszę pierwszą linijkę, chciałbym wiedzieć, jaki właściwie problem mam rozwiązać. Wydawałoby się, że wystarczy przeczytać wymagania. Tyle że w projektach biznesowych bardzo często już w pierwszym zdaniu dostaję propozycję rozwiązania. Ktoś w ten sposób próbuje mi wytłumaczyć, czego potrzebuje i ma prawo nie wiedzieć, co jego propozycja oznacza dla organizacji i z czym się wiąże od strony technicznej.

Muszę się więc dowiedzieć, jak ten proces przebiega, kto w nim uczestniczy, z jakich danych korzysta i co go ogranicza. Który z systemów jest źródłem prawdy? Gdzie przebiegają granice domeny? Za którą operację odpowiada każdy z systemów i po czym w ogóle poznam, że cały proces zakończył się poprawnie?

Dopiero teraz mogę się zabrać za podział systemu na komponenty. Gdzie zaczyna się i kończy transakcja? W których miejscach mogę sobie pozwolić na eventual consistency? Od tego zależy, jak te komponenty będą się ze sobą komunikowały, co zagwarantujemy w kontraktach i jak się zachowamy, gdy któryś z zewnętrznych systemów zawiedzie.

A przecież trzeba to jeszcze napisać, przetestować i wdrożyć. Zadbać o obserwowalność systemu, monitorować go, reagować na awarie. Przyjrzeć się, jak ludzie rzeczywiście korzystają z aplikacji i na tej podstawie dalej ją rozwijać.

Jak z tego wszystkiego wyliczyć, ile czasu zajęło mi samo pisanie kodu?

Pytam, bo akurat koszt i czas napisania sporej części implementacji AI potrafi dziś radykalnie zmniejszyć. Z czego bardzo się cieszę. Zastanawiam się tylko, gdzie w tych wyliczeniach podziała się reszta mojej pracy.

Wygenerowanie endpointu API zajmie mi chwilę. Ustalenie, czy ten endpoint jest nam w ogóle potrzebny, może zająć znacznie dłużej. Podobnie ze schematem bazy danych i zrozumieniem tego, jak działa firma, której dane w tej bazie będę przechowywał. A jeżeli poproszę model o napisanie obsługi komunikatów, chętnie się jeszcze dowiem, co się stanie, kiedy ten sam komunikat dostanę drugi raz. Albo z opóźnieniem. Albo gdy dwa procesy jednocześnie zabiorą się za jego obsługę.

Oczywiście mogę od razu poprosić model, żeby wygenerował mi całą aplikację. Załóżmy nawet, że się udało.

Za jakiś czas ktoś w tej aplikacji coś zmieni. Chciałbym, żeby wiedział, do czego zdążyli się przyzwyczaić użytkownicy i od których elementów aplikacji zależy działanie innych systemów. Z tego, że kod się kompiluje, raczej się tego nie dowie.

Ilekroć więc słyszę, że udało się wygenerować rozwiązanie, zastanawiam się, czy ktoś miał już okazję sprawdzić, czy rozwiązało ono problem, z którym do nas przyszedł użytkownik.

## AI potrafi wykonać zadanie. Ktoś musi wiedzieć, czy to było właściwe zadanie

Jeszcze do niedawna, chcąc sprawdzić jakiś pomysł, musiałem najpierw przekopać się przez dokumentację, porównać kilka bibliotek i napisać dość dużo kodu, żeby w ogóle mieć na czym eksperymentować. Dzięki dużym modelom językowym sporą część tej pracy mogę sobie dziś oszczędzić.

Mogę opisać, co chcę osiągnąć, i po chwili już sprawdzać, czy to, co podpowiedział mi model, ma w ogóle sens.

Doceniam to szczególnie wtedy, kiedy na tyle dobrze znam temat, że potrafię ocenić, co dostałem.

Czasem przydałby mi się drugi programista do przedyskutowania pomysłu. Innym razem mam już dość dobrze opisany kontrakt i chętnie zleciłbym komuś jego implementację. W obu sytuacjach mogę skorzystać z AI. Mogę też poprosić model o kilka wariantów architektury i porównać je z wymaganiami projektu albo zwyczajnie dać mu do napisania testy, migracje, adaptery, szkielet aplikacji czy dokumentację.

Przydaje się wtedy umiejętność powiedzenia modelowi, że to, co zaproponował, do tego konkretnego projektu się nie nadaje. Czegoś zabrakło, coś sobie założył, choć nie miał do tego podstaw. Czasami wystarczy się przyjrzeć, ile przy okazji pozmieniał w komponentach, których w ogóle nie miał ruszać, albo sprawdzić, co zostało z przyjętego przez nas podziału odpowiedzialności.

Jeżeli już wiem, co chcę zrobić, z AI mogę się z tym uporać znacznie szybciej.

Gorzej, jeżeli sam jeszcze nie bardzo wiem, jak działa system, w którym tę zmianę mam wprowadzić. Na jakiej podstawie uznam, że model dobrze zrozumiał, co ma zrobić, skoro nawet nie potrafię prześledzić, którędy w tym systemie wędrują dane?

Zapytam go. Przy okazji poproszę, żeby sprawdził, czy się gdzieś nie pomylił. Dostanę odpowiedź, być może również poprawioną wersję kodu. Mogę jeszcze dopytać, czy teraz wszystko jest już w porządku i dostać potwierdzenie.

No dobrze. Ile razy sprawdziłem kod?

Bo z tego, co sam przed chwilą napisałem, wynika jedynie, że kilka razy zapytałem o niego ten sam model. To dość osobliwe podejście do niezależnej weryfikacji. Owszem, dostałem też uzasadnienie, dlaczego akurat tak należało rozwiązać problem. Czytając je, mogę nawet dojść do wniosku, że na miejscu modelu zrobiłbym dokładnie to samo.

Tylko że chwilę wcześniej przyznałem, że sam nie bardzo wiem, jak to działa. Co takiego zdążyło się w międzyczasie zmienić, że teraz już potrafię ocenić, czy dobrze to sprawdził?

Być może po prostu się dowiedziałem. I wbrew pozorom piszę to zupełnie poważnie. Zdarza się, że dopiero kiedy model zwróci mi uwagę na coś, co wcześniej pominąłem, zaczynam rozumieć, w czym rzecz. Jestem w stanie prześledzić jego rozumowanie, sprawdzić, czy miał rację i podjąć własną decyzję.

Ale równie dobrze mogłem po raz kolejny zaakceptować to, co mi podpowiedział. Jeżeli w ten sposób pracuję od początku projektu, to po jakimś czasie mogę mieć spory kłopot z wyjaśnieniem, dlaczego aplikacja działa akurat tak.

Gdyby ktoś zaglądał mi przez ramię, pewnie miałby kłopot z odróżnieniem jednej sytuacji od drugiej. Sam jestem ciekaw, przy której propozycji modelu potrafiłbym przerwać tę rozmowę i wytłumaczyć mu, dlaczego się z nim nie zgadzam.

## Dostęp do narzędzia nie jest równoznaczny z kompetencją

Bardzo mi się podoba, że ktoś bez przygotowania informatycznego może dziś sam napisać aplikację, do której jeszcze kilka lat temu musiałby zatrudnić programistę.

Nie widzę zresztą powodu, dla którego miałoby mi to przeszkadzać.

Gdybym do napisania każdej prostej aplikacji wymagał dyplomu informatyka albo dziesięciu lat pracy w zawodzie, to kiedy właściwie człowiek bez dyplomu miałby napisać swoją pierwszą?

Ile oprogramowania powstało przez lata w arkuszach kalkulacyjnych? Nikt się specjalnie nie zastanawiał, czy człowiek, który zautomatyzował sobie przygotowywanie raportu, zna całe techniczne zaplecze tego, z czego właśnie skorzystał. Podobnie było z kreatorami stron, gotowymi komponentami czy platformami no-code.

Tyle że z AI można już zajść znacznie dalej.

Od własnego skryptu, formularza czy prostego katalogu produktów do prototypu aplikacji, na której chciałbym oprzeć swój biznes, droga potrafi być zaskakująco krótka. Może się też okazać, że coś, co napisałem, żeby ułatwić sobie pracę, przyda się jeszcze kilku osobom.

Tym lepiej.

Zaczynam się gubić dopiero w dalszej części tej opowieści.

Dość dobrze rozumiem, w jaki sposób komuś, kto do tej pory nie programował, udało się wytłumaczyć modelowi, czego potrzebuje i z jego pomocą uruchomić pierwszą aplikację. Umknął mi natomiast moment, w którym przy tej okazji zdążył się jeszcze nauczyć projektowania baz danych, skalowania systemów rozproszonych i bezpieczeństwa aplikacji. Bo z pewności, z jaką czasem zabiera głos w tych sprawach, wynikałoby, że zdążył.

Kiedy?

Wrócę na chwilę do tej nieszczęsnej obrabiarki CNC. Z obsługi programu CAD raczej ostrożnie wnioskowalibyśmy o czyjejś wiedzy z zakresu inżynierii mechanicznej. Podobnie z wizualizacją budynku i kwalifikacjami architekta. A przyznam, że samemu dość łatwo byłoby mi przecenić swoją znajomość infrastruktury, gdyby model przygotował mi konfigurację klastra Kubernetes i wszystko od razu ruszyło.

Oczywiście przy okazji mogę się sporo nauczyć. Zapewne do części rzeczy sam dochodziłbym znacznie dłużej.

Chętnie bym tylko wiedział, ile z tego, co przed chwilą udało mi się zrobić, rzeczywiście już rozumiem.

Bo w naszej branży efekt potrafi wyglądać wyjątkowo przekonująco.

Uruchamiam aplikację, wypełniam formularz, zapisuję dane. Po odświeżeniu strony widzę dokładnie to, co przed chwilą wpisałem. W zasadzie mam już wszystko, czego potrzebuję, żeby nagrać demonstrację, zrobić kilka zrzutów ekranu i pochwalić się nowym projektem.

Spróbujcie teraz na tym nagraniu znaleźć początek i koniec transakcji. Albo ustalić, jakie ograniczenia narzuciłem sobie, projektując bazę, i od czego zależy powodzenie integracji. Ciekaw jestem, ile razy następny programista będzie wracał do tego formularza, kiedy dojdzie nowy typ użytkownika, w firmie zmieni się sposób pracy i trzeba będzie ustalić, które moduły w ogóle mają z tym coś wspólnego.

Z tego nagrania wiem, że autorowi udało się uruchomić aplikację i zapisać dane z formularza. O tym, jak dobrze zna się na inżynierii oprogramowania, nadal wiem bardzo niewiele.

A gdybym na nagraniu pokazał własną aplikację, wiedzielibyście o mnie dokładnie tyle samo.

## Nie każdy musi być programistą. Ale nie każdy powinien projektować systemy

Tylko żebyśmy się dobrze zrozumieli.

Bardzo bym chciał, żeby dzięki AI powstawało jak najwięcej programów pisanych przez ludzi, którzy do tej pory z programowaniem nie mieli nic wspólnego. Podejrzewam zresztą, że właśnie wśród nich znajdzie się sporo autorów naprawdę przydatnych aplikacji.

Podejrzewam, że zanim zdążyłbym się zorientować, przy czym księgowy traci czas, on dawno miałby już pomysł, jak sobie tę pracę ułatwić. Analityk wie, co chce zrobić z danymi, pracownik sklepu zna swój magazyn, lekarz może na prototypie sprawdzić, jak najwygodniej uporządkować informacje. Właściciela małej firmy być może po raz pierwszy stać na sprawdzenie własnego pomysłu.

I do każdego z nich mielibyśmy od razu wysyłać zespół inżynierów?

Zastanawia mnie za to, po czym właściwie poznać, że skończył się prototyp. Jeszcze jakiś czas temu autor korzystał z niego sam, na własne potrzeby. Dzisiaj w tym samym programie firma prowadzi rozliczenia, przechowuje dane klientów i bez niego rano nie bardzo ma, jak zacząć pracę.

Użytkowników mogło mu przybyć niewielu. Zdarza się zresztą, że znacznie łatwiej rozwijać dużą aplikację, w której wiadomo, co do czego służy i kto za co odpowiada, niż takie małe, niewinne narzędzie.

Sam zadałbym sobie dość niewygodne pytanie. Kto poza mną odczuje skutki mojej pomyłki?

Pisząc skrypt do porządkowania własnych plików, mogę sobie pozwolić na sporą dowolność. Przy rozliczaniu cudzych pieniędzy, obsłudze sprzedaży czy przetwarzaniu danych klientów mam już w tej kwestii znacznie mniej fantazji.

I jeśli ktoś dopatruje się w tym programistycznego snobizmu, to przypomnę, że w pierwszym przypadku pretensje mogę mieć co najwyżej do siebie.

W pozostałych ktoś będzie je miał do mnie. I chciałbym się zawczasu zorientować, czy wiem wystarczająco dużo, żeby w ogóle brać na siebie taką odpowiedzialność.

Swoją drogą jako samouk dość kiepsko nadawałbym się do pilnowania, czy wszyscy mają dyplomy. Nazwa stanowiska w CV też niewiele mi powie.

Można latami pracować w branży i jakoś się rozmijać z całkiem podstawowymi zagadnieniami. Można też samemu, przy okazji kilkudziesięciu projektów i kilkuset własnych błędów, nauczyć się projektować naprawdę skomplikowane systemy.

Gdybym miał się czegoś dowiedzieć o czyimś doświadczeniu, chętnie bym zapytał, z którym z tych błędów miał później najwięcej pracy. I czy w ogóle miał okazję się dowiedzieć, co wynikło z decyzji, którą kiedyś podjął.

Z AI do wielu rzeczy zapewne dojdzie szybciej. Na skutki części swoich decyzji i tak sobie poczeka.

## Doświadczenie to nie liczba napisanych linijek

Swoją drogą, gdyby doświadczenie mierzyć liczbą napisanych linijek, to od czasu pojawienia się AI mielibyśmy niezły kłopot z liczeniem.

Można napisać miliony linijek kodu, latami poruszając się po tym samym fragmencie aplikacji. Całkiem dobrze znać framework, a przy tym nigdy nie zaglądać do mechanizmów, na których opiera się jego działanie. Dostawać gotowe wymagania, realizować je i ani razu nie uczestniczyć w ustalaniu, co ma się dziać na styku kilku systemów.

A ktoś inny przez kilka lat projektował systemy i później sam utrzymywał je na produkcji. Przy tej okazji mógł się nauczyć wielu rzeczy, o których z samej nauki języka programowania nigdy by się nie dowiedział.

Dostając wymaganie, z którego wynika, co ma się wyświetlić użytkownikowi, zapewne zacznie od ustalenia, co wcześniej musi się udać, żeby w ogóle wolno było mu to pokazać.

Wie chociażby, że poza kodem odziedziczył po poprzednim zespole całkiem sporo zobowiązań. Ze starszych wersji aplikacji nadal ktoś korzysta. Ktoś po drugiej stronie API zdążył już uzależnić działanie swojej usługi od tego, co my mu od kilku lat w odpowiedzi wysyłamy.

I nagle przy pozornie prostej zmianie jest o co pytać.

Jest jeszcze ta mniej przyjemna część zdobywania doświadczenia. Człowiek podejmuje decyzję, a po jakimś czasie sam musi dojść do tego, dlaczego rozwiązanie, które zaproponował, zawiodło. I przy okazji dowiaduje się, w którym miejscu się pomylił i co zbyt pochopnie uznał za oczywiste.

Tę część doświadczenia szczególnie sobie cenię.

Daleki jestem od idealizowania programistów z wieloletnim stażem. Seniorzy też popełniają błędy. Sam chciałbym wiedzieć, po ilu latach pracy człowiek miałby już przestać podejmować złe decyzje.

Za którymś razem, kiedy trafiam na podobny problem, coś mi już jednak w tym pierwszym, dość oczywistym rozwiązaniu nie pasuje. Wiem, o co dopytać, zanim się za nie zabiorę. Czasami przy okazji okazuje się, że mamy do rozwiązania zupełnie inny problem.

I podejrzewam, że właśnie taki programista może szczególnie dużo zyskać, korzystając z AI.

Pamięć do szczegółów składni przyda mu się zapewne rzadziej. Napisanie sporej części integracji może zlecić modelowi, a samemu przyjrzeć się temu, co go w niej od początku niepokoiło.

Komuś, kto się z tym nigdy nie zetknął, może nawet nie przyjść do głowy, że akurat o to warto zapytać.

I to nie jest drobna różnica.

## Największym kapitałem inżyniera jest zdolność zadawania pytań

Przez lata, kiedy chciałem się dowiedzieć, jak rozwiązać jakiś problem, na który nie było gotowej odpowiedzi, pozostawało mi czytanie dokumentacji i eksperymentowanie z kolejnymi bibliotekami.

Dziś sporą część tych poszukiwań mogę sobie skrócić. Model językowy wstępnie przeanalizuje problem, podpowie kilka rozwiązań i wskaże, czemu warto się bliżej przyjrzeć.

Jest tylko pewien drobiazg. Trzeba jeszcze wiedzieć, o co zapytać.

Czasem więcej trzeba wiedzieć, żeby w ogóle zadać pytanie, niż żeby później na nie odpowiedzieć.

Kiedy znam temat, na pytaniu o to, jak coś zaimplementować, raczej nie skończę. Chciałbym wiedzieć, co model przyjął za pewnik, za co ma odpowiadać każdy z proponowanych komponentów i co się stanie, jeżeli któreś z tych założeń okaże się błędne. Być może trzeba będzie wtedy zmienić cały projekt.

Mogę też poprosić o kilka innych rozwiązań. Żeby je jednak ze sobą porównać, muszę wiedzieć, na czym akurat w tym projekcie najbardziej mi zależy.

Gdybym tej wiedzy nie miał, zapewne z kilku propozycji wybrałbym tę, którą model najładniej mi uzasadnił. Niewykluczone, że akurat trafiłbym dobrze.

Co z tego, skoro przy następnej okazji znowu byłbym zdany na to, jak przekonująco zabrzmi odpowiedź?

Zresztą im więcej sam wiem na dany temat, tym więcej potrafię z takiej odpowiedzi wyczytać. Czasami właśnie dlatego mam do niej sporo zastrzeżeń.

Ten kawałek kodu być może napisałbym sam bez większego kłopotu. Ciekaw jestem, czy zauważę, że model rozwiązał inny problem, niż miałem na myśli. I co się stanie, jeżeli tego nie zauważę i włączę kod do projektu.

Sama wprawa w pisaniu poleceń może mi tu nie wystarczyć.

Zresztą jak się przyjrzeć dobrze napisanemu promptowi, to często znajdziemy w nim całkiem zgrabną, skróconą specyfikację. Jest opis sytuacji, są ograniczenia i kryteria akceptacji. Skądś trzeba wiedzieć, co w tej specyfikacji uwzględnić.

Oczywiście napisanie promptu dla jednego modelu mogę zlecić drugiemu. Później do pracy zabiorą się agenci. Jeden przygotuje specyfikację, kolejny plan, dalej powstanie kod, testy i dokumentacja. Ten łańcuszek można sobie dowolnie wydłużać.

Ciekaw jestem tylko, do którego miejsca w tym łańcuszku będę musiał się cofnąć, jeżeli po obejrzeniu gotowej aplikacji dojdę do wniosku, że przecież zupełnie o co innego mi chodziło.

I kto, poza mną, miałby to właściwie zauważyć?

## Wzorce projektowe są narzędziami, nie certyfikatami kompetencji

Wrócę jeszcze do wzorców, bo czytając niektóre wypowiedzi na temat AI, można odnieść wrażenie, że to już przeżytek.

Ja bym ich jeszcze nie skreślał.

Z podobnymi problemami przy projektowaniu oprogramowania spotykali się przede mną inni programiści. Ktoś sobie z takim problemem poradził, ktoś inny zauważył, że ten sam pomysł sprawdza się również w innych systemach. Ktoś w końcu go nazwał i opisał. I to akurat bardzo sobie cenię. Od samego umieszczenia wzorca w kodzie moja implementacja wcale nie stanie się lepsza.

Kiedy myślę o strategii, wiem, jak oddzielić to, co może się zmieniać, od kodu, który z tego korzysta. Adapter pozwala mi odizolować resztę systemu od szczegółów zewnętrznego interfejsu. Wzorzec obserwatora podpowiada mi, jak powiadamiać inne komponenty o zmianach.

Mogę żadnego z tych wzorców w danym projekcie nie użyć. Przynajmniej jednak mam z czego wybierać.

Podobnie jest z SOLID-em.

Ciekaw jestem, ile interfejsów musiałbym dopisać do aplikacji, żeby można było uznać, że już wystarczająco dobrze podzieliłem odpowiedzialność między komponenty. Przecież o tym, że źle ją podzieliłem, dowiem się najczęściej wtedy, kiedy przyjdzie mi coś w tej aplikacji zmienić.

I tutaj znów możemy sobie zafundować długą dyskusję o tym, czy aby na pewno potrzebowaliśmy architektury heksagonalnej, CQRS, komunikacji asynchronicznej i kilkunastu bounded contexts.

Być może bez żadnego z tych pomysłów niczego by nam nie brakowało.

Wypadałoby jednak wiedzieć, co każdy z nich miał nam ułatwić, skoro z taką pewnością z niego rezygnujemy.

Z argumentem, że w tym konkretnym projekcie dany wzorzec do niczego nam się nie przyda, mogę się zgodzić. Argument, że model potrafi napisać kod bez wzorców, trochę mnie bawi. Przecież my też potrafiliśmy.

Jeśli mam do wyboru utrzymywanie dziesięciu mikroserwisów albo jednego modułu, który równie dobrze załatwi sprawę, z przyjemnością zostanę przy module. W małej aplikacji chciałbym móc za jakiś czas bez większego żalu wyrzucić część dzisiejszej implementacji i napisać ją od nowa, już z lepszą znajomością wymagań.

Nawiasem mówiąc, dość łatwo napisać kod, który później chętnie by się wyrzuciło.

Znacznie trudniej napisać go tak, żeby dało się to zrobić bez ruszania połowy aplikacji. Ot, choćby nad tym warto się chwilę zastanowić, nawet przy dość prostym projekcie.

I raz uznam, że warto dopisać jeszcze jedną warstwę, a innym razem, że najlepiej będzie ją usunąć.

Moda na konkretną architekturę raczej mi w tym wyborze nie pomoże.

## Systemy mają przyszłość, a kod ma historię

Trochę mnie niepokoi, jak rzadko przy okazji dyskusji o generowaniu kodu rozmawiamy o tym, kto i jak będzie ten kod później utrzymywał.

Na prezentacji z reguły mamy ten komfort, że zaczynamy od zera. W pracy znacznie częściej zaczynam w miejscu, w którym ktoś inny skończył. A od tego czasu zdążyły się zmienić przepisy, infrastruktura, sposób pracy w firmie, czasami nawet pomysł na to, na czym firma ma zarabiać. Z aplikacji korzystają już inni ludzie.

System, który dzisiaj obsługuje jeden proces, za rok może obsługiwać pięć. Z wewnętrznego narzędzia z czasem mogą korzystać tysiące klientów. A od drobnej integracji, której początkowo nikt nie poświęcał specjalnej uwagi, może zależeć wymiana danych między kilkoma firmami.

Ciekawe, ile z tego wiedzieliśmy, kiedy podejmowaliśmy pierwsze decyzje dotyczące projektu.

Zdarza się, że od początku wiem, że to, co właśnie piszę, za jakiś czas trzeba będzie zmienić. Firma potrzebuje czegoś na tyle pilnie, że decydujemy się na prostsze, tymczasowe rozwiązanie i godzimy się z jego ograniczeniami.

Nie ma w tym nic złego.

Ważne jednak, żeby te decyzje były świadome.

Chciałbym tylko wiedzieć, do czego się w ten sposób zobowiązuję. Jak długo mogę sobie pozwolić na taki kompromis i w którym momencie zacznie mi on przeszkadzać w rozwijaniu produktu? Za napisanie kodu płacę raz. Za to, że ten kod mam w systemie, mogę płacić jeszcze przez lata.

To właśnie dlatego w dojrzałych projektach tak wiele uwagi poświęca się kontraktom, odpowiedzialnościom modułów, migracjom, kompatybilności, wersjonowaniu i dokumentowaniu decyzji.

Podejrzewam, że zamiłowanie inżynierów do pisania dokumentacji ma z tym niewiele wspólnego. Jeżeli mam zmienić coś, z czego korzysta inny zespół, to dobrze byłoby wiedzieć, co mu kiedyś obiecaliśmy i co się u niego stanie, jeżeli tej obietnicy nie dotrzymamy.

AI może pomóc zachować tę wiedzę. Może analizować istniejące repozytorium, przygotowywać dokumentację, aktualizować kontrakty i wskazywać miejsca zależne od konkretnej zmiany.

Ale nie zmienia to podstawowego faktu: ktoś musi wiedzieć, co jest ważne i co powinno zostać zachowane.

W przeciwnym razie po pewnym czasie znacznie łatwiej będzie dopisać do aplikacji kolejną rzecz niż komukolwiek wytłumaczyć, jak ona właściwie działa.

Kodu w repozytorium będzie przybywało w imponującym tempie.

Chętnie sprawdziłbym przy okazji, czy równie szybko rozwija się sam produkt.

## Najbardziej kosztowne jest to, czego nie widać

Łatwo policzyć, ile czasu zaoszczędziłem, skoro to, na co jeszcze niedawno potrzebowałem kilku godzin, mam gotowe w kilka minut.

Znacznie trudniej policzyć koszt decyzji, której konsekwencje pojawią się po roku.

Na pierwszej prezentacji aplikacji raczej nie dowiem się, co autor uznał za oczywiste przy projektowaniu bazy danych. Nie wiem, czy dobrze zrozumiał kontrakt zewnętrznego systemu. Mogę nawet nie zauważyć, jak bardzo uprościł proces, który obsługują użytkownicy, i jak trudno ustalić, za którą jego część odpowiada każdy z modułów.

Najwięcej na ten temat dowiem się zapewne przy pierwszej drobnej poprawce.

Drobnej, bo tak mi się przynajmniej wydawało, dopóki nie zacząłem sprawdzać, w ilu miejscach trzeba ją wprowadzić. Po drodze okazuje się, że jeden komponent korzysta ze szczegółów implementacji drugiego, a na pytanie o źródło prawdy dostaję kilka różnych odpowiedzi. Nadal nie wiem, który moduł odpowiada za te dane. O tym, czy zachowanie, które właśnie zamierzam poprawić, ktoś kiedyś celowo zaprojektował, mogę już tylko zgadywać.

Zresztą do zrobienia takiego bałaganu nigdy nie potrzebowaliśmy modeli językowych. Sami radziliśmy sobie z tym całkiem dobrze.

Z AI możemy w tym samym czasie wprowadzić znacznie więcej zmian. Jeżeli panujemy nad tym, co trafia do projektu, rzeczywiście szybciej go rozwijamy. Jeżeli już wcześniej mieliśmy z tym kłopot, to teraz znacznie szybciej przybędzie nam decyzji, których za jakiś czas nikt nie będzie potrafił wyjaśnić.

Firma, która z tych narzędzi korzysta, i tak będzie musiała sobie poradzić ze skutkami tych decyzji.

Dlatego trochę mnie dziwi, kiedy dyskusja o opłacalności korzystania z AI kończy się na pytaniu, ile godzin zaoszczędziliśmy na implementacji.

Oczywiście, za te godziny też trzeba by było programiście zapłacić.

Za każdą kolejną zmianę, integrację czy migrację też ktoś zapłaci. Do tego dochodzi utrzymanie, wdrożenia, awarie, szkolenia i przekazywanie systemu kolejnym osobom. Ile kosztuje firmę to, że o jakimś fragmencie aplikacji wszystko wie tylko jeden człowiek? Albo to, że nikt nie umie już wyjaśnić decyzji, którą podjęliśmy, nie bardzo rozumiejąc, czego dotyczyła?

Chciałbym, żebyśmy potrafili uwzględnić również te koszty, kiedy decydujemy, jak dalej rozwijać oprogramowanie.

## Odpowiedzialności nie da się wydelegować do modelu

Przy okazji liczenia zaoszczędzonych godzin umyka nam jeszcze jedna kwestia. Kto za to wszystko odpowiada?

Przyznam, że łatwo mi przychodzi pisanie o modelu tak, jakbym miał w zespole jeszcze jednego programistę, architekta czy administratora. W końcu mogę mu zlecić pracę, przedyskutować z nim kilka pomysłów, poprosić, żeby coś dla mnie przeanalizował.

Przy awarii też chętnie skorzystam z jego pomocy. Tyle że jeżeli dojdziemy wspólnie do wniosku, że trzeba wycofać wdrożoną zmianę, z całego tego naszego zespołu przed klientem czy zarządem będę się tłumaczył sam. Również z tego, dlaczego wcześniej tak kiepsko oszacowałem ryzyko.

Przy czym równie dobrze mogłem napisać ten kod osobiście, wygenerować go w całości albo posłużyć się modelem przy pisaniu kilku funkcji.

Ostatecznie to my w firmie uznaliśmy, że tę wersję możemy już oddać w ręce ludzi, którzy będą na niej pracowali. My też za to odpowiadamy.

Kiedy ktoś zapyta, co zrobiliśmy z danymi klientów, w jaki sposób rozliczyliśmy ich pieniądze albo dlaczego przestała działać część infrastruktury, za której utrzymanie nam płaci, raczej będzie oczekiwał dość konkretnego wyjaśnienia.

Wyobrażam sobie jego minę, gdyby usłyszał, że „tak wygenerowało AI”.

Mnie na jego miejscu dopiero wtedy zaczęłoby interesować, jak od strony technicznej wyglądała praca nad tym systemem.

Nie oczekuję, że ktoś będzie zaglądał agentom przez ramię za każdym razem, kiedy jeden skończy pracę i przekaże ją następnemu. Gdybym miał osobiście dopilnować każdej z tych czynności, pewnie zacząłbym się zastanawiać, po co właściwie je automatyzuję.

Chętnie bym się natomiast dowiedział, w którym miejscu ktoś uprawniony do podjęcia decyzji uznał, że wynik można zaakceptować. I co mu dało tę pewność.

W małym projekcie to mogę być ja. Sam ustalam, jak aplikacja ma działać, sprawdzam, czy działa, a po wdrożeniu sam się nią zajmuję. Przy większym systemie z każdym z tych pytań mogę trafić do innego człowieka.

Bylebym tylko miał do kogo trafić. Podejrzewam, że z czasem znacznie więcej uwagi będziemy poświęcali właśnie temu, co i na jakiej podstawie zatwierdzamy.

## Dobrze używana AI nie zastępuje inżyniera. Daje mu większy zasięg

Przeczytałem jeszcze raz to, co do tej pory napisałem, i wyszło mi, że w zasadzie niewiele się zmieniło. Dość zabawne, bo gdyby ktoś mnie zapytał o najważniejsze zmiany w programowaniu w ciągu ostatnich kilkudziesięciu lat, AI wymieniłbym jako jedną z pierwszych.

Już dziś z pracą, do której jeszcze niedawno trzeba by zaangażować kilka osób, potrafi sobie poradzić jeden programista. Zanim na dobre zabierze się za pisanie aplikacji, zdąży przejrzeć dokumentację, porównać kilka bibliotek, przygotować prototyp i sprawdzić w testach, jak zachowują się poszczególne komponenty.

I akurat z tego wszystkiego najbardziej podoba mi się, że mogę taki prototyp wyrzucić. Jeżeli mam kilka pomysłów na rozwiązanie problemu, sprawdzenie każdego z nich kosztuje mnie na tyle mało czasu, że mogę sobie wreszcie pozwolić na eksperymenty, które wcześniej pewnie bym sobie darował.

Trudno mi sobie wyobrazić, żebyśmy za chwilę o tym zapomnieli i wrócili do poprzedniego sposobu pracy.

Zastanawiam się za to, kto zdąży przejrzeć kod, który w tym czasie powstanie. Już choćby przy przeglądach kodu trzeba będzie inaczej podzielić się pracą. Za tym pójdą zmiany w organizacji projektów, w obowiązkach poszczególnych osób, zapewne też w tym, jak uczymy programowania.

Najmniej mnie przy tym przekonuje pomysł, żeby wszystkich inżynierów zastąpić ludźmi, którzy nauczyli się obsługiwać model.

Znacznie bardziej ciekawi mnie, co z takim narzędziem potrafi zrobić ktoś, kto zna się na inżynierii oprogramowania.

Programista może wreszcie wypróbować kilka własnych pomysłów, architekt porównać warianty projektu, zanim zdecyduje się na jeden z nich. Analitykowi model pomoże przygotować specyfikację i scenariusze testowe, testerowi podpowie, jakie przypadki brzegowe warto sprawdzić. Z kolei przy pracy nad infrastrukturą przyda się choćby do analizy konfiguracji i pisania narzędzi, które automatyzują powtarzalne czynności w pracy zespołu DevOps.

AI nie musi odbierać im kompetencji. Może zwiększać ich możliwości.

W miarę jak przybywa komponentów, coraz bardziej interesuje mnie, co je ze sobą łączy. Wygenerowanie następnego bardzo mi ułatwia pracę, o ile jeszcze wiem, gdzie jest jego miejsce w całym systemie.

Żeby to ustalić, przydaje mi się zarówno znajomość architektury, jak i wiedza o tym, czym zajmuje się firma. A czasami najbardziej przydaje się to, czego dowiedziałem się o aplikacji, kiedy przyszło mi ją utrzymywać na produkcji.

Mnie w tym wszystkim najbardziej interesują te problemy, które do tej pory trzeba było odłożyć na później, bo zwyczajnie nie było, kiedy się nimi zająć.

To jest prawdziwa wartość tej technologii.

Jeżeli po całym dniu pracy senior ma w repozytorium więcej linijek kodu, to jeszcze niewiele mi to mówi. Ciekaw jestem, ile pomysłów zdążył sprawdzić, co z tego przydało się użytkownikom i czy wreszcie miał czas zająć się tym, do czego potrzebne było jego doświadczenie.

To zasadniczo inne podejście niż traktowanie AI jako magicznego zastępstwa dla wiedzy.

## Znikają bariery wejścia, ale nie znika próg odpowiedzialności

Jedną z najważniejszych zmian widzę w tym, kto może się dziś zabrać do pisania własnej aplikacji. Bardzo jestem ciekawy, ilu ludzi, którzy do tej pory nie mieli z programowaniem nic wspólnego, zdecyduje się dzięki AI spróbować.

I to jest zjawisko pozytywne.

Ile dobrych pomysłów nigdy nie wyszło poza rozmowę o tym, ile kosztowałoby ich sprawdzenie? Komuś zabrakło pieniędzy, komuś czasu, ktoś inny doskonale wiedział, jak rozwiązać swój problem, ale nie potrafił napisać programu. Dzisiaj przynajmniej może spróbować.

Przedsiębiorca może na prototypie sprawdzić pomysł na biznes, a specjalista dopasować narzędzie do własnych potrzeb. Wcześniej być może żadnemu z nich nie opłacałoby się nawet zamówić wstępnej analizy.

I mielibyśmy teraz pilnować, żeby do kodu nie dotknął się przypadkiem ktoś bez odpowiedniego tytułu?

To byłoby absurdalne.

Równie absurdalne wydaje mi się założenie, że skoro ktoś z pomocą modelu napisał aplikację, to od jutra można mu spokojnie powierzyć zaprojektowanie i utrzymanie systemu produkcyjnego.

Od księgowego, o którym wcześniej pisałem, miałbym wymagać znajomości algorytmów, struktur danych i wewnętrznych mechanizmów frameworka? Wolałbym, żeby mi wytłumaczył, jak mają działać rozliczenia. Z jego wiedzą i z pomocą kogoś, kto zna się na technicznej stronie przedsięwzięcia, może powstać bardzo przydatny program.

Jeżeli jednak mam samodzielnie odpowiadać za system, od którego tak wiele zależy, wypadałoby, żebym się najpierw dowiedział, z czym się ta odpowiedzialność wiąże, i nauczył się tego, czego jeszcze nie umiem.

Sam chętnie się dowiem, czy ktoś nauczył się tego na studiach, w pracy, czy siedząc po godzinach nad własnym projektem.

Z czystej ciekawości. Zanim powierzę mu swój system, wolałbym się jednak przekonać, co umie.

Tyle że przy pierwszym uruchomieniu aplikacji coraz trudniej będzie mi odróżnić amatora od profesjonalisty.

Kiedyś można było polec już na składni języka, obsłudze narzędzi czy próbie uruchomienia projektu w obcym środowisku. Dzisiaj sporą część tych kłopotów weźmie na siebie model.

I w zasadzie od razu przechodzimy do tej części, w której trzeba się zorientować, jak działa system, przeanalizować propozycję modelu i zdecydować, na co można mu pozwolić.

Wcale nie jest oczywiste, że to łatwiejsze zadanie.

## Junior developer nadal musi się czegoś nauczyć

Przy tym wszystkim jedna rzecz nie daje mi spokoju. Skąd za kilka lat weźmiemy tych doświadczonych programistów, którym tak chętnie powierzylibyśmy dzisiaj sprawdzanie kodu wygenerowanego przez AI?

Przecież sporą część zadań, od których jeszcze do niedawna zaczynał pracę junior, możemy już zlecić modelowi.

Rozumiem, dlaczego ktoś, kto ma tę pracę do wykonania, chętnie z tej możliwości skorzysta. Sam przed chwilą pisałem, ile można w ten sposób zyskać.

Z drugiej strony, ile o doświadczeniu początkującego programisty dowiem się z samej liczby zadań, które zniknęły z backlogu? Znacznie więcej powie mi to, czy potrafi już sam dojść do przyczyny błędu, czy wie, co w systemie od czego zależy i za jaką część tego systemu może już sam odpowiadać.

I tu mam z AI pewien problem. Z jej pomocą można się sporo nauczyć, ale równie dobrze można sobie oszczędzić akurat tę część pracy, przy której najwięcej byśmy się nauczyli.

Za każdym razem, kiedy program zachowuje się inaczej niż się spodziewam, opisuję modelowi, co poszło nie tak, i proszę o poprawkę. Za którymś razem program zaczyna działać. Coraz sprawniej tłumaczę modelowi, czego chcę, choć nadal mogę nie mieć pojęcia, dlaczego pierwsza wersja nie działała. A jeżeli od początku błędnie coś założyłem, skąd będę wiedział, że przy następnej okazji popełniam dokładnie ten sam błąd?

Cała różnica może się sprowadzać do tego, o co poproszę model, kiedy po raz pierwszy coś mi nie wyjdzie.

Mógłbym przecież, zanim poproszę o poprawkę, spróbować samemu dojść do tego, dlaczego mój kod zachowuje się inaczej niż się spodziewam. Poprosić o wyjaśnienie tego, czego nie rozumiem, napisać własną wersję i dopiero wtedy porównać ją z tym, co zaproponował model.

Zresztą, skoro już mam z kim podyskutować, to chętnie bym się dowiedział, gdzie w moim rozumowaniu jest błąd, co przemawia przeciwko mojej propozycji i jak jeszcze można się do tego zabrać.

Jako samouk pewnie nieraz żałowałbym, że wcześniej nie miałem kogo w ten sposób zamęczać pytaniami.

Tylko po przeczytaniu odpowiedzi wypadałoby jeszcze wrócić do własnego kodu. Dopiero tam się przekonam, czy rzeczywiście zrozumiałem, co zrobiłem źle.

Od samego przeklejania kolejnych wersji do repozytorium nabiorę co najwyżej wprawy w przeklejaniu.

Chciałbym zresztą wiedzieć, jak sami zamierzamy uczyć programowania, skoro z góry wiadomo, że uczeń będzie miał pod ręką AI. Nadal zależałoby mi na tym, żeby poznał podstawy. Za to po oddaniu zadania znacznie chętniej zajrzałbym z nim do wersji, która mu nie działała. Dowiedziałbym się chociaż, jak doszedł do rozwiązania i co zrobił, żeby je sprawdzić.

Za kilka lat, kiedy przyjdzie mi z nim pracować, pewnie nawet nie zapytam, ile czasu zajmuje mu napisanie pojedynczej funkcji. Będę chciał wiedzieć, czy z pomocą dostępnych narzędzi poradzi sobie z problemem, który mu powierzę.

## Kod generowany przez AI również wymaga autora

Kto w takim razie jest autorem kodu, jeżeli programista opisał, co chce osiągnąć, a całą implementację wygenerował model? Spotkałem się już z opinią, że o autorstwie w tradycyjnym rozumieniu trudno w tej sytuacji w ogóle mówić.

To ciekawa dyskusja. Mnie jednak w tym wypadku interesuje odpowiedzialność za produkt. Kwestia autorstwa kodu źródłowego to osobna sprawa.

Kiedy zaglądam do repozytorium i próbuję się dowiedzieć, skąd się w nim wziął konkretny fragment kodu, akurat to, czy ktoś go wpisał ręcznie, wygenerował, czy jeszcze później kazał agentowi przerobić, interesuje mnie najmniej.

Znacznie chętniej porozmawiałbym z człowiekiem, który uznał, że ten fragment powinien się tam znaleźć.

Chciałbym wiedzieć, co miał robić, z czego wynikało takie wymaganie i dlaczego zdecydowaliśmy się właśnie tak połączyć go z resztą aplikacji. Kto sprawdził, jak się zachowuje po tej zmianie cały system? Na jakiej podstawie uznaliśmy, że możemy go wdrożyć, i kto za tę decyzję odpowiada?

Bardzo możliwe, że w dużej firmie po odpowiedzi na te pytania będę musiał się wybrać do kilku zespołów. W małym projekcie może się okazać, że wystarczy mi rozmowa z jedną osobą.

Gorzej, jeżeli po tych wszystkich rozmowach wrócę z informacją, którego modelu użyto.

Przez lata potrafiliśmy się spierać o to, czy liczenie programiście linijek kodu ma jakikolwiek sens.

Mam nadzieję, że teraz nie zabierzemy się za mierzenie długości promptów.

W końcu po drugiej stronie jest ktoś, kto tego programu potrzebuje i ma prawo oczekiwać, że będzie on działał tak, jak się umówiliśmy.

Jeżeli korzystam z AI i akceptuję wygenerowany kod, decyzja o włączeniu go do projektu jest moja. Dość dziwnie by to wyglądało, gdybym przy wdrożeniu miał w tej sprawie ostatnie słowo, a po awarii odesłał wszystkich z pytaniami do modelu.

Wypadałoby więc, żebym przed wdrożeniem sam się zastanowił, co ten kod zmieni w produkcie, za który odpowiadam.

Nie bardzo więc rozumiem, po co przeciwstawiać kod wygenerowany przez AI kodowi pisanemu przez programistów, jakbyśmy mieli do czynienia z dwiema konkurencyjnymi szkołami tworzenia oprogramowania.

Przecież w obu przypadkach nad tym samym systemem może pracować ten sam inżynier. Tyle że przy części pracy korzysta z dodatkowego narzędzia.

Za kilka lat to narzędzie może zmienić nasz sposób pracy bardziej niż dziś potrafię sobie wyobrazić. Tym bardziej chciałbym rozumieć, co z jego pomocą tworzę.

## Największym problemem nie jest AI, ale iluzja kompetencji

Jest coś dość zdradliwego w korzystaniu z coraz lepszych narzędzi. Po pewnym czasie człowiek zaczyna sobie przypisywać część tego, co tak dobrze wychodzi narzędziu.

Nie jest to zjawisko nowe.

Z kalkulatorem, arkuszem kalkulacyjnym czy programem graficznym jakoś łatwiej przychodzi nam oddzielenie obsługi narzędzia od znajomości matematyki, analizy finansowej czy projektowania. W IT zresztą też. Przeklikanie kilku opcji w systemie zarządzania bazą danych to dość skromne przygotowanie do projektowania baz.

AI jest jednak znacznie bardziej przekonująca.

Z modelem mogę sobie przecież porozmawiać. Dopytać, dlaczego proponuje akurat takie rozwiązanie, poprosić, żeby je uzasadnił, i dostać odpowiedź, która brzmi tak, jakby udzielił mi jej specjalista w tej dziedzinie.

I w którymś momencie może mi się wydawać, że skoro tak dobrze mi się z nim o tym rozmawia, to ja też się już na tym znam.

Przecież potrafię już komuś wytłumaczyć, dlaczego wybrałem taki model danych. W rozmowie o architekturze systemów rozproszonych swobodnie posługuję się pojęciami, które jeszcze niedawno sam musiałem sobie wyjaśnić z pomocą AI. Pamiętam argumenty, jakie mnie przekonały i potrafię je powtórzyć.

Mogę to wszystko mówić w najlepszej wierze.

Tylko skąd mam wiedzieć, ile mi jeszcze umknęło?

I tego się w całej tej rewolucji najbardziej obawiam. Mogę komuś pokazać całkiem przekonujący rezultat swojej pracy, chociaż sporą część pracy, przy której mógłbym się czegoś nauczyć, wykonał za mnie model.

Mogę być święcie przekonany, że już wiem, jak coś działa.

A czy rzeczywiście wiem?

Póki rozmawiamy o przykładzie, który wspólnie z modelem przeanalizowałem, idzie mi całkiem dobrze. A gdyby tak zmienić jedno z założeń? Czy nadal wybrałbym ten sam model danych? Co po zmianie kontraktu przestanie działać w aplikacji, którą ktoś napisał kilka lat temu? Jak się zabiorę za szukanie przyczyny błędu, jeżeli w wymaganiach nikt nawet nie wspomniał o takim przypadku?

Oczywiście znów mogę otworzyć okno rozmowy z modelem.

Wrócę wtedy do pytania, które już raz sobie zadałem. Skąd będę wiedział, o co tym razem zapytać, co sprawdzić samemu i po czym poznać, że dostałem sensowną odpowiedź?

Piszę o sobie, bo przecież każdy z nas kiedyś po raz pierwszy usłyszał o rzeczach, które dzisiaj wydają mu się oczywiste.

Z tym, że czegoś nie wiem, mogę sobie poradzić. Znacznie gorzej, jeżeli nawet nie przyjdzie mi do głowy, że mam się jeszcze czego uczyć, bo przecież model już mi wszystko wyjaśnił.

## Nie potrzebujemy powrotu do czasów, w których programista był kapłanem

Zdaję sobie sprawę, że po tym wszystkim, co napisałem, dość łatwo przypisać mi tęsknotę za czasami, kiedy programista miał w firmie ostatnie słowo.

Przez lata sami dbaliśmy o to, żeby programowanie uchodziło za zajęcie dla wtajemniczonych. Zdarzało nam się tłumaczyć dość proste rzeczy w taki sposób, że po rozmowie człowiek mógł mieć jeszcze wątpliwości, jak to działa, ale już żadnych co do tego, z jak wybitnym specjalistą miał do czynienia.

Ile przy okazji udało nam się utrącić całkiem sensownych pomysłów, bo nijak nie pasowały do naszej ulubionej architektury? A ile razy tak nas pochłonęło poprawianie wewnętrznej konstrukcji aplikacji, że zapomnieliśmy zapytać, jak się z niej korzysta?

Pod tym względem odrobina konkurencji ze strony AI chyba dobrze nam zrobi.

Ktoś, kto do tej pory musiał nas przekonywać, żebyśmy w ogóle zechcieli przyjrzeć się jego pomysłowi, może się dziś sam nauczyć podstaw, trochę poeksperymentować i przyjść do nas z działającym prototypem. O ile po drodze nie dojdzie do wniosku, że z tym akurat poradził sobie bez nas.

Być może przy okazji częściej będziemy musieli sobie odpowiedzieć na pytanie, co właściwie użytkownik będzie miał z tego, co tak pieczołowicie projektujemy.

Za przywilejem decydowania, komu wolno pisać programy, jakoś szczególnie nie tęsknię. Nie widzę też powodu, żeby z każdego projektu robić akademickie ćwiczenie z inżynierii oprogramowania.

Oprogramowanie powinno rozwiązywać problemy, a nie zaspokajać ambicje jego twórców.

Podejrzewam tylko, że z jednej skrajności dość łatwo będzie nam popaść w drugą.

Jeśli przesadzaliśmy z komplikowaniem aplikacji, to może teraz w ogóle ich nie projektujmy? Skoro nadużywaliśmy wzorców, po co wiedzieć, do czego służą? A że my, programiści, potrafiliśmy nadużywać swojej pozycji, to teraz każdy, kto ma dostęp do modelu, może z marszu przejąć naszą odpowiedzialność. Jakoś mi się to nie składa.

Nie potrzebujemy kultu inżynierów.

Potrzebujemy inżynierii.

## Przyszłość programowania będzie należała do ludzi, którzy rozumieją systemy

Znacznie bardziej niż to, czy za kilka lat będziemy jeszcze potrzebowali programistów, ciekawi mnie, czym ci programiści będą się zajmowali.

Podejrzewam, że coraz większą część naszej pracy zajmie ustalanie, co i jak zbudować, jak połączyć to z resztą systemu i jak sprawdzić, czy całość działa zgodnie z oczekiwaniami. A im bardziej złożony będzie system, tym trudniej będzie nam nad nim zapanować.

Nadal przyda mi się znajomość języka, w którym powstała aplikacja, i frameworka, z którego korzysta. Kiedy przyjdzie mi ustalić, dlaczego działa inaczej niż się spodziewałem, dobrze będzie wiedzieć, co się dzieje w bazie danych, w sieci, w systemie operacyjnym i w pozostałej części infrastruktury. Zwłaszcza jeżeli to ja mam zdecydować, co z tym fantem zrobić.

Znacznie mniej pewien jestem tego, ile z tej pracy będę wykonywał osobiście.

Jeżeli dziś chętnie zlecam modelowi czynność, na którą sam musiałbym poświęcić część dnia, to dlaczego za jakiś czas miałbym mu nie zlecić całego zadania? Zapewne w jednym projekcie będzie też pracowało kilku agentów, którzy coraz rzadziej będą potrzebowali naszej pomocy.

Z mojego punktu widzenia dość wygodna perspektywa.

Dopóki nie przyjdzie mi ustalić, na co właściwie każdemu z tych agentów pozwolić.

Które zmiany może zatwierdzić sam? Przy których wymagam, żeby ktoś jeszcze je przejrzał? Kto połączy efekty pracy kilku agentów i sprawdzi, czy całość spełnia wymagania? A kiedy za jakiś czas wrócimy do projektu, po czym poznamy, co się zmieniło i dlaczego ktoś się na tę zmianę zgodził?

Ot, całkiem znajome pytania z zakresu inżynierii oprogramowania.

Tyle że kiedy kolejne zmiany pojawiają się w repozytorium szybciej, mniej mamy czasu na szukanie odpowiedzi. Tym bardziej przydałoby się je znać zawczasu.

Obawiam się więc, że mówiąc o znajomości AI, bardzo szybko przestaniemy mieć na myśli samą umiejętność obsługi konkretnego narzędzia. Chciałbym wiedzieć, jak z niego korzystać, kiedy poza mną nad projektem pracuje cały zespół, a firma ma swoje zasady wprowadzania zmian.

Ktoś przecież musi umieć opisać zadanie, wyznaczyć granice zmian, ustalić kontrakty i sprawdzić rezultat. Trzeba też zadbać o to, żebyśmy za jakiś czas nadal wiedzieli, jak działa nasz system i dlaczego działa akurat tak.

Trzeba też będzie umieć powiedzieć modelowi, żeby zostawił dany fragment w spokoju, bo jego propozycja narusza jedno z założeń architektonicznych.

Albo że na razie nie potrzebujemy tego wzorca, bo przy tym, co aplikacja ma dziś robić, dokładanie kolejnej abstrakcji zwyczajnie się nie opłaca.

Albo że owszem, w ten sposób spełnimy wymaganie, tyle że musielibyśmy zmienić sposób przetwarzania danych, a na to akurat nie możemy sobie pozwolić.

Gdybym te same uwagi zgłosił koledze w trakcie przeglądu kodu, czy komukolwiek przyszłoby do głowy, że właśnie bronię jakiegoś dogmatu?

## Prawdziwa przewaga nie polega na tym, że potrafisz napisać kod bez AI

Swoją drogą, kiedy czytam, ile programista powinien umieć zrobić bez pomocy AI, zaczynam się zastanawiać, z czego jeszcze, dla udowodnienia własnych kompetencji, wypadałoby zrezygnować. I czy znajomość biblioteki standardowej mam potwierdzić, wymieniając z pamięci wszystkie jej funkcje.

Z jednej strony dowiaduję się, że wiedza techniczna przestała mi być potrzebna, z drugiej, że najlepiej byłoby, gdybym nadal wszystko pisał ręcznie. Jakoś trudno mi się odnaleźć w którejkolwiek z tych ról.

Jeżeli mogę sobie oszczędzić część powtarzalnej pracy i dzięki temu wreszcie zabrać się za projekt, na który wcześniej nie miałem czasu, to chętnie z tej możliwości skorzystam.

A gdyby ktoś po wszystkim policzył, jaki procent kodu wpisałem do edytora osobiście, chętnie bym się dowiedział, co mu z tych obliczeń wyszło. Poza procentem oczywiście.

Całkiem możliwe, że tą metodą najlepszy programista w zespole przegrałby z juniorem. W czasie, kiedy junior pisał kod, jego starszy kolega ustalał z resztą zespołu, jak podzielić odpowiedzialność między moduły, uzgadniał kontrakty i sprawdzał, czym ryzykujemy, wprowadzając zmianę. Później jeszcze zajrzał do tego, co napisali pozostali, łącznie z agentami AI.

Którą z tych czynności miałby sobie darować, żeby poprawić wynik?

I przy której właściwie przestał być programistą?

Mnie by znacznie bardziej interesowało, dlaczego akurat to postanowił zbudować, skąd pomysł, żeby zrobić to w taki sposób, i czy zdawał sobie sprawę z konsekwencji.

Przy czym korzystanie z AI akurat bym mu doradzał.

Zastrzegłbym sobie jedynie przyjemność porozmawiania z nim o kilku decyzjach, za które wziął odpowiedzialność.

Choćby o tym, dlaczego zrezygnował ze wzorca, który mnie na pierwszy rzut oka wydawał się tu całkiem przydatny.

Być może po tej rozmowie sam zacznę się zastanawiać, po co chciałem mu skomplikować dość proste rozwiązanie.

A może usłyszę, że jeszcze nie wie i musi to sprawdzić.

Przyznam, że bardzo sobie cenię taką odpowiedź. Szczególnie u ludzi, którzy później rzeczywiście sprawdzają.

## Pytanie, które powinniśmy sobie zadawać

Zastanawiam się czasem, co miałbym odpowiedzieć na pytanie, czy AI zastąpi programistów, gdyby wolno mi było odpowiedzieć tylko „tak” albo „nie”.

Bo jeżeli pytający ma na myśli część czynności, za które do tej pory płacił programiście, to trochę się z tym pytaniem spóźnił. Część już wykonuje model. Przy innych ten sam programista z pomocą AI potrafi dziś zrobić znacznie więcej. Co za tym idzie, inaczej będziemy się dzielili pracą i innych umiejętności będziemy w zespole potrzebowali.

Podejrzewam, że po takiej odpowiedzi nadal nie wiedziałby, czy ma mnie zatrudnić.

Na jego miejscu spróbowałbym się przede wszystkim dowiedzieć, czy człowiek, którego zamierzam zatrudnić, rozumie, co właśnie z pomocą modelu zbudował.

Poprosiłbym o prześledzenie drogi, jaką dane przebywają w aplikacji i o wyjaśnienie, skąd się wziął pomysł, żeby je w ten sposób przechowywać. Chętnie zobaczyłbym też fragment, w którym model źle zrozumiał wymaganie. Po czym programista to poznał? Jak sprawdził poprawkę? Co jeszcze zostało mu do sprawdzenia przed wdrożeniem i od czego zacznie, jeżeli na produkcji aplikacja zachowa się w sposób, którego obaj nie przewidzieliśmy?

Taką rozmowę mógłbym odbyć z klientem, pracodawcą albo z człowiekiem, który kieruje zespołem. I w każdej z tych rozmów wypadałoby jeszcze ustalić, za co właściwie odpowiadam.

Czy akurat w tym fragmencie kodu pomógł mi Claude, Codex albo Gemini, czy też napisałem go sam, ma dla mnie drugorzędne znaczenie.

Chciałbym natomiast umieć wyjaśnić człowiekowi, który zamierza z tego programu korzystać, na jakiej podstawie uważam, że w jego przypadku może na nim polegać.

Gdyby ten człowiek oczekiwał ode mnie znajomości wszystkich wzorców projektowych i każdej technologii, z którą przyjdzie mi pracować, miałbym spory problem. Zresztą on ze mną też, gdybym w każdym jego projekcie upierał się przy architekturze heksagonalnej, DDD, CQRS i mikroserwisach.

Oczekiwanie, że potrafię sam przeanalizować problem, dowiedzieć się tego, czego jeszcze nie wiem, i uzasadnić podjęte decyzje, wydaje mi się za to całkiem rozsądne.

Zdarza się przecież, że człowiek doskonale rozumie problem, z którym próbuje sobie poradzić, a dopiero później dowiaduje się, że rozwiązanie ma swoją nazwę i od lat figuruje w katalogu wzorców. Z nieznaną technologią też można się zapoznać, zajrzeć do dokumentacji i sprawdzić jej ograniczenia. Podobnie mogę zlecić modelowi napisanie większości kodu i doskonale wiedzieć, jak działa każda istotna część aplikacji.

Mogę też w tym samym czasie wygenerować tysiące linijek i mieć spory kłopot z wyjaśnieniem choćby jednej istotnej decyzji, którą po drodze zaakceptowałem.

I tego akurat po liczbie linijek nikt nie pozna.

## Nie chodzi o obronę starego świata

Przy okazji chciałbym sobie zastrzec prawo do niezgadzania się z autorami nawet bardzo popularnych książek o programowaniu. Z tego, że ktoś przed laty napisał dobrą książkę, wcale nie wynika, że do końca życia mam robić wszystko tak, jak mi w niej zalecił.

Z części przyzwyczajeń chętnie zrezygnuję. Przyjrzałbym się też temu, ile czasu poświęcamy dziś na czynności, które kiedyś miały swoje uzasadnienie, a teraz być może wykonujemy już tylko z rozpędu. Zwłaszcza kiedy ten sam efekt można osiągnąć szybciej i w zupełnie inny sposób.

Sam zresztą przed chwilą do tego namawiałem.

Trochę mnie tylko bawi, że wytykając dziś komuś, co bez sensu skomplikował w projekcie, korzystamy z tej samej wiedzy, którą przy okazji proponuje się wyrzucić do kosza.

Z opisywaniem problemu modelowi mam podobnie. Nieraz bardzo bym chciał, żeby w chwili, w której potrafię już komuś dokładnie wytłumaczyć, z czym mam problem, było równie oczywiste, jak go rozwiązać.

Programowanie zajmowało nas przecież również po zamknięciu edytora, nawet kiedy cały kod wpisywaliśmy do niego osobiście. Z samej znajomości składni niewiele dało się wywnioskować o doświadczeniu programisty. Podobnie z liczbą wzorców w projekcie i tym, ile w nim było inżynierii.

Dzisiaj prototyp mogę mieć po kilku godzinach. Na integrację wystarczy mi czasem jeden dzień. Bywa, że sam jestem w stanie zautomatyzować pracę, którą jeszcze do niedawna wykonywało kilka osób.

Z czego się zresztą bardzo cieszę.

Tylko w jaki sposób z tego, że potrafię uruchomić model i zaakceptować to, co mi zaproponował, miałoby wynikać, że nauczyłem się projektować systemy?

Gdybym kupił profesjonalny aparat, zapewne niewielu fotografów uznałoby mnie z tego powodu za kolegę po fachu. Z dostępem do sprzętu diagnostycznego i umiejętnościami diagnosty sprawa wydaje się jeszcze bardziej oczywista.

Dostęp do modelu, który potrafi pisać kod, bardzo mi się przyda, kiedy zechcę się czegoś nauczyć. A jeżeli już się na czymś znam, pozwoli mi znacznie szybciej uporać się z pracą.

Tylko łatwo się przy tym pomylić w ocenie, ile z tego wszystkiego umiem już sam.

## Na koniec: kto tak naprawdę programuje?

Być może za kilka lat większość kodu w typowych aplikacjach będzie generowana przez modele. Być może programista będzie częściej definiował zachowania, kontrakty i ograniczenia niż bezpośrednio implementował kolejne komponenty. Być może zmieni się nawet sposób, w jaki będziemy rozumieć samą czynność programowania.

Nie widzę powodu, żeby się przed tym bronić.

Jednak niezależnie od tego, jak bardzo zmieni się techniczna strona wytwarzania oprogramowania, pozostanie jedna fundamentalna kwestia: ktoś musi rozumieć, po co dany system powstaje i jakie konsekwencje ma jego działanie.

Ktoś musi umieć odróżnić rozwiązanie problemu od wygenerowania odpowiedzi, która tylko wygląda jak rozwiązanie.

Ktoś musi rozumieć, że decyzje technologiczne mają konsekwencje wykraczające poza chwilę, w której zostały podjęte.

Ktoś musi wiedzieć, kiedy warto zastosować wzorzec projektowy, kiedy z niego zrezygnować, kiedy uprościć architekturę, a kiedy właśnie jej brak stanie się największym problemem.

I ktoś musi za to wszystko odpowiadać.

Nie jestem przeciwnikiem AI w programowaniu. Jestem przeciwnikiem udawania, że narzędzie zastąpiło kompetencje potrzebne do odpowiedzialnego korzystania z niego.

Nie bronię dogmatycznego Clean Code. Bronię sensu czytelnego i zrozumiałego oprogramowania. Nie bronię bezrefleksyjnego SOLID-u. Bronię świadomego zarządzania odpowiedzialnościami. Nie bronię stosowania wzorców dla samego ich stosowania. Bronię wiedzy, która pozwala je rozpoznać jako przydatne lub zbędne w konkretnym przypadku.

I nie bronię programistów przed AI.

Bronię inżynierii przed przekonaniem, że skoro dzisiaj każdy może wygenerować kod, to każdy automatycznie potrafi zaprojektować system.

Bo być może nadszedł moment, w którym przestaniemy pytać, kto napisał kod.

I zaczniemy pytać, kto naprawdę rozumie to, co właśnie zostało zbudowane.
