from datetime import date

import pytest

from catalog.errors import InvalidItemError
from catalog.models import Classroom

"""корректный тест"""

def test_models_1():
    obj = Classroom("A", "Лекция", "лекционная", 1990, 1, "A")
    assert obj.id == "A"
    assert obj.name == "Лекция"
    assert obj.category == "лекционная"
    assert obj.year == 1990
    assert obj.floor == 1
    assert obj.section == "A"

"""некорректный тесты"""

@pytest.mark.parametrize("bad_args", [
    ("", "ЛК", "лекционная", 2007, 2, "A"),
    ("   ", "ЛК", "лекционная", 2007, 2, "A"),
    ("A-1", "", "лекционная", 2007, 2, "A"),
    ("A-2", "   ", "лекционная", 899, 2, "A"),
    ("A", "ЛК", "", 1999, 2, "A"),
    ("A-1", "ЛК", "лекционная", -1, 2, "A"),
    ("A-3", "ЛК", "лекционная", date.today().year+1, 2, "A"),
    ("A-3", "ЛК", "лекционная", 2008, -1, "A"),
    ("B", "ЛК", "лекционная", 1980, 2, ""),
    ("A", "ЛК", "лекционная", 2010, 2, "   "),
    (123, "ЛК", "лекционная", 1990, 2, "A"),
    ("A", 123, "лекционная", 1990, 2, "A"),
    ("A-1", "ЛК", 123, 1990, 2, "A"),
    ("A-1", "ЛК", "лекционная", 1990, 2, 123),
    ("A-101", "Лекционная", "   ", 1990, 2, "A"),
])
def test_models_2(bad_args):
    with pytest.raises(InvalidItemError):
        Classroom(*bad_args)