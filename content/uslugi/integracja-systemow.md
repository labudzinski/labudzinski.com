+++
title = "Integracja systemów i API"
area = "budowa"
results = ["Zasady wymiany danych", "Połączenie aplikacji przez API", "Obsługa przerw i ponowień"]
weight = 50
date = 2026-12-12
description = "Połączę sklep, magazyn i księgowość przez API. Ustalę zasady wymiany danych, ponawiania operacji i wykrywania rozbieżności po awarii."
lead = "Sklep pokazuje, że zamówienie czeka na wysyłkę. Magazyn już wydał paczkę. Jeśli to pracownik musi ustalić, który system ma rację, pomogę Ci uporządkować wymianę danych."
cta = "Zaplanujmy integrację"
prompt = "Wymień systemy, które chcesz połączyć, i podaj przykład informacji, którą dziś trzeba przepisywać albo ręcznie sprawdzać."
+++

## Jedno zamówienie, dwie paczki

Magazyn przyjął zamówienie, ale połączenie ze sklepem przerwało się przed wysłaniem potwierdzenia. Sklep próbuje ponownie. Po czym magazyn rozpozna, że chodzi o tę samą wysyłkę?

Projektując integrację, ustalam, jak obie strony identyfikują operację i gdzie można sprawdzić jej wynik. Dzięki temu po przerwie w komunikacji można wznowić pracę bez ponownego zlecania wysyłki.

## Kto może zmienić adres dostawy?

Dopóki zamówienie jest w sklepie, odpowiedź wydaje się prosta. Kiedy magazyn wydrukuje etykietę, edycja adresu w panelu klienta może już niczego nie zmienić. Zanim połączę aplikacje przez API, ustalam z osobami odpowiedzialnymi za sprzedaż i logistykę, do kiedy każda ze stron może wprowadzać zmiany.

Na tej podstawie opisuję przepływ danych i wdrażam uzgodnione reguły. Przygotowuję też sposób wykrywania brakujących potwierdzeń, żeby obsługa mogła zająć się tylko zamówieniami, które wymagają decyzji.

## Jak sprawdzimy, czy integracja działa?

Przechodzimy przez cały proces, również po utracie połączenia i ponownym uruchomieniu synchronizacji. Sprawdzamy, czy obie aplikacje pokazują zgodny stan i czy da się odtworzyć historię konkretnego zamówienia.

Przykład tego, jak rozdzielam wyniki wielu operacji w jednym żądaniu HTTP, znajdziesz w mojej bibliotece [BatchRequest](/projekty/batch-request/).
