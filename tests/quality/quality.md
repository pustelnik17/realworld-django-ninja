## ZADANIE 1

# 1. Wybór problemu do poprawy

## 1.1 Opis problemu

Wybranym problemem jakościowym jest brak jednoznacznego komunikatu
potwierdzającego pomyślne opublikowanie artykułu w systemie RealWorld.
Po kliknięciu przycisku publikacji użytkownik zostaje
przekierowany na stronę utworzonego artykułu, jednak system nie wyświetla
bezpośredniego komunikatu o powodzeniu operacji.

Problem dotyczy użyteczności systemu i narusza heurystykę H1 Nielsena
– widoczność stanu systemu. Jego istotność oceniono na **2 w skali 0–4**.

## 1.2 Sposób wykrycia problemu

Problem został zidentyfikowany za pomocą trzech metod:

- **Wędrówka poznawcza** – w kroku 6 stwierdzono brak jednoznacznego
  potwierdzenia zakończenia publikacji.
- **Ocena heurystyczna** – wykazano naruszenie heurystyki H1, ponieważ
  użytkownik musi samodzielnie wywnioskować, że operacja zakończyła
  się powodzeniem.
- **Próba zadaniowa** – uczestnik błędnie zinterpretował widok
  opublikowanego artykułu jako podgląd przed publikacją. Etap
  potwierdzenia publikacji zajął mu 30 sekund.

## 1.3 Wpływ na użytkownika i system

Brak komunikatu może powodować dezorientację użytkownika, wydłużać
czas realizacji zadania oraz prowadzić do niepotrzebnych prób
ponownego opublikowania artykułu.

Problem nie uniemożliwia realizacji zadania, jednak obniża komfort
użytkowania systemu oraz pewność użytkownika co do skuteczności
wykonanej operacji.

## 1.4 Dowód stanu przed poprawą

Na poniższym zrzucie ekranu przedstawiono widok systemu bezpośrednio
po opublikowaniu artykułu. Widoczne są treść artykułu oraz data
publikacji, jednak brakuje jednoznacznego komunikatu potwierdzającego
sukces operacji.

![Stan przed poprawą – brak potwierdzenia publikacji artykułu](./krok-6.png)


Dodatkowym dowodem występowania problemu są notatki obserwatora
z próby zadaniowej, wskazujące na trudności uczestnika
z rozpoznaniem, czy artykuł został już opublikowany.

## 1.5 Proponowany sposób poprawy

Po pomyślnym opublikowaniu artykułu system powinien wyświetlać
komunikat **„Article published”** w kolorze zielonym, symbolizującym
powodzenie operacji.

Komunikat powinien być wyraźnie widoczny, czytelny oraz spójny
z kolorystyką interfejsu.

Wprowadzenie poprawki powinno zwiększyć użyteczność systemu,
ograniczyć niepewność użytkownika oraz ułatwić rozpoznanie
pomyślnego zakończenia publikacji artykułu.

# 2. Planowana zmiana i kryteria akceptacji

## 2.1 Planowana zmiana

Planowana zmiana polega na dodaniu komunikatu potwierdzającego
pomyślne opublikowanie artykułu o treści **„Article published”**.

Komunikat powinien pojawić się bezpośrednio po pomyślnej publikacji
artykułu. Zielony kolor komunikatu będzie dodatkowo sygnalizował
powodzenie operacji i zapewniał spójność z kolorystyką systemu.

Informacja o sukcesie będzie przekazywana zarówno poprzez treść
komunikatu, jak i jego kolor, dzięki czemu użytkownik nie będzie
musiał polegać wyłącznie na rozpoznawaniu kolorów.

## 2.2 Mierzalne kryteria akceptacji

Zmiana zostanie uznana za poprawnie zrealizowaną, jeżeli:

- Zielony komunikat „Article published” pojawi się w 100% przypadków
  pomyślnej publikacji artykułu (3 na 3 próby).
- Komunikat zostanie wyświetlony w czasie nieprzekraczającym
  1 sekundy od wyświetlenia strony opublikowanego artykułu.
- Komunikat nie pojawi się w żadnym przypadku nieudanej publikacji
  (0 na 3 próby).
- Kolor komunikatu będzie zgodny z zieloną kolorystyką stosowaną
  w pozostałych elementach interfejsu systemu.
- Kontrast tekstu komunikatu względem jego tła wyniesie
  co najmniej 4,5:1 (standard dostępności).
- Podczas ponownej próby zadaniowej uczestnik poprawnie rozpozna
  zakończenie publikacji bez pomocy obserwatora w czasie
  nieprzekraczającym 5 sekund.

## 2.3 Sposób weryfikacji

Po wprowadzeniu zmiany zostaną przeprowadzone testy funkcjonalne,
ponowna próba zadaniowa oraz kontrola wizualna obejmująca
sprawdzenie kontrastu i spójności kolorystycznej komunikatu
z pozostałymi elementami interfejsu.

Wyniki zostaną porównane ze stanem przed poprawą, w którym etap
rozpoznania pomyślnej publikacji artykułu zajął uczestnikowi
30 sekund.

Oczekiwanym rezultatem jest skrócenie tego czasu do maksymalnie
5 sekund oraz ograniczenie niepewności
użytkownika dotyczącej statusu publikacji.

Poprawka dotyczy wyłącznie warstwy frontendowej aplikacji.
Nie wymaga modyfikacji backendu, bazy danych ani API.

Zmodyfikowano następujące pliki:

| Plik | Zakres zmiany |
|---|---|
| `editor.component.ts` | Przekazanie informacji o pomyślnej publikacji artykułu. |
| `article.component.ts` | Odczyt informacji o publikacji i dołączenie arkusza stylów. |
| `article.component.html` | Warunkowe wyświetlenie komunikatu. |
| `article.component.css` | Dodanie stylów wizualnych komunikatu. |

## 3 Mechanizm działania poprawki

Po otrzymaniu poprawnej odpowiedzi z API podczas tworzenia
nowego artykułu komponent edytora przekazuje informację
o sukcesie operacji do komponentu wyświetlającego artykuł.

Na podstawie tej informacji wyświetlany jest komunikat
**„Article published”**.

Komunikat nie jest wyświetlany podczas zwykłego otwierania
istniejącego artykułu, jego edycji lub nieudanej publikacji.

Zastosowanie tymczasowej informacji przekazywanej podczas
nawigacji pozwala uniknąć wyświetlania nieaktualnego
komunikatu po odświeżeniu strony.

## 3.1 Wygląd komunikatu

Komunikat wykorzystuje zieloną kolorystykę, nawiązującą
do pozostałych elementów interfejsu systemu RealWorld.

| Element | Wartość |
|---|---|
| Treść komunikatu | Article published |
| Kolor tekstu | `#1b5e20` |
| Kolor tła | `#e8f5e9` |
| Kolor obramowania | `#5cb85c` |
| Obliczony kontrast | 7,00:1 |
| Minimalny wymagany kontrast | 4,5:1 |

Informacja o sukcesie przekazywana jest zarówno przez
treść komunikatu, jak i jego kolor, dzięki czemu
rozpoznanie powodzenia operacji nie jest uzależnione
wyłącznie od rozpoznawania kolorów.

## 4. Zarządzanie wersjami
W celu zachowania możliwości porównania systemu przed wprowadzeniem
poprawki i po jej wprowadzeniu wykorzystano system kontroli wersji Git.

Oryginalną wersję systemu zachowano na gałęzi `master`, natomiast
wersję zawierającą poprawkę zapisano na osobnej gałęzi
`fix/quality-fix`.

Frontend systemu został dołączony do repozytorium jako podmoduł Git,
dzięki czemu każda gałąź repozytorium nadrzędnego wskazuje na
odpowiednią wersję kodu frontendu.

## 5 Automatyczne testy

W celu zweryfikowania wprowadzonej poprawki przygotowano
automatyczne testy regresyjne interfejsu użytkownika
z wykorzystaniem narzędzi `pytest` oraz `Playwright`.

Celem testów jest sprawdzenie, czy komunikat „Article published”
pojawia się po pomyślnym opublikowaniu artykułu i nie jest
wyświetlany w przypadku niepowodzenia operacji.

## 5.1 Implementacja testów

Testy umieszczono w pliku:

`test_quality.py`

Do przeprowadzenia testów wykorzystano przeglądarkę Google Chrome.

Zastosowano mechanizm symulowania odpowiedzi API,
co pozwala na przeprowadzenie powtarzalnych testów niezależnie
od dostępności zewnętrznego backendu.

Testy automatycznie wypełniają formularz tworzenia artykułu,
klikają przycisk „Publish Article” i sprawdzają zachowanie
interfejsu po otrzymaniu odpowiedzi z API.

## 5.2 Przypadki testowe

| ID | Scenariusz | Oczekiwany rezultat | Liczba prób |
|---|---|---|---:|
| TC01 | Pomyślna publikacja artykułu | Widoczny komunikat „Article published” | 3 |
| TC02 | Nieudana publikacja artykułu | Brak komunikatu o sukcesie oraz widoczny błąd | 3 |

Warunkiem zaliczenia testów jest pojawienie się komunikatu
we wszystkich trzech próbach pomyślnej publikacji oraz jego
brak we wszystkich trzech próbach nieudanej publikacji.

## 5.3 Procedura wykonania testów

Ten sam zestaw testów uruchamiany jest dla dwóch wersji
systemu:

- `master` – wersja przed poprawą,
- `fix/quality-fix` – wersja po poprawie.

Po przełączeniu gałęzi i uruchomieniu odpowiedniej wersji aplikacji test uruchamiany jest poprzez:

```bash
python -m pytest test_quality.py -v
```

## 6 Wyniki

Oczekiwane wyniki testów przedstawiono w poniższej tabeli.

| Scenariusz | Przed poprawą – oczekiwany wynik | Po poprawie – oczekiwany wynik |
|---|---|---|
| Pomyślna publikacja | 3 FAILED | 3 PASSED |
| Nieudana publikacja | 3 PASSED | 3 PASSED |
| Łącznie | 3/6 PASSED | 6/6 PASSED |
| Procent zaliczonych testów | 50% | 100% |

### Rzeczywiste wyniki

| Scenariusz | Przed poprawą - rzeczywisty wynik | Po poprawie – rzeczywisty wynik |
|---|---|---|
| Pomyślna publikacja | 3 FAILED | 3 PASSED |
| Nieudana publikacja | 3 PASSED | 3 PASSED |
| Łącznie | 3/6 PASSED | 6/6 PASSED |
| Procent zaliczonych testów | 50% | 100% |

Testy przechodzą zgodnie z załozeniami.

## 6.1 Mozliwe skutki uboczne
Wprowadzona poprawka dotyczy wyłącznie warstwy frontendowej
systemu i nie ingeruje w logikę biznesową, bazę danych ani API.

Potencjalne skutki uboczne obejmują:

- Zmianę układu strony artykułu wynikającą z pojawienia się
  dodatkowego elementu interfejsu.
- Możliwość nieprawidłowego wyświetlenia komunikatu podczas
  edycji istniejącego artykułu w przypadku błędnej obsługi
  informacji przekazywanej między komponentami.
- Możliwość wyświetlenia nieaktualnego komunikatu o sukcesie
  w przypadku nieprawidłowej obsługi nawigacji.

Ryzyko wystąpienia tych problemów ograniczono poprzez
warunkowe wyświetlanie komunikatu wyłącznie po otrzymaniu
poprawnej odpowiedzi z API podczas tworzenia nowego artykułu.


## 6.2 Ograniczenia

- Komunikat dotyczy wyłącznie publikacji nowego artykułu.
  Nie obejmuje innych operacji, takich jak rejestracja,
  edycja lub usuwanie artykułu.
- Komunikat nie jest zachowywany po odświeżeniu strony,
  ponieważ informacja o sukcesie ma charakter tymczasowy.
- Testy automatyczne wykorzystują symulowane odpowiedzi API,
  dlatego nie potwierdzają poprawności współpracy frontendu
  z rzeczywistym backendem.

## ZADANIE 2

# 1. Ponowna ocena
Ponownie oceniono aplikację RealWorld, tym razem z uwzględnionymi zmianami.

### 1.1 Wędrówka poznawcza

Ponownej ocenie podlega krok 6 – obejrzenie opublikowanego
artykułu i rozpoznanie pomyślnego zakończenia publikacji.

| Pytanie | Przed poprawą | Oczekiwany wynik po poprawie |
|---|---|---|
| P1. Czy użytkownik jest w stanie osiągnąć zamierzony cel? | TAK | TAK |
| P2. Czy użytkownik zauważy właściwe elementy interfejsu? | TAK | TAK |
| P3. Czy użytkownik będzie w stanie przewidzieć efekt dostępnych akcji? | Częściowo | Częściowo |
| P4. Czy użytkownik zostanie poinformowany o statusie zadania? | Częściowo | TAK |

Poprawka dotyczy przede wszystkim pytania P4. Zielony
komunikat „Article published” ma jednoznacznie informować
użytkownika o pomyślnym zakończeniu publikacji.

![Widok artykułu po poprawie](./krok-6_fix.png.png)


Ponownej ocenie podlega heurystyka H1 Nielsena – widoczność
stanu systemu, której naruszenie wykazano przed poprawą.

| Kryterium | Przed poprawą | Oczekiwany stan po poprawie |
|---|---|---|
| Informacja o powodzeniu publikacji | Brak | Obecna |
| Konieczność samodzielnego wywnioskowania sukcesu | TAK | NIE |
| Spełnienie heurystyki H1 w zakresie publikacji | NIE | TAK |
| Istotność badanego problemu (0–4) | 2 | 0 |

Dodanie jednoznacznego komunikatu powinno wyeliminować
konieczność samodzielnego wnioskowania przez użytkownika
o powodzeniu operacji.

Ocena dotyczy wyłącznie procesu publikacji artykułu,
a nie wszystkich operacji wykonywanych w systemie.

W celu sprawdzenia rzeczywistego wpływu poprawki przeprowadzono próbę zadaniową z
taką samą instrukcję jak podczas pierwotnego badania.

Pomiar czasu rozpoznania sukcesu rozpoczyna się w momencie
wyświetlenia strony opublikowanego artykułu, a kończy w chwili,
gdy uczestnik potwierdzi zakończenie publikacji.

| Kryterium | Przed poprawą | Po poprawie |
|---|---|---|
| Samodzielne ukończenie zadania | TAK | TAK|
| Całkowity czas wykonania zadania | 180 s | 40 s |
| Czas rozpoznania sukcesu publikacji | 30 s | 2 s |
| Niepewność dotycząca statusu publikacji | TAK | NIE |
| Ocena łatwości zadania (1–5) | 5 | 5 |

(Powyzsza tabel słuzy głównie do porównania elementu rozpoznania sukcesu publikacji,
róznica w całkowitym czasie wykonania zadania w większości wynika z oszczędności czasowych w innych krokach zadania)

# 2 Porównanie stanów przed poprawą i po poprawie

| Kryterium | Przed poprawą | Po poprawie |
|---|---|---|
| Komunikat potwierdzający publikację | Brak | „Article published” |
| Wizualna sygnalizacja sukcesu | Brak | Zielony komunikat |
| Konieczność samodzielnego wnioskowania o sukcesie | TAK | NIE |
| Czas rozpoznania sukcesu publikacji | 30 s | 2 s |
| Istotność badanego problemu (0–4) | 2 | 0 |
| Spełnienie heurystyki H1 w zakresie publikacji | NIE | TAK|
| Wynik testów automatycznych | 3/6 | 6/6 |

#### Stan przed poprawą

![Stan przed poprawą](./krok-6.png)

#### Stan po poprawie

![Stan po poprawie](./krok-6_fix.png)

Wprowadzenie komunikatu „Article published” eliminuje brak
jednoznacznej informacji o pomyślnym zakończeniu publikacji
artykułu. Informacja o sukcesie przekazywana jest zarówno
poprzez treść komunikatu, jak i jego zielony kolor.

Poprawka nie zmienia dotychczasowego przebiegu publikacji
artykułu, a jedynie rozszerza interfejs o dodatkową
informację zwrotną - problem **usunięty**.

# 3 Weryfikacja

W celu sprawdzenia wpływu wprowadzonej poprawki na pozostałe
funkcjonalności systemu przeprowadzono testy manualne obejmujące
tworzenie, edycję, wyświetlanie i usuwanie artykułów, obsługę
błędów oraz nawigację pomiędzy stronami.

Nie zaobserwowano negatywnego wpływu poprawki na działanie
badanych funkcjonalności. Komunikat „Article published”
pojawia się wyłącznie po pomyślnym opublikowaniu nowego
artykułu.

Wprowadzone zmiany mają charakter lokalny i dotyczą wyłącznie
warstwy prezentacji oraz przekazywania informacji o sukcesie
podczas nawigacji. Nie zmodyfikowano logiki biznesowej,
interfejsu API ani bazy danych.

Na podstawie przeprowadzonych testów manualnych nie stwierdzono
regresji w badanych obszarach systemu.

# 4 Kryteria oceny

W celu obiektywnej oceny jakości poprawionego fragmentu systemu
zdefiniowano cztery mierzalne kryteria. Uwzględniają one poprawność
wyświetlania komunikatu, szybkość przekazywania informacji
zwrotnej oraz użyteczność interfejsu.

| ID | Kryterium | Sposób sprawdzenia | Wynik oczekiwany | Wynik rzeczywisty | Status |
|---|---|---|---|---|---|
| K01 | Poprawność sygnalizowania sukcesu | Trzykrotna pomyślna publikacja artykułu | Zielony komunikat „Article published” w 3 na 3 próby | Zielony komunikat „Article published” w 3 na 3 próby| **spełnione** |
| K02 | Poprawność obsługi nieudanej publikacji | Trzykrotna próba nieudanej publikacji artykułu | Komunikat o sukcesie w 0 na 3 próby | Komunikat o sukcesie w 0 na 3 próby | **spełnione**  |
| K03 | Szybkość wyświetlania komunikatu | Pomiar czasu od wyświetlenia strony opublikowanego artykułu do pojawienia się komunikatu | Maksymalnie 1 s w każdej próbie | Natychmiastowy - < 1 s | **spełnione**  |
| K04 | Czas rozpoznania sukcesu przez użytkownika | Ponowna próba zadaniowa z pomiarem czasu | < 5s  | 2 s | **spełnione**  |

Spełnienie wszystkich czterech kryteriów będzie stanowiło
potwierdzenie skuteczności poprawki w badanym zakresie.

Szczególnie istotne jest kryterium K04, ponieważ odnosi się
bezpośrednio do problemu wykrytego podczas wcześniejszej
próby zadaniowej. Udało się osiągnąć wynik czasowy skracający znacznie czas rozpoznania sukcesu publikacji artykułu.

# 5. Ocena wyników

Wprowadzona poprawka zwiększa użyteczność systemu poprzez
jednoznaczne informowanie użytkownika o pomyślnym opublikowaniu
artykułu. Zielony komunikat „Article published” poprawia
widoczność stanu systemu, zgodnie z heurystyką H1 Nielsena,
oraz ogranicza konieczność samodzielnego wnioskowania
o powodzeniu operacji.

Informacja o sukcesie przekazywana jest zarówno przez kolor,
jak i treść komunikatu, dzięki czemu jej rozpoznanie nie zależy
wyłącznie od zdolności rozróżniania kolorów.

Przeprowadzone testy manualne nie wykazały negatywnego wpływu
poprawki na powiązane funkcjonalności systemu.

# Pozostałe ryzyka i ograniczenia

- Komunikat dotyczy wyłącznie publikacji nowego artykułu.
  Podobne problemy związane z widocznością stanu systemu,
  np. brak potwierdzenia rejestracji, pozostają nierozwiązane.

- Przyszłe zmiany w mechanizmie nawigacji mogą wpłynąć
  na poprawność wyświetlania komunikatu.

- Uzyskane rozwiązanie usuwa błąd, jednakze moze nie być w pełni estetycznym i odpowiednim rozwiązaniem

# Wnioski

Wprowadzona poprawka stanowi rozwiązanie konkretnego problemu
jakościowego zidentyfikowanego podczas oceny użyteczności
systemu. Jej niewielki zakres pozwala poprawić komunikację
z użytkownikiem bez konieczności modyfikowania logiki
biznesowej, backendu ani bazy danych.

Pod warunkiem spełnienia wszystkich ustalonych kryteriów
oceny jakość badanego fragmentu można ocenić pozytywnie,
a poprawkę uznać za skuteczną w badanym zakresie.