---
date: 2026-12-12T18:36:22+01:00
description: "O wyciekach danych, agentach AI i pytaniu, na które coraz trudniej odpowiedzieć: jak właściwie mamy się bronić?"
draft: false
tags:
  - bezpieczeństwo
  - Blue Team
  - AI
  - wycieki
  - DataLeakTracker
title: Blue Team nie gra na tych samych zasadach
toc: false
---

Od jakiegoś czasu prowadzę DataLeakTracker. Zbieram informacje o wyciekach, sprawdzam źródła, próbuję ustalić, co rzeczywiście się wydarzyło, komu skradziono dane i jaka jest skala incydentu. Nie interesuje mnie powielanie sensacyjnych doniesień ani publikowanie kolejnych baz z danymi osobowymi. Chodzi o dokumentowanie zjawiska, które, mam wrażenie, zaczyna nam trochę umykać.

I chyba właśnie to jest najbardziej niepokojące.

Nie ma tygodnia, żeby nie pojawiła się informacja o kolejnym incydencie. Kolejna firma, kolejna instytucja, kolejny nieuprawniony dostęp do systemu. Czasami mówimy o adresach e-mail i numerach telefonów, innym razem o adresach zamieszkania, numerach PESEL, dokumentach czy informacjach finansowych. Za każdym razem ktoś zapewnia, że sprawę wyjaśnia, analizuje, bada, wdraża procedury. Potem przychodzi kolejny tydzień i kolejna informacja.

Z czasem przestaje się patrzeć na te zdarzenia jak na osobne historie. Zaczyna się dostrzegać pewien rytm. A ten rytm jest, delikatnie mówiąc, przerażający.

Nie mam złudzeń, że sam pozostaję poza tym problemem. Nie twierdzę, że moje dane nigdy nie wyciekną, że ktoś nie uzyska dostępu do moich kont albo że infrastruktura, z której korzystam, jest odporna na każdy możliwy atak. Byłoby to zwyczajnie naiwne. Zajmowanie się bezpieczeństwem nie daje przecież żadnej magicznej ochrony.

Tyle że im dłużej obserwuję te incydenty, tym częściej zadaję sobie inne pytanie. Nie tyle, czy kolejny wyciek jest nieunikniony, ile jak my właściwie mamy się przed tym wszystkim bronić?

## Nierówna walka

Przez lata budowaliśmy pewien model bezpieczeństwa. Mamy polityki, procedury, standardy, normy, audyty, certyfikaty, szkolenia i całe organizacje zajmujące się zarządzaniem ryzykiem. Jako Blue Team musimy wiedzieć, co chronimy, przed czym się bronimy, jakie mamy uprawnienia i jakie konsekwencje może mieć każde nasze działanie.

Zanim przeprowadzimy test, musimy mieć zgodę. Zanim zmienimy konfigurację, musimy ocenić ryzyko. Zanim wdrożymy rozwiązanie, trzeba ustalić jego wpływ na środowisko. Musimy dokumentować, uzasadniać, raportować i brać odpowiedzialność za decyzje.

I nie mam z tym fundamentalnego problemu. Bez tych zasad bezpieczeństwo szybko zamieniłoby się w chaos.

Jest tylko pewien drobny problem. Druga strona tego nie robi.

Przestępca nie musi przejmować się RODO, ISO 27001, zakresem testów penetracyjnych, oceną ryzyka ani tym, czy jego działania zakłócą pracę systemu produkcyjnego. Nie potrzebuje akceptacji komitetu zmian. Nie musi tłumaczyć zarządowi, dlaczego potrzebuje dodatkowych środków na testy. Nie musi nawet szczególnie dobrze znać infrastruktury, którą próbuje zaatakować.

Wystarczy, że znajdzie słaby punkt. A jeśli nie znajdzie go dzisiaj, może spróbować jutro. I pojutrze. I jeszcze raz.

Oczywiście, ta nierówność istniała od dawna. Sztuczna inteligencja nie stworzyła jej z niczego. Zmieniło się jednak coś, co może mieć znacznie większe konsekwencje: koszt i dostępność narzędzi ofensywnych.

## Kiedy atakujący przestaje potrzebować zespołu

Do niedawna automatyzacja ataków kojarzyła się przede wszystkim ze skryptami, gotowymi exploitami i narzędziami, które wykonywały wcześniej zaprogramowane czynności. Dziś coraz częściej pojawiają się rozwiązania agentowe, w których model językowy nie tylko odpowiada na polecenie, ale rozbija zadanie na mniejsze cele, planuje kolejne kroki i uruchamia narzędzia potrzebne do ich wykonania.

Dobrym przykładem jest ARTEX.

Nie jest to kolejny model AI, który magicznie potrafi włamać się do dowolnego systemu. To platforma do autonomicznych testów penetracyjnych, wykorzystująca zewnętrzne modele językowe i rzeczywiste narzędzia bezpieczeństwa. Operator określa cel, a agenci mogą samodzielnie prowadzić rozpoznanie, testować podatności i analizować wyniki.

Brzmi jak narzędzie, które powinno przede wszystkim zainteresować zespoły pentesterskie? Owszem. Problem w tym, że zainteresowali się nim również cyberprzestępcy.

5 listopada 2026 roku CERT-EU opublikował ostrzeżenie dotyczące wykorzystania ARTEX w kampaniach prowadzonych przez różne grupy zagrożeń. Tego samego dnia Check Point Research opisał obserwowane kampanie, w których agenci wykonywali znaczną część pracy praktycznie autonomicznie, przy minimalnym udziale operatora po określeniu początkowego celu.

Badacze Check Point wykryli łącznie 2557 systemów, na których działały lub wcześniej działały panele ARTEX. W chwili badania 1608 z nich było aktywnych i publicznie dostępnych. To nie jest liczba ofiar ani udanych włamań. To liczba wykrytych instancji infrastruktury narzędzia. Sama w sobie pokazuje jednak, że nie mamy już do czynienia z pojedynczym eksperymentem.

I tu zaczyna się robić naprawdę nieprzyjemnie.

Nie wiemy jeszcze wszystkiego o rzeczywistej skuteczności takich rozwiązań. Nie znamy pełnego bilansu prób, nieudanych operacji i rzeczywistych kompromitacji. Nie można też zakładać, że każdy agent AI jest kompetentnym pentesterem, a każde jego działanie kończy się powodzeniem. Tyle że nie tego powinniśmy się najbardziej obawiać.

Powinniśmy się obawiać tego, że próg wejścia w zaawansowane działania ofensywne systematycznie się obniża. Ktoś, kto wcześniej nie potrafił samodzielnie zaplanować i przeprowadzić rozbudowanego rozpoznania, może dziś delegować część tej pracy agentom. Nie oznacza to, że nagle każdy zostanie hakerem. Oznacza jednak, że możliwości, które wcześniej wymagały większego doświadczenia i czasu, stają się dostępne szerszej grupie osób.

I nie bardzo wiem, jak mamy na to odpowiedzieć, zachowując dotychczasowe podejście do bezpieczeństwa.

## A co właściwie może zrobić Blue Team?

Możemy oczywiście powiedzieć, że powinniśmy automatyzować obronę. Wykorzystać AI do analizy logów, korelacji zdarzeń, wykrywania anomalii, identyfikowania podatności i wspomagania reakcji na incydenty. I robimy to. Sam nie mam wątpliwości, że takie rozwiązania będą coraz bardziej potrzebne.

Tylko że to nie rozwiązuje całego problemu.

Po stronie obrony nadal mamy odpowiedzialność za to, co robią nasze narzędzia. Musimy rozumieć ich działanie, kontrolować uprawnienia, ograniczać ryzyko błędnych decyzji i weryfikować wyniki. Nie możemy po prostu dać agentowi pełnego dostępu do całej infrastruktury produkcyjnej i powiedzieć: znajdź problem, napraw go, a potem poinformuj mnie, co zrobiłeś.

A po drugiej stronie? Tam nikt nie musi się tym przejmować.

To trochę tak, jakby jedna strona pojedynku musiała przestrzegać regulaminu, odpowiadać za bezpieczeństwo publiczności, zgłaszać każdy ruch i sporządzać dokumentację po zakończeniu walki, podczas gdy druga może po prostu użyć wszystkiego, co ma pod ręką. I jeszcze nie musi nawet osobiście trzymać narzędzia.

Nie twierdzę, że prawo i standardy są bezwartościowe. Byłoby to niedorzeczne. Ale czasami mam wrażenie, że my, jako obrońcy, zaczynamy mylić spełnianie wymagań z rzeczywistym bezpieczeństwem.

Możemy mieć certyfikat, komplet procedur, pięknie przygotowaną dokumentację i pozytywny wynik audytu. Możemy mieć przeszkolonych pracowników i wdrożone systemy klasy enterprise. A potem okazuje się, że wystarczyła jedna niezałatana podatność, źle zabezpieczony interfejs albo dostęp, którego nikt nie powinien był posiadać.

Nie chcę przez to powiedzieć, że szkolenia, certyfikaty czy standardy nie mają sensu. Mają. Tylko nie zastąpią odporności systemu i nie dadzą nam przewagi nad przeciwnikiem, który nie musi respektować żadnych zasad.

I to jest właśnie ta nierówność, która coraz bardziej mnie uwiera.

## Nie ma systemu, który można po prostu uznać za bezpieczny

CERT-EU w swoim komunikacie wskazuje dość przyziemne działania: ograniczenie ekspozycji systemów na Internet, pilne aktualizacje, MFA, kontrolę aktywności kont uprzywilejowanych, monitoring i analizę podatności. Żadna z tych rekomendacji nie jest szczególnie odkrywcza. Każdy, kto zajmuje się bezpieczeństwem, zna je od lat.

Ale może właśnie w tym tkwi problem. My wciąż wiemy, co powinniśmy robić, tylko skala i tempo zagrożeń sprawiają, że coraz trudniej nadążyć z konsekwentnym wdrażaniem tych zasad.

Nie chodzi już wyłącznie o kupienie kolejnego EDR-a czy zatrudnienie jeszcze jednego specjalisty. Chodzi o powierzchnię ataku, ilość systemów, zależności między nimi, dostawców, integracje i dane, które gromadzimy. Każdy dodatkowy element infrastruktury to kolejna rzecz, którą trzeba utrzymywać i chronić. Każdy zbędny rekord w bazie to potencjalnie kolejna informacja, której ujawnienie może komuś zaszkodzić.

Może więc powinniśmy częściej zadawać sobie pytanie nie tylko o to, jak chronić dane, ale również dlaczego w ogóle je przechowujemy i jak długo rzeczywiście musimy to robić?

Nie mam jednej odpowiedzi. I nie zamierzam udawać, że istnieje zestaw produktów, procedur czy certyfikatów, który rozwiąże ten problem.

## I co dalej?

Najbardziej niepokoi mnie chyba to, że powoli zaczynamy traktować wycieki jako coś normalnego. Kolejna firma, kolejne dane, kolejny komunikat, kolejne zapewnienie o analizie incydentu. Przez chwilę jest oburzenie, później temat znika, a dane pozostają tam, gdzie trafiły.

Prowadząc DataLeakTracker, coraz częściej zastanawiam się, czy nie przyzwyczajamy się do sytuacji, która wcale nie powinna być normalna.

Nie chcę popadać w pesymizm. Wiem, że bezpieczeństwo ma sens, że dobrze zaprojektowana infrastruktura, odpowiednie procedury i kompetentny zespół potrafią ograniczyć ryzyko, wykryć atak i zmniejszyć jego konsekwencje. Nie ma powodu, żeby z tego rezygnować.

Ale chciałbym wreszcie usłyszeć odpowiedź na pytanie, które wydaje mi się dziś znacznie ważniejsze niż kolejna dyskusja o certyfikacji, zgodności czy zakupie nowego rozwiązania:

**Jak skutecznie bronić się przed przeciwnikiem, który może automatyzować swoje działania, nie musi przestrzegać żadnych reguł i nie ponosi odpowiedzialności za szkody, które wyrządza?**

I czy naprawdę mamy świadomość, jak bardzo zmieniły się warunki tej walki?

Bo ja, im dłużej obserwuję kolejne wycieki, tym mniej jestem przekonany, że mamy na to dobrą odpowiedź.