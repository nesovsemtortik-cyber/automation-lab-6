from app import multiply, is_positive


def test_multiply():
    assert multiply(3, 4) == 12


def test_multiply_zero():
    assert multiply(7, 0) == 0


def test_is_positive():
    assert is_positive(5)
    assert not is_positive(-2)
