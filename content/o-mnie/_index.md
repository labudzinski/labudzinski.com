+++
title = "O mnie"
description = "Dominik Labudzinski, architekt systemów i inżynier oprogramowania. Projektuję systemy backendowe, rozwijam biblioteki w PHP i Go oraz prowadzę DataLeakTracker."
tagline = "Dominik Labudzinski"
career_start = 2002
role = "Architekt systemów · Inżynier oprogramowania"
technologies = ["PHP", "Java", "Go", "Python", "Swift", "C#", "JavaScript", "SQL", "Docker", "Kubernetes"]
date = 2026-07-08T00:00:00+02:00
lastmod = 2026-12-12
draft = false
aliases = ["/about/"]
+++

Programowania nauczyłem się sam. Od 2002 roku zawodowo zajmuję się tworzeniem oprogramowania. Projektuję systemy backendowe i bazy danych, piszę kod i odpowiadam za utrzymanie infrastruktury.

Na blogu wyjaśniam między innymi, [dlaczego regularnie restartuję procesy działające w tle](/posts/dlaczego-nie-uzywam-supervisord-do-asynchronicznych-workerow/) i [jak zautomatyzowałem kopie zapasowe na macOS](/posts/moj-backup/).

## Biblioteki i aplikacje

Dla aplikacji w PHP stworzyłem [BatchRequest](/projekty/batch-request/). Biblioteka pozwala połączyć wiele wywołań API w jednym żądaniu HTTP. Każda operacja ma osobny wynik, więc klient wie, które z nich się powiodły. W [opisie wersji 3.1.2](/posts/batch-request-3-1-2/) omawiam obsługę błędów i integrację z profilerem Symfony.

W Go rozwijam [bibliotekę do obsługi zdarzeń](/projekty/eventdispatcher-go/). Z kolei [LemricFit](/projekty/lemricfit/) napisałem na własny użytek. Chciałem zapisywać treningi i trasy na telefonie bez zakładania konta i wysyłania danych do chmury.

## Bezpieczeństwo i analiza wycieków

Prowadzę [DataLeakTracker](/projekty/dataleaktracker/), publiczny rejestr incydentów związanych z ujawnieniem danych. Porównuję komunikaty organizacji z innymi dostępnymi źródłami, odtwarzam przebieg zdarzeń i zaznaczam, które informacje udało mi się potwierdzić.

Na blogu piszę też o tym, [co wyciek u dostawcy oznacza dla jego klientów](/posts/wyciek-u-dostawcy-obowiazek-u-klienta/) i [dlaczego Blue Team i atakujący grają na różnych zasadach](/posts/blue-team-nie-gra-na-tych-samych-zasadach/).
