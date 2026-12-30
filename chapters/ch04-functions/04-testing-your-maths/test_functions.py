"""Tests that pytest finds and runs by itself."""

from main import is_leap_year, round_to_nearest


def test_century_years():
    assert is_leap_year(2000)
    assert not is_leap_year(1900)


def test_rounding_goes_both_ways():
    assert round_to_nearest(42, 5) == 40
    assert round_to_nearest(43, 5) == 45
