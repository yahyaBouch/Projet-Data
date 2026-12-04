from regles import est_coherent


def test_velos_normaux():
    assert est_coherent(10, 35) is True


def test_zero_velo():
    assert est_coherent(0, 35) is True


def test_velos_negatifs():
    assert est_coherent(-1, 35) is False


def test_trop_de_velos():
    assert est_coherent(40, 35) is False