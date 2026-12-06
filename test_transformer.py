from transformer import compter


def test_compter_mecaniques():
    types = [{"mechanical": 7}, {"ebike": 3}]
    assert compter(types, "mechanical") == 7


def test_compter_cle_absente():
    types = [{"mechanical": 7}]
    assert compter(types, "ebike") == 0


def test_compter_liste_vide():
    assert compter([], "mechanical") == 0