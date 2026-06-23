# Einsendeaufgabe TST-E1: Testen (MealPlan-Projekt)

Sprache: Python 3.12, Test-Framework: pytest, Mocking: `unittest.mock`.
Domäne: MealPlan (Wochenmenüplaner) – Einkaufsliste & Warenkorb.

Tests ausführen:
```
pip install pytest
python3 -m pytest teil1_unittests/tests/ teil2_shoppingcart/tests/ teil3_mocking/tests/ -v
```
Vollständiger Testlauf zum Beleg: `mock_durchlauf.txt`.

---

## A1 — Unit-Tests für eigenen Code (Teil 1, Pflicht)

`teil1_unittests/src/shopping_list.py` + `teil1_unittests/tests/test_shopping_list.py`

`ShoppingList` aggregiert Zutaten aus dem MealPlan-Wochenplan zu einer
Einkaufsliste. 7 Tests, davon:
- 2× `ValueError` (negativer Preis, Menge ≤ 0)
- 1× **Pflicht-Exception-Test**: `average_item_price()` auf leerer Liste
  wirft die eigene Exception `EmptyShoppingListError` statt eines
  rohen `ZeroDivisionError`.

## A2 — TDD Shopping Cart (Teil 2, Pflicht)

`teil2_shoppingcart/` — eigenständiges Mini-Projekt, ausschließlich
im TDD-Modus entwickelt. Git-History zeigt pro Feature die Folge
**red → green → refactor** als einzelne Commits:

| Feature | Commits |
|---|---|
| Scaffold | `scaffold: leeres Cart-Modul...` |
| 1. add_item | `red:` → `green:` → `refactor:` (Tupel → Dataclass) |
| 2. remove_item | `red:` → `green:` → `refactor:` (Liste → dict) |
| 3. get_total | `red:` → `green:` → `refactor:` (Schleife → generator) |
| 4. Exception bei unbekanntem Artikel | `red:` → `green:` → `refactor:` (Typhints, `_ensure_known`) |
| Nachträglicher Fix | `fix(ai-review): add_item addiert Menge...` |

Mit `git log --oneline` ist der komplette Weg sichtbar, nicht nur
der Endzustand. Grundfunktionalität (Hinzufügen, Entfernen, Summe,
Fehlerbehandlung) ist vorhanden; nicht implementiert sind z. B.
Mengenrabatte oder Versandkosten — bewusst außerhalb des Scopes.

## A3 — Mocking (Teil 3, gewählte Alternative)

`teil3_mocking/src/shopping_reminder.py` + `.../tests/test_shopping_reminder.py`

`ShoppingReminder.is_shopping_day()` hängt direkt von `date.today()`
ab, um zu prüfen, ob heute (Sonntag) der wöchentliche Einkaufstag im
MealPlan-Workflow ist.

**Begründung für das Mocking:** `date.today()` liefert je nach
Ausführungstag ein anderes Ergebnis. Ohne Mocking wäre der Test nur
an einem von sieben Wochentagen für die "True"-Seite aussagekräftig,
die anderen sechs Tage wären gar nicht gezielt testbar — der Test
wäre nicht deterministisch und nicht wiederholbar in CI. Durch
`unittest.mock.patch.object(shopping_reminder, "date")` wird das
Systemdatum durch ein festes Datum ersetzt, sodass beide Zweige
(Sonntag / Nicht-Sonntag) sowie `days_until_shopping_day()` für
beliebige Wochentage deterministisch und in Millisekunden getestet
werden, statt auf den "richtigen" Tag warten zu müssen.

*(Teil 4, Mutation Testing, wurde bewusst nicht gewählt: `mutmut`
benötigt laut offizieller Doku Fork-Support und läuft auf Windows
nur unter WSL — zusätzlicher Infrastruktur-Aufwand ohne fachlichen
Mehrwert für diese Abgabe.)*

## A4 — Mutation Testing

Nicht Teil dieser Abgabe (siehe A3).

## A5 — KI-Nutzung: Prompt, Ausgabe, eigene Kritik

**Eingesetztes Werkzeug:** Claude (Anthropic), eingesetzt für Code-
und Test-Erstellung in Teil 1–3 dieser Abgabe.

**Prompt (sinngemäß):** "Baue mir Teil 1 (Unit-Tests + 1 Exception)
mit MealPlan-Einkaufslisten-Logik, Teil 2 als echtes TDD-Mini-Projekt
Shopping Cart mit red→green→refactor-Commits pro Feature, und Teil 3
als Mocking-Beispiel mit einer 'unangenehmen' Methode (Zeit/Zufall/
Netzwerk/DB) aus der MealPlan-Domäne."

**KI-Ausgabe:** Lauffähiger Code in allen drei Teilen, 16 grüne
Tests, vollständige Git-History mit den oben gelisteten Commits.

**Eigene Kritik — übersehene Edge-Cases der KI-Ausgabe:**

1. **Inkonsistentes Mengen-Verhalten beim doppelten Hinzufügen
   (korrigiert).** `ShoppingList.add_item` (Teil 1) addiert die
   Menge, wenn ein Artikel zweimal hinzugefügt wird. `Cart.add_item`
   (Teil 2) hat in der ursprünglichen KI-Ausgabe die Menge beim
   zweiten Aufruf stattdessen **überschrieben** — fachlich falsch
   und inkonsistent zu Teil 1. Korrektur: zusätzlicher Test
   `test_add_same_item_twice_merges_quantity`, der den Fehler erst
   sichtbar machte (RED), danach Fix in `add_item` (GREEN), siehe
   Commit `fix(ai-review): ...`.

2. **Case-Sensitivität bei Artikelnamen (nicht behoben, dokumentiert).**
   Sowohl `ShoppingList` als auch `Cart` behandeln `"Apfel"` und
   `"apfel"` als zwei unterschiedliche Artikel. In einer echten
   MealPlan-App mit Freitext-Eingabe wäre das ein relevanter
   Edge-Case (z. B. Normalisierung über `.lower().strip()`). Bewusst
   nicht behoben, da außerhalb des Aufgabenumfangs dieser
   Testing-Abgabe — hier dokumentiert statt stillschweigend
   ignoriert.

3. **Zeitzonen-Naivität in `ShoppingReminder` (nicht behoben,
   dokumentiert).** `date.today()` verwendet die lokale Systemzeit
   ohne Zeitzonenbezug. Für eine Web-App mit Nutzern in
   unterschiedlichen Zeitzonen müsste der "Einkaufstag" eigentlich
   pro Nutzer-Zeitzone bestimmt werden, nicht serverseitig. Für den
   Zweck dieser Mocking-Demonstration bewusst ignoriert, aber als
   Limitation festgehalten.
