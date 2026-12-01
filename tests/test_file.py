import json

import pytest

from catalog.errors import (
    BreakFileError,
    DuplicateIdError,
    InvalidItemError,
    UnsupportedFormatVersionError,
)
from catalog.models import FORMAT_VERSION, Catalog, Classroom


def test_round_trip_1(tmp_path):
    path = tmp_path / "cat.json"

    cat1 = Catalog()
    cat1.add(Classroom("A-1001", "Лекция-1", "лекционная", 2000, 3, "a"))
    cat1.add(Classroom("B-10", "Лекция-2", "лекционная", 1988, 1, "b"))
    cat1.add(Classroom("S", "спортивный зал", "спортивная", 2000, 2, "C"))

    cat1.save(path)

    cat2 = Catalog()
    cat2.add(Classroom("A-1002", "Лекция-3", "лекционная", 2000, 3, "a"))
    cat2.load(path)

    assert cat2.get("A-1002") is None
    assert len(cat2) == len(cat1)  
    for item_id in ["A-1001", "B-10", "S"]:
        assert cat2.get(item_id) == cat1.get(item_id)

def test_format_version(tmp_path):
    path = tmp_path / "cat.json"
    cat = Catalog()
    cat.add(Classroom("A-101", "Лекция", "лекционная", 1990, 2, "A"))
    cat.save(str(path))

    with open(path, encoding="utf-8") as f:
        doc = json.load(f)
    assert doc["format_version"] == FORMAT_VERSION


def test_unsupported_version(tmp_path):
    path = tmp_path / "cat.json"
    path.write_text(
        json.dumps({"format_version": FORMAT_VERSION+1, "items": []}),
        encoding="utf-8",
    )
    cat = Catalog()
    with pytest.raises(UnsupportedFormatVersionError):
        cat.load(str(path))

@pytest.mark.parametrize("bad_content", [
    "{",
    "[]",
    '{"format_version": 1}',
    '{"format_version": 1, "items": {}}',
    '{"format_version": 1, "items": ["строка"]}',
])
def test_break_file(tmp_path, bad_content):
    path = tmp_path / "cat.json"
    path.write_text(bad_content, encoding="utf-8")
    cat = Catalog()
    with pytest.raises(BreakFileError):
        cat.load(str(path))

def test_atomicity_1(tmp_path):
    path = tmp_path / "cat.json"
    path.write_text(
        json.dumps({
            "format_version": FORMAT_VERSION,
            "items": [
                {"id": "A-202", "name": "name1", "category": "A", "year": 2000, "floor": 1, "section": "A"},
                {"id": "C-303", "name": "name2", "category": "C", "year": 2000, "floor": -5, "section": "C"},
            ],
        }),
        encoding="utf-8",
    )

    cat = Catalog()
    cat.add(Classroom("A-1", "Лекция", "лекционная", 1990, 2, "A"))

    with pytest.raises(InvalidItemError):
        cat.load(str(path))

    assert len(cat) == 1
    assert cat.get("A-1") is not None
    assert cat.get("A-202") is None
    assert cat.get("C-303") is None


def test_load_atomicity_2(tmp_path):
    path = tmp_path / "cat.json"
    path.write_text(
        json.dumps({
            "format_version": FORMAT_VERSION,
            "items": [
                {"id": "A-1", "name": "name1", "category": "A", "year": 2000, "floor": 1, "section": "B"},
                {"id": "A-1", "name": "name2", "category": "A", "year": 2007, "floor": 2, "section": "C"},
            ],
        }),
        encoding="utf-8",
    )

    cat = Catalog()
    cat.add(Classroom("Z-9", "Спортивный зал", "спортивная", 1990, 1, "Z"))

    with pytest.raises(DuplicateIdError):
        cat.load(str(path))

    assert len(cat) == 1
    assert cat.get("Z-9") is not None