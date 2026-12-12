---
date: 2026-12-12T18:36:22+01:00
description: 'O wyciekach danych, agentach AI i pytaniu, na które coraz trudniej odpowiedzieć: jak właściwie mamy się bronić?'
draft: false
pgp_key_fingerprint: 9670 B378 988E 18A5 B30E 75D7 5CDE 946A 4160 C229
pgp_signature: |
  -----BEGIN PGP SIGNATURE-----

  iQJoBAABCABSFiEElnCzeJiOGKWzDnXXXN6UakFgwikFAmsdjosbFIAAAAAABAAO
  bWFudTIsMi41KzEuMTIsMCwzGBxkb21pbmlrQGxhYnVkemluc2tpLmNvbQAKCRBc
  3pRqQWDCKarkD/9TinbmoGRrMZXeUA9O8emSmK9mrrt307Nzcnt25B6XyLri1Q1P
  LQlDaIGbJLKbGO6U2Wv/aTAf3D2prd8WffYcqe1f5bc0PYUpxsCDgadZotdGUaoq
  phO3sA4lbrPG0aBB7vPVmLDf5T8wR46f/exb/YMk2EZU2SGLr8Js1eZN+iptziC2
  Hr9AqnEqiiuj+Vw22x5JYlsBjdpdctt0GHhGyaD++dTTSWRPgiY7F4N5PdN+Gxnm
  6r4m6/HaHXL1zT7LcmU7YZZxE643KPrqRvZDcU8MHvQ8XffxobaWH2BBDcAmeO46
  KgYLFD67udaBg79Y6EmZxbnmL7Mqds5oTdkgKclxSEyMkMoxgc8u4dhDvMnAK4hC
  GW3SchilCmD5a4Y1De+nbtgAzUvsqIzJl0pMAQNSFJ/wMYm0IXhwW0KhrLkOKqGY
  zzKNU4F/WwEq96jwoJtVbKVwgSrUN7TTjKWQmPmqhjEPgtRK3zRhchmYT223590n
  ug/FwL1ZLArcW86DFlsNnL96VyAkXn8xnvTy2jYHC/jS7gCBgmUxsxV1uvT1NNta
  DLRBvBWzkA04CuknIfbJ+APYrTmADRo0wjJVYQXhgr8Uia+z31m1BUY3nhsJisSf
  8kQ8zkAGhuNXUV3Rst/kITYXq7pB97YYwFYTVQdC2d1XaiisOInigdtIxw==
  =qyfz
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

Od jakiegoś czasu prowadzę DataLeakTracker. Zbieram informacje o wyciekach, sprawdzam źródła i próbuję ustalić, co właściwie się wydarzyło, komu skradziono dane i ilu osób to dotyczy. Sensacyjnych doniesień jest w internecie pod dostatkiem. Nie widzę powodu, żeby je powielać, a tym bardziej żeby publikować bazy z cudzymi danymi.

Czasem wyciekają adresy e-mail i numery telefonów. Innym razem adresy zamieszkania, numery PESEL, dokumenty czy informacje finansowe. Firma albo instytucja, z której wyciekły dane, zapewnia, że wyjaśnia sprawę i wdraża odpowiednie procedury. Zanim zdąży ją wyjaśnić, ja już czytam podobny komunikat na stronie innej firmy.

Przeraża mnie, że zaczynam się do tego przyzwyczajać.

Równie dobrze w którejś z tych baz mogą się znaleźć moje dane. Ktoś może się dostać na moje konto albo włamać do systemu, z którego korzystam. Fakt, że zawodowo zajmuję się bezpieczeństwem, niewiele mi pomoże, jeżeli mój PESEL wycieknie z bazy, do której sam nigdy nie miałem dostępu.

Jak my się właściwie mamy przed tym bronić?

## Nierówna walka

Gdybym chciał sprawdzić, czy da się włamać do systemu, za którego bezpieczeństwo odpowiadam, musiałbym najpierw ustalić, co wolno mi przetestować, i uzyskać na to zgodę.

Człowiek, który chce się do tego samego systemu włamać, może zacząć od razu.

Mnie akurat odpowiada to, że zanim ktoś zacznie eksperymentować na środowisku produkcyjnym, musi się zastanowić, co przy okazji może przestać działać. Sam chciałbym wiedzieć, jakie uprawnienia ma ten człowiek, co zamierza zmienić i kto weźmie za to odpowiedzialność. Zwłaszcza gdybym miał później tłumaczyć użytkownikom, dlaczego nie mogą pracować.

Tyle że po naszej stronie, po stronie Blue Teamu, ktoś jeszcze musi uzasadnić przed zarządem wydatek na testy, uzyskać zgodę komitetu zmian, udokumentować, co zrobiliśmy, i przygotować raport. Dochodzą do tego szkolenia, audyty, certyfikacja, wymagania RODO i normy ISO 27001.

Przestępca może mieć dość mgliste pojęcie o tym, jak zbudowaliśmy naszą infrastrukturę. Wystarczy, że znajdzie w niej jeden słaby punkt. Jeżeli dzisiaj mu się nie uda, spróbuje jutro. Za ewentualny przestój na produkcji też będziemy się tłumaczyli my.

Tak było na długo przed pojawieniem się modeli językowych. Zmienia się za to koszt kolejnych prób i ilość czasu, jaką atakujący musi im osobiście poświęcić.

## Ile pracy można zlecić agentowi?

Do niedawna, kiedy ktoś mówił o automatyzacji ataków, myślałem głównie o skryptach, gotowych exploitach i narzędziach wykonujących to, co ktoś wcześniej w nich zaprogramował. W przypadku agentów AI część decyzji o tym, co zrobić dalej, podejmuje model językowy na podstawie wyników poprzednich działań.

Weźmy taki ARTEX. To platforma do autonomicznych testów penetracyjnych. Korzysta z zewnętrznych modeli językowych i narzędzi, którymi posługują się pentesterzy. Operator określa cel, a agenci mogą sami podzielić pracę na etapy, przeprowadzić rozpoznanie, sprawdzić podatności i przeanalizować wyniki.

Łatwo sobie wyobrazić, ile czasu może w ten sposób zaoszczędzić zespół pentesterów. Z tej samej oszczędności czasu korzystają też przestępcy.

5 listopada 2026 roku CERT-EU opublikował ostrzeżenie o kampaniach, w których różne grupy wykorzystywały ARTEX. Tego samego dnia Check Point Research opisał kampanie, w których po wyznaczeniu celu operator miał już niewiele do zrobienia. Znaczną część pracy agenci wykonywali samodzielnie.

Badacze Check Point znaleźli 2557 systemów, na których działały lub wcześniej działały panele ARTEX. W chwili badania 1608 z nich było aktywnych i publicznie dostępnych.

Z tych liczb nie dowiemy się, ile osób padło ofiarą ataków ani do ilu systemów udało się włamać. Widać za to, że etap pojedynczych eksperymentów mamy już za sobą.

Chętnie dowiedziałbym się, ile prób podjęli ci agenci, ile razy się pomylili i jak często operator musiał po nich poprawiać. Pełnego bilansu nie znamy. Nie mam też powodu zakładać, że każdy agent poradzi sobie równie dobrze jak doświadczony pentester.

Tylko czy musi?

Ktoś, kto do tej pory nie potrafił samodzielnie zaplanować i przeprowadzić większego rozpoznania, może dziś zlecić część tej pracy agentom. Nadal może mu się nie udać. Mnie interesuje, ile takich osób w ogóle podjęłoby próbę, gdyby musiały poświęcić na nią tyle czasu i zdobyć tyle doświadczenia co jeszcze kilka lat temu.

## A co właściwie może zrobić Blue Team?

Najprościej byłoby odpowiedzieć, że my też możemy sobie tę pracę zautomatyzować. Zresztą już to robimy. AI pomaga nam analizować logi, łączyć ze sobą zdarzenia z różnych systemów, wychwytywać anomalie, szukać podatności i reagować na incydenty. Spodziewam się, że będziemy z tej pomocy korzystali coraz częściej.

Zastanawiam się tylko, jakie uprawnienia byłbym gotów nadać takiemu agentowi na produkcji.

Mogę mu zlecić przeanalizowanie logów i sprawdzić, czy wnioski, do których doszedł, mają sens. A gdybym chciał, żeby od razu zareagował? Załóżmy, że agent uznał aktywność na koncie uprzywilejowanym za podejrzaną. Czy pozwolę mu samodzielnie zablokować to konto, jeżeli od niego zależy działanie usługi?

Jeżeli każę mu czekać na moją decyzję, to jak szybko jestem w stanie ją podjąć? A jeżeli pozwolę mu działać od razu i okaże się, że się pomylił, kto będzie przywracał usługę do życia?

Właśnie w tym miejscu kończy się dla mnie podobieństwo między automatyzacją ataku a automatyzacją obrony. Mnie obchodzi, czy po mojej interwencji system będzie jeszcze działał. Człowieka, który próbuje się do niego włamać, może to zupełnie nie interesować.

Czasami mam wrażenie, że dużo łatwiej przychodzi nam wykazanie, że spełniliśmy wszystkie wymagania, niż ustalenie, czy potrafimy sobie poradzić w takiej sytuacji. Możemy mieć certyfikat, pozytywny wynik audytu, przeszkolonych ludzi i drogie oprogramowanie klasy enterprise. A potem okazuje się, że ktoś miał dostęp, którego nigdy nie powinien był dostać, wystawiliśmy źle zabezpieczony interfejs albo nie zainstalowaliśmy poprawki.

Chciałbym wiedzieć, jak długo taki dostęp mógłby u nas pozostać niezauważony. To pytanie zadałbym również dzień po pomyślnie zakończonym audycie.

## Po co nam te dane?

W komunikacie dotyczącym ARTEX CERT-EU zaleca ograniczenie liczby systemów dostępnych z internetu, pilne instalowanie aktualizacji, stosowanie MFA, kontrolę aktywności kont uprzywilejowanych, monitoring i analizę podatności.

Czytam te zalecenia i próbuję sobie przypomnieć, od ilu lat je znam.

A teraz spróbujmy ustalić, ile właściwie mamy systemów, co od czego zależy, z iloma dostawcami się integrujemy i do jakich danych każdy z nich ma dostęp. Każdej z tych integracji trzeba później pilnować. Im więcej mamy takich zależności, tym trudniej nadążyć z aktualizacjami i sprawdzić, czy po drodze czegoś nie przeoczyliśmy.

Możemy kupić kolejnego EDR-a i zatrudnić jeszcze jednego specjalistę. Mnie jednak przy okazji kolejnych wycieków coraz częściej zastanawia coś, o co sam powinienem pytać już w trakcie projektowania systemu.

Po co nam w ogóle ten PESEL w bazie?

Być może był nam potrzebny do załatwienia konkretnej sprawy. W porządku. Sprawę załatwiliśmy. Jak długo jeszcze musimy go przechowywać i co się z nim stanie, kiedy ten czas minie?

Z perspektywy człowieka projektującego bazę danych to jedno pole w tabeli. Z perspektywy człowieka, którego dane właśnie wyciekły, ma dość istotne znaczenie, czy to pole w dniu wycieku było jeszcze wypełnione.

## I co dalej?

Dobrze zaprojektowana infrastruktura i kompetentny zespół potrafią ograniczyć ryzyko, wykryć atak i zmniejszyć rozmiary szkód. W przeciwnym razie trudno byłoby mi znaleźć sens w tym, czym się zajmuję.

Tyle że po jakimś czasie o wycieku przestajemy mówić. My zajmujemy się następnym incydentem, a człowiek, którego dane ktoś skopiował, nadal ma ten sam PESEL. Kopie bazy też przecież nie znikają z chwilą, w której firma kończy analizę incydentu.

I kiedy wracam do DataLeakTrackera, żeby opisać następny przypadek, wraca do mnie pytanie, na które coraz trudniej mi odpowiedzieć.

**Jak skutecznie bronić się przed przeciwnikiem, który może automatyzować swoje działania, nie musi przestrzegać żadnych reguł i nie ponosi odpowiedzialności za szkody, które wyrządza?**

Bo ja, im dłużej obserwuję kolejne wycieki, tym mniej jestem przekonany, że mamy na to dobrą odpowiedź.
