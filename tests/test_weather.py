"""Starter tests for the weather module.

These tests deliberately cover only ordinary examples. They show how pytest works,
but they are not a sufficient test suite for the specification in SPECIFICATION.md.
"""

from weather import (
    average_temperature,
    filter_by_temperature,
    hottest_measurement,
    parse_measurement,
    parse_time,
)
import pytest



def test_parse_time_regular_time():
    assert parse_time("14:21") == 861


def test_parse_measurement_regular_line():
    assert parse_measurement("Köln;14:21;21.7") == ("Köln", 861, 21.7)


def test_filter_by_temperature_regular_values():
    measurements = [
        ("Köln", 600, 10.0),
        ("Düsseldorf", 720, 18.5),
        ("Bonn", 900, 25.0),
    ]

    assert filter_by_temperature(measurements, 15.0, 20.0) == [
        ("Düsseldorf", 720, 18.5)
    ]


def test_average_temperature_regular_values():
    measurements = [
        ("Köln", 600, 10.0),
        ("Köln", 720, 20.0),
    ]

    assert average_temperature(measurements, "Köln") == 15.0


def test_hottest_measurement_with_unique_maximum():
    measurements = [
        ("Köln", 600, 10.0),
        ("Düsseldorf", 720, 25.0),
        ("Bonn", 900, 20.0),
    ]

    assert hottest_measurement(measurements) == ("Düsseldorf", 720, 25.0)

def test_filter_by_temperature_invalid_range():
    measurements = [
        {"temperature": 20},
        {"temperature": 25},
        {"temperature": 30},
    ]

    with pytest.raises(ValueError):
        filter_by_temperature(measurements, lower=30, upper=20)


@pytest.mark.parametrize(
    "time_text",
    [
        "",             # komplett leer
        "1230",         # Doppelpunkt fehlt
        "12:30:45",     # zu viele Bestandteile
        ":30",          # Stunde fehlt
        "12:",          # Minute fehlt
        "abc:30",       # Stunde nicht numerisch
        "12:xx",        # Minute nicht numerisch
        "24:00",        # Stunde zu groß
        "12:60",        # Minute zu groß
        "-1:30",        # negative Stunde
        "12:-1",        # negative Minute
        "25:30",        # Stunde deutlich zu groß
        "10:99",        # Minute deutlich zu groß
        "1.5:30",       # keine ganze Zahl als Stunde
        "12:3.5",       # keine ganze Zahl als Minute
        "12::30",       # doppelter Doppelpunkt
    ],
)
def test_parse_time_invalid(time_text):
    with pytest.raises(ValueError):
        parse_time(time_text)


def test_parse_measurement_integer_instead_of_string():
    with pytest.raises(ValueError):
        parse_measurement(12.3)

def test_parse_measurement_invalid():
    invalid_lines = [
        123,                    # falscher Datentyp
        "Köln;14:21",            # zu wenige Felder
        "Köln;14:21;21.7;extra", # zu viele Felder
        ";14:21;21.7",           # kein Stadtname
        "Köln;14:21;warm",        # Temperatur ungültig
    ]

    for line in invalid_lines:
        with pytest.raises(ValueError):
            parse_measurement(line)


def test_filter_by_temperature():
    measurements = [
        ("Köln", 500, 10.0),
        ("Bonn", 600, 20.0),
        ("Berlin", 700, 30.0),
        ("Köln", 800, 20.0),
    ]

    result = filter_by_temperature(measurements, 10.0, 20.0)

    assert result == [
        ("Köln", 500, 10.0),
        ("Bonn", 600, 20.0),
        ("Köln", 800, 20.0),
    ]

    assert result is not measurements
    assert measurements == [
        ("Köln", 500, 10.0),
        ("Bonn", 600, 20.0),
        ("Berlin", 700, 30.0),
        ("Köln", 800, 20.0),
    ]


def test_filter_invalid_range():
    with pytest.raises(ValueError):
        filter_by_temperature([], 30.0, 10.0)