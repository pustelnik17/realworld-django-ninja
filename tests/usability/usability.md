# Użyteczność i dostępność – RealWorld (Conduit)

## Badany system

| | |
|---|---|
| **System** | RealWorld „Conduit” |
| **Adres do badania** | https://demo.realworld.show |
| **Frontend** | aplikacja demonstracyjna projektu RealWorld |
| **Uzasadnienie wyboru** | badana wcześniej implementacja systemu Realworld była jedynie backendem, niemożliwe byłoby przeprowadzenie poniższych zadań na nim, więc wybrano inną implementacje systemu. Jest ona hostowana publicznie i nie wymaga instalacji, ma pełne podstawowe funkcje bloga (konto, edytor, artykuły, komentarze, obserwowanie) i ten sam interfejs co każda implementacja RealWorld, a backend z poprzednich etapów (`realworld-django-ninja`) jest zgodny z tym samym API |
| **Przeglądarka i urządzenie** | uzupełnij: Opera, Windows, Laptop o rozdzielczości 1920 × 1080 i przekąnej ekranu 14 cali. |
| **Data badania** | uzupełnij: 30.11.2026 |


---

# Zadanie 1. Wędrówka poznawcza i ocena heurystyczna

## 1.1 Wybrane zadanie użytkownika

**Opublikowanie pierwszego artykułu na platformie** przez nowego użytkownika, który nie ma jeszcze konta.

Utworzenie artykułu to główna funkcja platformy o celu publikowania treści, zadanie ma kilka różnych etapów (rejestracja, nawigacja, formularz, potwierdzenie) i zawiera wiele elementów, na których mogą się pojawić problemy użyteczności.

### Persona

| Pole | Opis |
|------|------|
| Imię i opis | **Kasia**, 27 lat, początkująca autorka bloga o tematyce technicznej, pracuje w biurze, na co dzień używa laptopa i przeglądarki Opera |
| Biegłość cyfrowa | średnia: zakłada konta w serwisach, nie zna narzędzi do publikowania w stylu Medium |
| Wiedza o platformie | żadna, widzi ją pierwszy raz |
| Język | polski, angielski w stopniu podstawowym (interfejs jest po angielsku) |
| Cel | chce opublikować swój pierwszy artykuł i upewnić się, że jest widoczny |
| Frustracje | niejasne komunikaty po angielsku, formularze, które „gubią” wpisany tekst, brak informacji, czy akcja się udała |
| Kontekst użycia | biuro lub dom, spokojne warunki, bez presji czasu |

### User story

> Jako nowa użytkowniczka platformy chcę założyć konto i opublikować swój pierwszy artykuł, aby podzielić się wiedzą z czytelnikami i mieć pewność, że artykuł jest opublikowany.

**Kryteria akceptacji:** konto zostało utworzone; artykuł z tytułem, opisem, treścią i tagami został opublikowany; użytkowniczka widzi swój opublikowany artykuł.

### Entry point

Strona główna https://demo.realworld.show otwarta po raz pierwszy, w przeglądarce, bez zalogowania.

## 1.2 Wędrówka poznawcza

**Sposób wykonania.** Zadanie wykonujemy krok po kroku jako persona. Przy każdym kroku robimy zrzut ekranu z zaznaczoną akcją użytkownika (np. czerwona ramka i podpis) i odpowiadamy na cztery pytania. Zrzuty zapisujemy w katalogu `screenshots/` pod nazwami `krok-1.png` itd.


**Pytania wędrówki (dla każdego kroku):**

- **P1.** Czy użytkownik, samodzielnie próbując, jest w stanie osiągnąć zamierzony efekt na stronie?
- **P2.** Czy użytkownik zauważy, że dostępna jest właściwa akcja?
- **P3.** Czy użytkownik będzie w stanie przewidzieć efekt akcji dostępnych na stronie?
- **P4.** Czy wykonując poprawną akcję, użytkownik zostanie poinformowany o postępie lub statusie zadania?

### Krok 1 – Znalezienie sposobu założenia konta

**Akcja użytkownika:** na stronie głównej znaleźć i kliknąć odnośnik do rejestracji (w nagłówku, np. „Sign up”).  
**Zrzut ekranu:** `![Krok 1](screenshots/krok-1.png)`

| Pytanie | Na co zwrócić uwagę | Odpowiedź | 
|---------|---------------------|-----------------------------------|
| P1 | czy bez pomocy da się dotrzeć do rejestracji | TAK  |
| P2 | czy odnośnik jest widoczny bez przewijania, czy odróżnia się od otoczenia, czy nazwa jest zrozumiała dla osoby średnio znającej angielski | TAK |
| P3 | czy użytkownik wie, że „Sign up” oznacza założenie konta (a nie logowanie) i czym różni się od „Sign in” | TAK |
| P4 | czy po kliknięciu widać zmianę strony i czy wiadomo, gdzie jesteśmy | TAK |

### Krok 2 – Wypełnienie formularza rejestracji

**Akcja użytkownika:** wpisać nazwę użytkownika, e-mail i hasło (fikcyjne dane) i zatwierdzić formularz.  
**Zrzut ekranu:** `![Krok 2](screenshots/krok-2.png)`

| Pytanie | Na co zwrócić uwagę | Odpowiedź | Uwagi |
|---------|---------------------|-----------|---------------------------|
| P1 | czy formularz da się poprawnie wypełnić bez instrukcji, czy wiadomo, jakie dane są wymagane | TAK |  |
| P2 | czy przycisk wysyłania jest widoczny i opisany zrozumiale | TAK |  |
| P3 | czy użytkownik wie, co się stanie po wysłaniu (konto, automatyczne zalogowanie, przekierowanie) | TAK |  |
| P4 | co widać w trakcie wysyłania (wskaźnik ładowania?) i po błędzie (np. zajęta nazwa lub zły format e-maila): czy komunikat jest zrozumiały i wskazuje, co poprawić| TAK | Po wpisanu błędnego formatu e-mail ukazywany jest jasny komunikat, brak zapełnienia pól nie pozwala na przejscie dalej |

### Krok 3 – Znalezienie akcji tworzenia artykułu

**Akcja użytkownika:** po zalogowaniu znaleźć i kliknąć odnośnik do nowego artykułu (w nagłówku, np. „New Article”).  
**Zrzut ekranu:** `![Krok 3](screenshots/krok-3.png)`

| Pytanie | Na co zwrócić uwagę | Odpowiedź | Uwagi |
|---------|---------------------|-----------|---------------------------|
| P1 | czy da się samodzielnie znaleźć miejsce tworzenia artykułu | TAK |  |
| P2 | czy odnośnik jest widoczny, czy jest wyróżniony wśród innych pozycji menu | Częściowo | Wyszarzały napis może sugerować nieaktywność przycisku |
| P3 | czy nazwa (i ewentualna ikona) jasno mówi, że to utworzenie nowego artykułu |TAK  |  |
| P4 | czy po zalogowaniu użytkownik dostał informację, że rejestracja się powiodła (np. nazwa konta w nagłówku, komunikat) | Częściowo | Brak konunikatu, ale widnieje nazwa konta zamiast opcji logowania |

### Krok 4 – Wypełnienie formularza artykułu

**Akcja użytkownika:** wpisać tytuł, krótki opis, treść i tagi.  
**Zrzut ekranu:** `![Krok 4](screenshots/krok-4.png)`

| Pytanie | Na co zwrócić uwagę | Odpowiedź | Uwagi |
|---------|---------------------|-----------|---------------------------|
| P1 | czy użytkownik wie, co wpisać w każde pole (etykiety, teksty podpowiedzi) | TAK |  |
| P2 | czy pola są widoczne i ułożone w logicznej kolejności; czy widać, które są wymagane |TAK  |  |
| P3 | czy użytkownik wie, jak działa pole tagów (Enter, przecinek?) i czy treść wymaga Markdowna | NIE | Nie jest ta informacja dostępna w ramach podpowiedzi |
| P4 | czy wpisywany tekst i dodane tagi są widoczne na bieżąco, czy formularz sygnalizuje błędy lub braki | TAK |  |

### Krok 5 – Opublikowanie artykułu

**Akcja użytkownika:** kliknąć przycisk publikacji.  

| Pytanie | Na co zwrócić uwagę | Odpowiedź | Uwagi |
|---------|---------------------|-----------|---------------------------|
| P1 | czy użytkownik potrafi dokończyć publikację bez pomocy | TAK  |  |
| P2 | czy przycisk jest widoczny (położenie, kolor, czy wymaga przewijania) | TAK |  |
| P3 | czy użytkownik wie, że po kliknięciu artykuł zostanie od razu opublikowany (a nie zapisany jako szkic) | TAK |  |
| P4 | czy w trakcie publikacji widać postęp (wskaźnik, blokada przycisku), co się dzieje przy próbie opublikowania pustego formularza | N/A | Artykół publikowany jest od razu i nie da się wysłać niepełnego formularza (wyświetlany jest czytelny błąd) |

### Krok 6 – Obejrzenie opublikowanego artykułu

**Akcja użytkownika:** po publikacji zobaczyć stronę własnego artykułu.  
**Zrzut ekranu:** `![Krok 6](screenshots/krok-6.png)`

| Pytanie | Na co zwrócić uwagę | Odpowiedź | Uwagi |
|---------|---------------------|-----------|---------------------------|
| P1 | czy użytkownik jest w stanie doprowadzić zadanie do końca | TAK |  |
| P2 | czy widać, gdzie jest tytuł, treść, autor, opcje edycji i usunięcia | TAK |  |
| P3 | czy użytkownik rozumie, co wiedzą inni (czy artykuł jest publiczny), i co zrobią przyciski edycji i usunięcia | Częściowo | Przyciski edycji są wyszarzałe, ponownie indykując możliwość bycia nieaktywnymi |
| P4 | czy system potwierdza sukces (komunikat, przekierowanie na stronę artykułu, data publikacji) | Częściowo | Istnieje data publikacji, ale nie ma komunikatu o poprawnym utworzeniu |

**Pytania dla ostatniego kroku:**

| Pytanie | Odpowiedź | Uwagi |
|---------|-----------|---------------------------|
| Czy użytkownik osiągnął swój cel? | TAK |  |
| Czy użytkownik wie, że osiągnął swój cel? | TAK | Mimo braku komunikatu o zakonczeniu zadania urzytkownik może się prosto domyślić z pokazanego widoku, a wpis jest widoczny|

**Zrzut ekranu:** `![Krok 6](screenshots/krok-7.png)`

## 1.3 Ocena heurystyczna (heurystyki Nielsena)
 
Wybrane heurystyki:
 
1. **H1. Widoczność stanu systemu**: czy system na bieżąco informuje, co się dzieje (ładowanie, sukces, błąd, kto jest zalogowany).
2. **H4. Spójność i standardy**: czy nazwy, układ i zachowania są spójne w całej aplikacji i zgodne z tym, do czego użytkownik jest przyzwyczajony z innych serwisów.
3. **H9. Pomoc w rozpoznawaniu, diagnozowaniu i naprawie błędów**: czy komunikaty błędów są zrozumiałe, wskazują przyczynę i sposób naprawy.

 
### H1. Widoczność stanu systemu
 
| Element oceny | Ocena |
|---------------|-------|
| Miejsce, w którym heurystyka jest spełniona | **Krok 3:** po rejestracji w nagłówku widnieje nazwa konta zamiast opcji logowania, więc widać, że użytkownik jest zalogowany. **Kroki 2 i 5:** formularze na bieżąco zgłaszają błędy i braki. **Krok 6:** po publikacji system pokazuje stronę artykułu z datą publikacji. |
| Miejsce, w którym heurystyka jest naruszona | **Krok 3** (po rejestracji) i **krok 6** (po publikacji): brak jawnego komunikatu o powodzeniu operacji. Sukces trzeba wywnioskować ze zmiany widoku. |
| Wpływ na użytkownika | Użytkownik osiąga cel i go rozpoznaje (kroki 3 i 6), ale musi się domyślać, że operacja się udała. Osoba początkująca może mieć chwilę niepewności, czy konto lub artykuł faktycznie powstały. Problem nie blokuje zadania. |
| Istotność (0–4) | **2**  |
| Propozycja poprawy | Dodać krótkie, widoczne potwierdzenia (np. powiadomienie „Konto zostało utworzone” i „Artykuł został opublikowany”), znikające po kilku sekundach, ale czytelne dla czytelników ekranu. |
 
### H4. Spójność i standardy
 
| Element oceny | Ocena |
|---------------|-------|
| Miejsce, w którym heurystyka jest spełniona | **Kroki 1 i 3:** nazwy akcji („Sign up”, „Sign in”, „New Article”) są zrozumiałe i zgodne z konwencjami spotykanymi w serwisach publikacyjnych. **Kroki 2 i 4:** formularze mają czytelne etykiety i logiczną kolejność pól. |
| Miejsce, w którym heurystyka jest naruszona | **Krok 3:** napis „New Article” (główna akcja zadania) jest wyszarzony. **Krok 6:** przyciski edycji są wyszarzone. W typowych interfejsach szary, przygaszony element oznacza element nieaktywny, więc wygląd odbiega od konwencji. |
| Wpływ na użytkownika | Użytkownik może uznać, że akcja jest niedostępna, i jej nie kliknąć albo zawahać się przed kliknięciem. W kroku 3 akcję udało się znaleźć (P1 – TAK), ale jej wygląd obniża czytelność głównej ścieżki. W kroku 6 użytkownik może nie wiedzieć, że może edytować własny artykuł. |
| Istotność (0–4) | **2** |
| Propozycja poprawy | Zwiększyć kontrast i użyć standardowego wyglądu aktywnych elementów (ciemniejszy kolor, wyraźna reakcja na najechanie i fokus). Wyróżnić „New Article” jako główną akcję (np. przycisk lub ikona „+”). Przyciski edycji i usuwania pokazać jako wyraźne przyciski, a usuwanie dodatkowo odróżnić (np. kolor ostrzegawczy). |
 
### H9. Pomoc w rozpoznawaniu, diagnozowaniu i naprawie błędów
 
| Element oceny | Ocena |
|---------------|-------|
| Miejsce, w którym heurystyka jest spełniona | **Krok 2:** po wpisaniu niepoprawnego formatu e-maila pojawia się jasny komunikat, a niewypełnione pola nie pozwalają przejść dalej. **Krok 5:** niepełnego formularza artykułu nie da się wysłać, a system wyświetla czytelny błąd. |
| Miejsce, w którym heurystyka jest naruszona | W wędrówce nie stwierdzono naruszenia tej heurystyki. Nie sprawdzono komunikatów dla zajętej nazwy użytkownika lub adresu e-mail oraz błędów serwera. |
| Wpływ na użytkownika | Użytkownik wie, co poprawić, i nie traci możliwości dokończenia zadania. |
| Istotność (0–4) | **0**  |
| Propozycja poprawy | Utrzymać obecne rozwiązanie. Sprawdzić dodatkowo komunikaty przy zajętej nazwie użytkownika i e-mailu oraz przy niedostępnym serwerze, czy wskazują pole i sposób naprawy. |
 
 
### Zestawienie
 
| Heurystyka | Miejsce | Spełniona / naruszona | Istotność (0–4) | Propozycja poprawy |
|------------|---------|-----------------------|-----------------|--------------------|
| H1 | kroki 3 i 6 (brak komunikatu o sukcesie) | naruszona | 2 | krótkie potwierdzenia po rejestracji i publikacji |
| H1 | kroki 2, 3, 5, 6 (błędy formularzy, nazwa konta w nagłówku, strona artykułu z datą) | spełniona | – | zachować |
| H4 | krok 3 („New Article”) i krok 6 (przyciski edycji) wyszarzone | naruszona | 2 | użyć standardowego wyglądu aktywnych elementów, wyróżnić główną akcję |
| H4 | kroki 1, 2, 3, 4 (nazwy akcji, układ formularzy) | spełniona | – | zachować |
| H9 | kroki 2 i 5 (komunikaty o błędach) | spełniona | 0 | zachować; sprawdzić dodatkowe błędy (zajęta nazwa, błąd serwera) |
 
## 1.4 Wnioski
 
Główne zadanie (założenie konta i publikacja pierwszego artykułu) jest dla persony wykonalne bez pomocy, a cel jest osiągnięty i rozpoznawalny. Interfejs jest przejrzysty, a formularze dobrze chronią przed błędami. Znalezione problemy są małe (istotność 2) i dotyczą głównie komunikowania akcji i statusu, a nie blokowania zadania.
 

**Problemy wspólne dla wędrówki i oceny heurystycznej.** Dwa problemy pojawiły się w obu metodach:
1. wyszarzony wygląd aktywnych elementów,
2. brak jawnego komunikatu o sukcesie.

**Priorytety poprawek**:
1. Nadać głównej akcji „New Article” i przyciskom edycji standardowy, wyraźny wygląd aktywnych elementów (dotyczy dwóch miejsc na głównej ścieżce).
2. Dodać krótkie potwierdzenia po rejestracji i publikacji artykułu.
3. Dodać w formularzu artykułu podpowiedź o działaniu pola tagów i o Markdownie (problem wg wędrówki; formalnie H10, poza wybranymi heurystykami).

**Co system robi dobrze i warto zachować:**
- czytelne nazwy akcji i prosta nawigacja,
- walidacja formularzy z jasnymi komunikatami, która nie pozwala wysłać niepełnych danych,
- widoczna nazwa konta w nagłówku po zalogowaniu,
- natychmiastowa publikacja i przejście na stronę artykułu z datą publikacji.

 
---

# Zadanie 2. Próba zadaniowa i ocena dostępności

## 2.1 Instrukcja wykonania zadania

Tekst przekazywany uczestnikowi, niezawierający informacji o przewidywanej ścieżce:

> Wyobraź sobie, że chcesz opublikować własny artykuł na platformie do blogowania. Otwórz stronę https://demo.realworld.show i opublikuj swój pierwszy artykuł (dowolny temat, wystarczy kilka zdań). Gdy uznasz, że artykuł został opublikowany, powiedz „gotowe”.
>
> Strona jest po angielsku. Jeśli czegoś nie rozumiesz, powiedz to na głos. Możesz zrezygnować w dowolnym momencie.
>
> Do założenia konta użyj wymyślonych danych: dowolnej nazwy użytkownika, adresu e-mail w rodzaju `ux.test.123@example.com` i hasła, którego nie używasz nigdzie indziej. Nie podawaj swoich prawdziwych danych.

**Zasady przeprowadzenia próby:**

- uczestnik pochodzi spoza zespołu i nie zna przewidywanej ścieżki,
- nie zbieramy danych osobowych ,
- nie nagrywamy uczestnika,
- obserwator nie podpowiada.

## 2.2 Notatki obserwatora

| Pole | Wartość |
|------|---------|
| Uczestnik | Uczestnik 1 |
| **Wynik zadania** | ukończone samodzielnie |
| **Całkowity czas wykonania** | 3 min |

**Przebieg próby według kroków:**

| Krok zadania | Czas | Błędne działania | Miejsca zawahania | 
|--------------|------|------------------|-------------------|
| 1. Znalezienie rejestracji |  15s |  |  |  
| 2. Wypełnienie formularza rejestracji | 30s |  |  |  
| 3. Znalezienie tworzenia artykułu | 30s |  |  |  
| 4. Wypełnienie formularza artykułu | 1 min |  | Uczestnik nie był pewnien co powinno być tagiem |  
| 5. Publikacja | 15s |  |  |  
| 6. Potwierdzenie, że artykuł jest opublikowany | 30s |  | Uczestnik nie rozumiał dlaczego wyświetlił mu się ponownie podgląd przed opublikowaniem, gdy w rzeczywistości był to juz podgląd na opublikowany tekst |  


## 2.3 Pytania po wykonaniu zadania

| Pytanie | Odpowiedź uczestnika |
|---------|----------------------|
| Jak łatwe było wykonanie zadania w skali od 1 (bardzo trudne) do 5 (bardzo łatwe)? | 5 |
| Co było najtrudniejsze albo najmniej zrozumiałe? | Wyszarzałe pola były proste do przeoczenia|

## 2.4 Porównanie próby z wędrówką poznawczą i oceną heurystyczną

W przeprowadzonym badaniu uczestnikowi najbardziej przeszkadała prosta pomijalność elementów niewyróżnających się na tle innych. Oraz brak potwierdzenia utworzenia artykułu. Odnosi się to do wcześniej omówionych heurystyk H4 i H9 i jest zgodne z wynikiem ich analizy w zadaniu 1.

## 2.5 Wykonanie zadania wyłącznie klawiaturą

To samo zadanie (rejestracja, tworzenie i publikacja artykułu) wykono bez użycia myszy, wyłącznie klawiszami: `Tab` (następny element), `Shift+Tab` (poprzedni), `Enter` i `Spacja` (aktywacja przycisków i odnośników), strzałki (listy).

**Lista kontrolna:**

| Obszar | Co sprawdzamy | Wynik | Uwagi |
|--------|---------------|-------------------------------|------------|
| Dostępność elementów | czy do każdego odnośnika, pola i przycisku potrzebnego w zadaniu da się dojść klawiszem `Tab` i go aktywować | TAK |  |
| Logiczna kolejność | czy kolejność fokusu zgadza się z układem wizualnym (od góry do dołu, od lewej do prawej) | TAK |  |
| Widoczność fokusu | czy zawsze widać, który element ma fokus (wyraźna ramka) | TAK |  |
| Brak pułapek | czy fokus nie „utyka” (np. w polu tagów, w edytorze) i czy da się z niego wyjść | TAK |  |
| Informowanie o zmianie stanu | czy po rejestracji, błędzie walidacji i publikacji zmiana jest widoczna i zauważalna bez myszy (komunikat, przeniesienie fokusu, zmiana strony) | NIE | Po wyskoczeniu dowolnego błedu gubiony jest focus |
| Ukończenie bez myszy | czy całe zadanie da się wykonać bez myszy | TAK |  |
| Skrót do treści | czy jest sposób na pominięcie nawigacji (np. odnośnik „przejdź do treści”) | NIE |  |



## 2.6 Automatyczna kontrola dostępności

**Wybrane narzędzie:** Lighthouse (kategoria *Accessibility*), wbudowany w Chrome DevTools.

Wyniki analizy przedstawiono w zrzucie ekranu `![Krok 6](screenshots/krok-7.png)`.
Propozycje programu lighthouse to powiększenie czcionki, przyspieszenie javascript

## 2.7 Porównanie kontroli ręcznej i narzędziowej

Kontrola ręczna i badania z uczestnikiem pozwoliła na wskazanie konkretnych elementów, które mogą okazać się frustrujące, natomiast wykorzystanie kontroli narzędziowej pozwoliło na zebranie metryk ilościowych o jakości systemu oraz informacji ogólnych w ramach raportu takich jak zbyt mała czcionka, czy zasugerowanie usprawnienia algorytmów JavaScript

