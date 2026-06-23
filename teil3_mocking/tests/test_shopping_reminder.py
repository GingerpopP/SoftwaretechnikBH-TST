"""
Tests fuer ShoppingReminder.

Begruendung fuer das Mocking (siehe auch README A3):
Die Methode `date.today()` liefert je nach Tag, an dem die Tests
laufen, ein anderes Ergebnis. Ohne Mocking waeren diese Tests
nicht deterministisch - sie wuerden nur an einem von sieben
Wochentagen wirklich pruefen, ob `is_shopping_day()` korrekt True
liefert, und an den anderen sechs Tagen waere der relevante
Codepfad gar nicht testbar. Durch das Mocken von `date.today()`
koennen wir jeden Wochentag gezielt simulieren und alle Zweige der
Methode mit einem deterministischen, schnellen Test abdecken.
"""

import sys
import os
from datetime import date
from unittest.mock import patch

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

import shopping_reminder
from shopping_reminder import ShoppingReminder


def test_is_shopping_day_true_on_sunday():
    reminder = ShoppingReminder()
    with patch.object(shopping_reminder, "date") as mock_date:
        mock_date.today.return_value = date(2026, 6, 21)  # ein Sonntag
        assert reminder.is_shopping_day() is True


def test_is_shopping_day_false_on_wednesday():
    reminder = ShoppingReminder()
    with patch.object(shopping_reminder, "date") as mock_date:
        mock_date.today.return_value = date(2026, 6, 24)  # ein Mittwoch
        assert reminder.is_shopping_day() is False


def test_days_until_shopping_day_from_wednesday():
    reminder = ShoppingReminder()
    with patch.object(shopping_reminder, "date") as mock_date:
        mock_date.today.return_value = date(2026, 6, 24)  # Mittwoch
        assert reminder.days_until_shopping_day() == 4


def test_days_until_shopping_day_is_zero_on_sunday():
    reminder = ShoppingReminder()
    with patch.object(shopping_reminder, "date") as mock_date:
        mock_date.today.return_value = date(2026, 6, 21)  # Sonntag
        assert reminder.days_until_shopping_day() == 0
