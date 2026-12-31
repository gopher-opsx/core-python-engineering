import pytest


def solve(fee):
    assert fee(19) == 4
    assert fee(20) == 0
    assert fee(21) == 0
    with pytest.raises(ValueError):
        fee(-1)
