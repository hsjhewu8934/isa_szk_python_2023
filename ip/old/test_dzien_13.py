
from dzien_13 import operation

def test_operation():
    wynikowa_lista = operation(False,True)
    assert len(wynikowa_lista) == 1
