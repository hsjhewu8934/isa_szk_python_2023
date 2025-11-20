import pytest
from plik1 import division


def test_divixion_by_zero():
    with pytest.raises(ZeroDivisionError, match="zero"):
        division(10, 0)



