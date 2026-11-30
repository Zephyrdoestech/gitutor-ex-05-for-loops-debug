from src.sum_inclusive import sum_inclusive


def test_sums_through_n_inclusive():
    assert sum_inclusive(5) == 15
    assert sum_inclusive(10) == 55


def test_handles_n_equals_one():
    assert sum_inclusive(1) == 1
