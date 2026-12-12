+++
title = "Audyt kodu"
area = "rozwoj"
results = ["Raport z przykładami z kodu", "Kolejność i zakres poprawek", "Omówienie wyników z zespołem"]
weight = 40
date = 2026-12-12
description = "Przed odbiorem aplikacji lub zmianą wykonawcy sprawdzę kod i testy. Otrzymasz raport z przykładami, priorytetami i propozycjami poprawek dla programistów."
lead = "Masz odebrać aplikację od wykonawcy. Na prezentacji wszystko działa, ale za miesiąc rozwój przejmie Twój zespół. Sprawdzę, z czym programiści będą musieli się zmierzyć przy pierwszej zmianie."
cta = "Ustalmy zakres audytu"
prompt = "Napisz, przed jaką decyzją stoisz i które funkcje są dla firmy najważniejsze. Nie dołączaj kodu ani danych dostępowych do pierwszej wiadomości."
+++

## Co warto sprawdzić przed podpisaniem protokołu odbioru?

Na początek wybierzmy funkcję, której błąd będzie Cię najwięcej kosztował. W sklepie może to być zwrot pieniędzy. Na demonstracji widać, że po kliknięciu przycisku klient dostaje zwrot. W kodzie można sprawdzić, co stanie się, gdy operator płatności przyjmie dyspozycję, ale aplikacja nie otrzyma odpowiedzi.

Prześledzę obsługę takiej sytuacji. Sprawdzę, co zobaczy pracownik, czy będzie mógł bezpiecznie ponowić operację i czy testy wykryją zmianę tego zachowania.

## Raport, z którym można usiąść do rozmowy z wykonawcą

Każdą istotną uwagę powiążę z miejscem w kodzie. Opiszę, w jakiej sytuacji problem wystąpi, co oznacza dla użytkownika i jak można go usunąć. Wskażę też, po czym poznasz, że wykonawca skutecznie poprawił błąd.

Oddzielę kwestie wymagające decyzji przed odbiorem od prac, które warto zaplanować przy kolejnej zmianie danego modułu. Omówię wnioski z programistami, żeby mogli przełożyć je na zadania i oszacować nakład pracy.

## Czy trzeba od razu przeglądać całe repozytorium?

Zakres zależy od decyzji, którą masz podjąć. Jeśli chodzi o odbiór nowego modułu, możemy skupić się na nim i jego połączeniach z resztą aplikacji. W raporcie wyraźnie zaznaczę, co sprawdziłem i które obszary pozostają poza oceną.
