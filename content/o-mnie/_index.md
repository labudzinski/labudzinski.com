+++
title = "O mnie"
description = "Dominik Labudzinski, architekt oprogramowania, CTO i CSO w BrandOriented. Projektuję systemy wysokiej dostępności (HA) i rozwijam biblioteki w Go i PHP."
tagline = "Dominik Labudzinski"
career_start = 2002
role = "Architekt oprogramowania · CTO i CSO w BrandOriented"
technologies = ["PHP", "Java", "Go", "Python", "Swift", "C#", "JavaScript", "SQL", "PostgreSQL", "MySQL", "Docker", "Kubernetes"]
date = 2026-07-08T00:00:00+02:00
lastmod = 2026-12-12
draft = false
aliases = ["/about/"]
+++

Programowania nauczyłem się sam. Zawodowo piszę kod od 2002 roku. Przez ten czas zmieniało się to, za co odpowiadam, ale programowanie wciąż daje mi najwięcej satysfakcji.

Do **BrandOriented** dołączyłem w 2016 roku jako programista. Zajmowałem się też infrastrukturą i wdrożeniami. Od 2018 roku łączę funkcje CTO i CSO z pracą architekta oprogramowania.

[Po dekadzie w jednej firmie](/posts/10-lat-w-jednej-firmie/) mam dość szczególną okazję do oceny własnych pomysłów. Kiedyś projektowałem system z myślą o tym, że ktoś go będzie musiał za kilka lat rozbudować. Dziś często sam jestem tym kimś.

## Architektura i utrzymanie systemów

Projektuję systemy o wysokiej dostępności (HA). Kiedy analizuję odporność systemu na awarie, biorę pod uwagę całą operację, którą ma wykonać użytkownik. W sklepie internetowym może to być złożenie zamówienia.

Jeżeli zapis zamówienia wymaga odpowiedzi z magazynu, awaria systemu magazynowego zatrzyma sprzedaż, choć wszystkie serwery sklepu będą działały. Już na etapie projektowania ustalam więc z zespołem, czy sklep może przyjąć zamówienie i odłożyć rezerwację towaru do czasu przywrócenia połączenia. Jeśli rezerwacja musi nastąpić od razu, wymagania dotyczące dostępności obejmują również usługę rezerwacji.

Na blogu opisuję też własne decyzje związane z utrzymaniem systemów. Wyjaśniam między innymi, [dlaczego w jednym z projektów regularnie restartuję procesy PHP działające w tle](/posts/dlaczego-nie-uzywam-supervisord-do-asynchronicznych-workerow/) i [jak zautomatyzowałem kopie zapasowe na macOS](/posts/moj-backup/).

## Biblioteki w Go i PHP

Od 2022 roku prowadzę **Lemric**. Rozwijam wiele bibliotek w Go i PHP. Tylko część z nich udostępniam publicznie. Dwie z nich opisuję szerzej w [projektach](/projekty/).

W [Event Dispatcher for Go](/projekty/eventdispatcher-go/) zadbałem o to, żeby można było rejestrować kolejne funkcje obsługi zdarzenia, gdy poprzednie jeszcze się wykonują. Biblioteka kopiuje listę funkcji pod blokadą, po czym zwalnia blokadę i wywołuje funkcje z kopii.

[BatchRequest](/projekty/batch-request/) pozwala aplikacjom w PHP obsłużyć wiele wywołań API w jednym żądaniu HTTP. W odpowiedzi każda operacja ma osobny wynik. W [wersji 3.1.2](/posts/batch-request-3-1-2/) dodałem do profilera Symfony panel, w którym widać czas wykonania i kod odpowiedzi HTTP dla każdego wywołania.

## Skąd wiadomo, co wyciekło?

Prowadzę [DataLeakTracker](/projekty/dataleaktracker/), publiczny rejestr wycieków danych. Porównuję komunikaty organizacji z informacjami z publicznych rejestrów i publikacji prasowych. Odtwarzam przebieg incydentu i zaznaczam, co udało mi się potwierdzić, co pozostaje szacunkiem, a czego jeszcze nie zweryfikowałem. Każdy może zajrzeć do źródeł i prześledzić historię weryfikacji.

Na blogu piszę o tym, [co wyciek u dostawcy oznacza dla jego klientów](/posts/wyciek-u-dostawcy-obowiazek-u-klienta/). Bardziej osobisty tekst o skali wycieków i pracy po stronie obrońców to felieton [„Blue Team nie gra na tych samych zasadach”](/posts/blue-team-nie-gra-na-tych-samych-zasadach/).

## Szkolenia i certyfikaty

W marcu 2026 roku ukończyłem dwa kursy Google z zakresu cyberbezpieczeństwa.

- *Play It Safe: Manage Security Risks* — zarządzanie ryzykiem
- *Connect and Protect: Networks and Network Security* — bezpieczeństwo sieci

Certyfikaty ukończenia obu kursów i pozostałe poświadczenia znajdziesz na [moim profilu na LinkedIn](https://www.linkedin.com/in/dominik-l/).

## Po godzinach

[LemricFit](/projekty/lemricfit/) napisałem dla siebie. Chciałem zapisywać treningi i trasy na telefonie bez zakładania konta i wysyłania danych do chmury.

Prowadzę też **Wydawnictwo Lemric**. Jestem autorem książki [„Detektywi z Wi-Fi: Tajemnice cyfrowego świata”](/posts/wydalem-ksiazke-detektywi-z-wi-fi/).
