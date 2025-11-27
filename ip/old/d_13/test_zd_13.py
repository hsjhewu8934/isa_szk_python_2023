import pytest

from zd_13 import calculate_total

def test_empty():
    assert calculate_total([]) == 0 

#def tes_e2():
#    assert calculate_total(None) == 0

def test_disc():
    assert calculate_total([2,3,5],10) == 9

def test_ujemne():
    with pytest.raises(ValueError):
        calculate_total([2,-3,5],10)

def test_ujemne2():        
   with pytest.raises(ValueError):
        calculate_total([2,3,5],200) 

