from src.plik_do_testowania import operation


def test_operation():
    wynikowa_lista = operation(True, True)

    assert len(wynikowa_lista) == 1


def test_operation_adds_number_fro_valid_range():
    wynikowa_lista = operation(True, True)

    assert 1 < wynikowa_lista[0] < 7
