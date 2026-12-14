import pytest

from embed import similarity


def test_same_direction_is_one():
    assert similarity([1, 0], [1, 0]) == pytest.approx(1.0)


def test_right_angle_is_zero():
    assert similarity([1, 0], [0, 1]) == pytest.approx(0.0)


def test_opposite_is_minus_one():
    assert similarity([1, 0], [-1, 0]) == pytest.approx(-1.0)


def test_length_does_not_matter():
    assert similarity([1, 0], [2, 0]) == pytest.approx(1.0)


def test_matches_hand_calculation():
    assert similarity([1, 2], [3, 5]) == pytest.approx(0.997, abs=0.001)


def test_works_with_three_numbers():
    assert similarity([1, 0, 0], [0, 0, 1]) == pytest.approx(0.0)
