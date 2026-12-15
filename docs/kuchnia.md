# Jak dodać przepis

1. W katalogu bloga uruchom `hugo new content kuchnia/nazwa-dania.md`. Nazwa pliku wyznacza adres `/kuchnia/nazwa-dania/`.
2. W nowym pliku wpisz pełny tytuł w `title`, krótką nazwę do menu i listy w `linkTitle`, a opis na kartę w `description`. Wyszukiwarka przeszukuje tytuł, składniki i `keywords`. Warto wpisać tam nazwy w mianowniku, np. „wołowina”.
3. W `servings` wpisz liczbę porcji lub sztuk, np. „4–6 osób” albo „Około 45–55 pierogów”. Jeśli jej nie znasz, pomiń to pole. W `duration` nazwij etap i podaj czas, np. „Pieczenie 40 min”.
4. Wypełnij listę `ingredients` i kolejne kroki w `steps`. Jeśli danie i sos mają osobne listy, zamiast `ingredients` użyj `ingredient_groups` z polami `title` i `items`, jak w [przepisie na racuchy](../content/kuchnia/racuchy-z-kalafiora.md). Pod `text: |` zachowaj wcięcia. Możesz używać Markdown i oddzielać akapity pustą linią.
5. Napisz wstęp przed `{{< przepis >}}`, a wskazówki i propozycje podania za nim. Zostaw ten znacznik w osobnym wierszu. Wstawia składniki i przygotowanie. Na wydruku przeglądarki zostają nagłówek i ta część przepisu.
6. Sprawdź podgląd przez `make dev` pod adresem `http://localhost:1313/kuchnia/`. Gdy wpis będzie gotowy, ustaw `draft: false`, sprawdź datę i uruchom `make check-seo`.

## Zdjęcia

Wybierz prawdziwą fotografię z prawem do publikacji. Pobierz plik ze strony autora i zapisz go bez zmian w `static/images/kuchnia/`. W polu `image` podaj ścieżkę od `/images/kuchnia/`. W `image_alt` opisz to, co faktycznie widać na zdjęciu.

W `image_credit` wpisz autora, tytuł, adres strony źródłowej oraz nazwę i adres licencji. Wzór znajdziesz w [przepisie na ragù](../content/kuchnia/ragu-della-mia.md), zarówno przy zdjęciu dania, jak i przy pierwszym kroku.

Lista przepisów, wpis i metadane do udostępniania korzystają z tego samego pliku. Hugo nie przycina go ani nie zmienia formatu. Przeglądarka dopasowuje szerokość zdjęcia do ekranu z zachowaniem proporcji.
