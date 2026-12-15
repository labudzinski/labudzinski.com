---
title: '{{ .File.ContentBaseName | humanize }}'
linkTitle: '{{ .File.ContentBaseName | humanize }}'
keywords: [] # Nazwy składników w mianowniku i inne hasła do wyszukiwarki
date: {{ .Date }}
draft: true
description: Krótki opis dania na liście przepisów.
# Zapisz oryginał zdjęcia w static/images/kuchnia/ i uzupełnij podpis.
# image: /images/kuchnia/{{ .File.ContentBaseName }}.jpg
# image_alt: Opis gotowego dania.
# image_credit:
#   author: Autor zdjęcia
#   title: Tytuł zdjęcia
#   source: Adres strony zdjęcia
#   license: Nazwa licencji
#   license_url: Adres licencji
servings: 4–6 osób
duration: Gotowanie 30 min
ingredients:
  - Pierwszy składnik z ilością
  - Drugi składnik z ilością
steps:
  - title: Pierwszy krok
    text: |
      Opis pierwszego kroku.
    # image: /images/kuchnia/{{ .File.ContentBaseName }}-1.jpg
    # image_alt: Opis etapu przygotowania.
  - title: Drugi krok
    text: |
      Opis drugiego kroku.
---

Wstęp do przepisu.

{{< przepis >}}

## Z czym podawać?

Propozycje podania.

## Wskazówki

Co warto wiedzieć przed gotowaniem?
