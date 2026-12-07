import pytest

from catalog.errors import DuplicateIdError, ObjectNotFoundError
from catalog.models import Catalog, Classroom


@pytest.fixture
def empty_catalog():
    return Catalog()

@pytest.fixture
def catalog_with_item():
    cat = Catalog()
    cat.add(Classroom("A-101", "Лекционная", "лекционная", 1990, 2, "A"))
    cat.add(Classroom("K-202", "Компьютерный класс", "лаборатория", 2005, 1, "K"))
    cat.add(Classroom("C-303", "Семинарская", "семинарская", 2000, 3, "C"))
    return cat

def test_catalog_1(empty_catalog):
    obj = Classroom("A-101", "Лекционная", "лекционная", 1990, 2, "A")
    empty_catalog.add(obj)
    assert empty_catalog.get("A-101") == obj

def test_catalog_2(empty_catalog):
    assert empty_catalog.get("qww") is None

def test_catalog_3(catalog_with_item):
    catalog_with_item.remove("K-202")
    assert catalog_with_item.get("K-202") is None
    assert len(catalog_with_item) == 2

def test_catalog_4(catalog_with_item):
    with pytest.raises(ObjectNotFoundError):
        catalog_with_item.remove("B-1")

def test_catalog_5(empty_catalog):
    obj1 = Classroom("A", "Лекционная", "лекционная", 1990, 2, "A")
    obj2 = Classroom("A", "лаборатория", "лабораторная", 2000, 1, "A")
    empty_catalog.add(obj1)
    with pytest.raises(DuplicateIdError):
        empty_catalog.add(obj2)
    assert len(empty_catalog) == 1
    assert empty_catalog.get("A") == obj1

def test_catalog_6(catalog_with_item):
    result = catalog_with_item.find_by_category("лаборатория")
    assert len(result) == 1
    assert result[0].id == "K-202"

def test_catalog_7(catalog_with_item):
    assert catalog_with_item.find_by_category("несуществующая") == []

def test_catalog_8(catalog_with_item):
    result = catalog_with_item.find_by_category("лекционная")
    result.clear()
    assert len(catalog_with_item) == 3

@pytest.mark.parametrize("query", ["КОМПЬЮТ", "компьют", "Компьют"])
def test_catalog_9(catalog_with_item, query):
    result = catalog_with_item.find_by_name(query)
    assert len(result) == 1
    assert result[0].id == "K-202"

def test_catalog_10(catalog_with_item):
    assert catalog_with_item.find_by_name("несуществующая") == []

def test_catalog_11(catalog_with_item):
    ids1 = [item.id for item in catalog_with_item]
    ids2 = [item.id for item in catalog_with_item]
    assert(ids1 == ids2 == ["A-101", "K-202", "C-303"])

def test_catalog_12(empty_catalog):
    obj = Classroom("A", "Лекция", "Лекционная", 1999, 2, "A")
    empty_catalog.add(obj)
    assert "A" in empty_catalog._by_category["Лекционная"]

def test_catalog_13(catalog_with_item):
    catalog_with_item.remove("K-202")
    assert "K-202" not in catalog_with_item._by_category.get("лаборатория", set())