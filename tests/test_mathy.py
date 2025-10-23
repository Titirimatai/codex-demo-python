import pytest
from codex_demo.mathy import add, fibo

def test_add_numbers():
    assert add(40, 2) == 42

@pytest.mark.parametrize("n, expected_last", [(0, 0), (1, 1), (5, 5), (10, 55)])
def test_fibo_values(n, expected_last):
    seq = fibo(n)
    assert seq[-1] == expected_last

def test_fibo_negative_raises():
    with pytest.raises(ValueError):
        fibo(-1)
