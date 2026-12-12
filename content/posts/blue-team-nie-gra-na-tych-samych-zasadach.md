---
date: 2026-12-12T18:36:22+01:00
description: 'O wyciekach danych, agentach AI i pytaniu, na które coraz trudniej odpowiedzieć: jak właściwie mamy się bronić?'
draft: false
pgp_key_fingerprint: 9670 B378 988E 18A5 B30E 75D7 5CDE 946A 4160 C229
pgp_signature: |
  -----BEGIN PGP SIGNATURE-----

  iQJoBAABCABSFiEElnCzeJiOGKWzDnXXXN6UakFgwikFAmsdkYEbFIAAAAAABAAO
  bWFudTIsMi41KzEuMTIsMCwzGBxkb21pbmlrQGxhYnVkemluc2tpLmNvbQAKCRBc
  3pRqQWDCKTEAD/9nKhNe7Fk3cs1iwBIP8I6lgLV1TrQd9hRyRorG10Ey1jN3r4ZF
  UoNgWa/Fjp3uB+QAHtOLcmxIbhlaQXPJVMg5iCm5KPtDAap0a0gEkF2l8PAzkv/Q
  eHOoowBmK7KHdjTI+KhP+lNFtUdI28HoXpMST8h23I3LGc6L7elLoHKtlLAVzxlS
  jIizLJWqAfa9tEamW7tEmXHZw6ME6gOBF44UjiRRKcPRI8gXmH0ehIROP4OqXbrH
  JNEIJ+6Ji/ayTd2qW79bu0ActinqD1nm5f/7HsEFxRwlcKVr1Pn/TkQ85jpc//ri
  1779Su1+p5TX7gJwHvJZnoGETgrw+qS/SqzXfJ4bI4g1Ny/pD/FfGCtKNmDeC0NJ
  BI0oh4xCQvDUE7kKN6CDpEmA1WOsRkF4+aLixwIg8DNPpHGrlP73ZCx8YS0Lzj6m
  lD+EAYLZeShKKW6r+Wp4jBkPBB/YvvgINpZpbnzK98DPNLT6K4dnR1TCg+s+10Lx
  y18Y8koH2Jb/4/gxgk5AK4LyUyrXoQPW7UMWmNG0C/h6CCfhfjx70r1I+WIkVj/G
  y8GoM7/reoCqK1D86z5M4FL++HZEDcB9iutCN7Wt1rebHARH1ykXeCaV9/xAL10e
  Z6HCCCIdmZZp47yyJyrZ1v6JpOH3+WxC2wxilHeTh3p20oDBr9Ek5vkf6g==
  =+88l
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

Nie ma tygodnia, żebym nie czytał o kolejnym wycieku danych. I coraz częściej łapię się na tym, że w zdaniu, które właśnie napisałem, najbardziej przeszkadza mi słowo „kolejnym”.

Od jakiegoś czasu prowadzę DataLeakTracker. Przy okazji każdego takiego wycieku próbuję się dowiedzieć, co właściwie wyciekło i od kogo. Z tym „od kogo” bywa zresztą dość zabawnie, o ile w ogóle można tu mówić o czymś zabawnym. Mogę przecież nigdy w życiu nie słyszeć o firmie, z której ktoś właśnie ukradł moje dane.

Wystarczy, że słyszała o niej firma, której te dane podałem.

Czytam więc komunikaty jednej i drugiej, porównuję daty, sprawdzam źródła i próbuję ustalić, ilu osób dotyczy incydent. Nie widzę powodu, żeby przy okazji powielać każdą sensację, która pojawiła się w internecie, a tym bardziej żeby publikować bazy z cudzymi danymi.

Czasem wyciekają adresy e-mail i numery telefonów. Innym razem adresy zamieszkania, numery PESEL, dokumenty czy informacje finansowe. Firma albo instytucja, z której wyciekły dane, zapewnia, że wyjaśnia sprawę i wdraża odpowiednie procedury. Zanim zdąży ją wyjaśnić, ja już czytam podobny komunikat na stronie innej firmy.

Przeraża mnie, że zaczynam się do tego przyzwyczajać.

Mogę sobie zawodowo zajmować się bezpieczeństwem, pilnować dostępu do własnych kont i poświęcić dowolną ilość czasu na zabezpieczanie swojej infrastruktury. Chętnie się natomiast dowiem, w jaki sposób mam zabezpieczyć swój PESEL w bazie danych firmy, o której istnieniu dowiedziałem się z zawiadomienia o wycieku.

## Kto mi pozwoli sprawdzić, czy moje dane są bezpieczne?

Przypuśćmy, że wiem, w której firmie znajdują się moje dane, wiem, z jakiego systemu korzysta ta firma, i mam dość konkretne podejrzenia co do bezpieczeństwa tego systemu. Czy mogę sobie usiąść wieczorem przy komputerze i sprawdzić, czy mam rację?

No właśnie.

Gdyby dla odmiany ktoś wpadł na pomysł, żeby w ten sposób sprawdzić bezpieczeństwo systemu, za który ja odpowiadam, to też chciałbym wiedzieć, kto mu na to pozwolił i na co konkretnie się z nim umówił. Zwłaszcza gdyby w trakcie sprawdzania użytkownicy stracili możliwość pracy.

I tu mam pewien kłopot z narzekaniem na procedury, bo sporą część tych, na które mógłbym sobie teraz ponarzekać, sam bym wprowadził.

Chciałbym chociażby wiedzieć, co może przestać działać po zmianie konfiguracji na produkcji i jak zamierzamy przywrócić poprzednią konfigurację, gdyby się okazało, że jednak nie przewidzieliśmy wszystkiego. W zależności od organizacji trzeba jeszcze uzasadnić przed zarządem wydatek na testy, uzgodnić ich zakres, uzyskać zgodę komitetu zmian i udokumentować, co się zrobiło. Do tego dochodzą audyty, szkolenia, certyfikacja, RODO, ISO 27001.

Człowiek, który zamierza te dane ukraść, może sobie darować całą tę korespondencję.

Oczywiście mógł ją sobie darować również dawniej. Zastanawia mnie, ile czasu musiałby wtedy poświęcić na sprawdzenie swoich przypuszczeń i ile z tego czasu dzisiaj może spokojnie przespać.

## Co się dzieje po naciśnięciu Enter?

Jakiś czas temu, pisząc o script kiddie, pozwoliłem sobie na odrobinę złośliwości. Napisałem, że kiedyś przynajmniej trzeba było umieć rozpakować ZIP-a.

Pomyślałem o tym tekście, kiedy czytałem materiały dotyczące ARTEX.

Z gotowego skryptu czy exploita mógł korzystać człowiek, który nie miał pojęcia, dlaczego ten kawałek kodu działa. Interesuje mnie jednak sytuacja, w której skrypt skończył pracę, wypisał na ekranie kilka informacji i człowiek siedzący przed monitorem miał mniej więcej takie samo pojęcie o tym, co z nimi zrobić, jak o kodzie, który przed chwilą uruchomił.

Otóż tę część pracy też można już komuś zlecić.

ARTEX jest platformą do autonomicznych testów penetracyjnych. Korzysta z zewnętrznych modeli językowych i narzędzi używanych przez pentesterów. Po określeniu celu przez operatora agenci mogą sami zaplanować pracę, przeprowadzić rozpoznanie i sprawdzić podatności. Najciekawsze dla mnie jest to, że agent może sam zinterpretować wynik i na tej podstawie zdecydować, co zrobi dalej. Nie musi czekać, aż człowiek przeczyta wynik i wyda następne polecenie.

5 listopada 2026 roku CERT-EU opublikował ostrzeżenie dotyczące kampanii, w których różne grupy wykorzystywały ARTEX. Tego samego dnia Check Point Research opisał przypadki, w których udział operatora po wyznaczeniu celu był już minimalny.

W opracowaniu Check Point pojawiają się dwie liczby. Badacze znaleźli 2557 systemów, na których działały lub wcześniej działały panele ARTEX. W chwili badania 1608 z nich było aktywnych i publicznie dostępnych.

Gdybym chciał na tej podstawie dopisać do DataLeakTrackera choćby jeden wyciek, miałbym problem. Wiem, ile znaleziono paneli. Nadal nie wiem, do ilu systemów się włamano, ile prób zakończyło się niepowodzeniem i ile razy ktoś musiał usiąść przy komputerze i poprawić to, co agent zdążył zrobić pod jego nieobecność.

Chętnie poznałbym te liczby. Chociaż gdyby się okazało, że doświadczony pentester poradził sobie z jakimś zadaniem znacznie lepiej od agenta, to jakoś szczególnie by mnie to nie uspokoiło. Spodziewałbym się zresztą, że sobie poradzi.

Bardziej mnie interesuje, jak z tym samym zadaniem poradziłby sobie bohater mojego poprzedniego tekstu, gdyby po zakończeniu pracy skryptu mógł jeszcze skorzystać z pomocy agenta.

## A co właściwie może zrobić Blue Team?

Najprościej byłoby odpowiedzieć, że my też możemy sobie tę pracę zautomatyzować. Zresztą już to robimy. AI pomaga nam analizować logi, łączyć ze sobą zdarzenia z różnych systemów, wychwytywać anomalie, szukać podatności i reagować na incydenty.

Zastanawiam się tylko, jakie uprawnienia byłbym gotów nadać takiemu agentowi na produkcji.

Mogę mu zlecić przeanalizowanie logów i sprawdzić, czy wnioski, do których doszedł, mają sens. A gdybym chciał, żeby od razu zareagował? Załóżmy, że agent uznał aktywność na koncie uprzywilejowanym za podejrzaną. Czy pozwolę mu samodzielnie zablokować to konto, jeżeli od niego zależy działanie usługi?

Jeżeli każę mu czekać na moją decyzję, to jak szybko jestem w stanie ją podjąć? A jeżeli pozwolę mu działać od razu i okaże się, że się pomylił, kto będzie przywracał usługę do życia?

Przy okazji chętnie bym się dowiedział, dlaczego do działania tej usługi w ogóle potrzebne jest konto z takimi uprawnieniami.

Od tego zacząłbym rozmowę o automatyzacji obrony. Wybór modelu językowego do analizy logów może chwilę poczekać.

Możemy mieć przeszkolonych ludzi, drogie oprogramowanie klasy enterprise i świeżo odebrany certyfikat, a przy okazji od lat utrzymywać dostęp, którego już dawno nikt nie potrzebuje. Ciekaw jestem, ile czasu zajęłoby nam ustalenie, co przestanie działać, jeżeli ten dostęp dzisiaj odbierzemy. To pytanie zadałbym również dzień po pomyślnie zakończonym audycie.

## Po co nam te dane?

W komunikacie dotyczącym ARTEX CERT-EU zaleca ograniczenie liczby systemów dostępnych z internetu, pilne instalowanie aktualizacji, stosowanie MFA, kontrolę aktywności kont uprzywilejowanych, monitoring i analizę podatności.

Z całej tej listy najchętniej zatrzymałbym się przy pierwszym punkcie. Żeby ograniczyć liczbę systemów dostępnych z internetu, wypadałoby wiedzieć, ile ich mamy. A jeżeli interesuje mnie bezpieczeństwo moich danych, do tej listy muszę jeszcze dopisać systemy dostawców, z którymi zintegrowała się firma, której powierzyłem dane. I tak wróciłem do firmy, o której istnieniu nie miałem pojęcia.

Mogę kupić kolejnego EDR-a, zatrudnić jeszcze jednego specjalistę i nadal przy projektowaniu najzwyklejszej tabeli w bazie danych dołożyć sobie i temu człowiekowi pracy na najbliższych kilka lat.

Wystarczy, że dodam kolumnę PESEL.

Załóżmy, że bez tego numeru nie da się załatwić sprawy, z którą przyszedł do nas klient. Rozumiem, dlaczego muszę go dzisiaj od klienta dostać. Dużo mniej oczywiste jest dla mnie, z jakiego powodu miałbym go jeszcze mieć, kiedy ten sam klient przyjdzie do mnie po kilku latach w zupełnie innej sprawie.

Jeżeli muszę go przez ten czas przechowywać, chciałbym wiedzieć, do kiedy. A potem chętnie zajrzałbym do bazy dzień po upływie tego terminu.

Bo gdybym znalazł tam swój PESEL, to przyznam szczerze, że średnio interesowałoby mnie, jak dobrze firma opisała w procedurze jego usuwanie.

I tu wracam do pytania, z którym siadałem do pisania tego tekstu. Jak mamy dotrzymać kroku komuś, kto może zlecić agentom całą noc pracy, skoro w razie pomyłki sami możemy unieruchomić usługę, której mamy pilnować? Po drugiej stronie nikt nie musi się z takiej pomyłki tłumaczyć.

Prowadząc DataLeakTracker, mogę wrócić do opisanego wcześniej incydentu, uzupełnić informacje, sprostować to, co się nie potwierdziło, i dopisać, że firma usunęła podatność. Dobrze, że ją usunęła. Zastanawiam się tylko, co właściwie miałbym dopisać w sprawie danych, które ktoś zdążył sobie wcześniej skopiować.

I chyba dlatego tak mnie uwiera to „kolejnym”. Ja już siedzę nad następnym wpisem. Człowiek, o którego danych pisałem w poprzednim, nadal ma ten sam PESEL.
