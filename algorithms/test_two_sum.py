from two_sum import two_sum


def test_first_two_numbers():
    assert two_sum([2, 7, 11, 15], 9) == [0, 1]


def test_last_two_numbers():
    assert two_sum([3, 2, 4], 6) == [1, 2]


def test_same_number_twice():
    assert two_sum([3, 3], 6) == [0, 1]
