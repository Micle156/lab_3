import json
from dataclasses import asdict, dataclass
from datetime import date

from .errors import (
    BreakFileError,
    DuplicateIdError,
    InvalidItemError,
    ObjectNotFoundError,
    UnsupportedFormatVersionError,
)

FORMAT_VERSION = 1

@dataclass
class Classroom:
    id: str
    name: str
    category: str
    year: int
    floor: int
    section: str

    def __post_init__(self):
        if not isinstance(self.id, str):
            raise InvalidItemError("id должно быть строкой")
        if not self.id.strip():
            raise InvalidItemError("id не может быть пустой")
        if not isinstance(self.name, str):
            raise InvalidItemError("название является строкой")
        if not self.name.strip():
            raise InvalidItemError("название не может быть пустым")
        if not isinstance(self.category, str):
            raise InvalidItemError("категория должна быть строкой")
        if not self.category.strip():
            raise InvalidItemError("категория не может быть пустой")
        if not isinstance(self.year, int):
            raise InvalidItemError("год должен быть числом")
        if self.year <= 0 or self.year > date.today().year:
            raise InvalidItemError("год должен наступить")
        if not isinstance(self.floor, int):
            raise InvalidItemError("этаж должен быть числом")
        if self.floor <= 0:
            raise InvalidItemError("этаж не может быть <=0")
        if not isinstance(self.section, str):
            raise InvalidItemError("секция должна быть строкой")
        if not self.section.strip():
            raise InvalidItemError("секция не должна быть пустой")


class Catalog:
    def __init__(self):
        self._item = {}

    def add(self, item):
        if not isinstance(item, Classroom):
            raise TypeError("ожидается Classroom")
        if item.id in self._item:
            raise DuplicateIdError("id должен быть уникальным")
        self._item[item.id] = item

    def get(self, item_id):
        if item_id in self._item:
            return self._item[item_id]
        else:
            return None

    def remove(self, item_id):
        try:
            del self._item[item_id]
        except KeyError:
            raise ObjectNotFoundError(
                "нет аудитории с этим id") from None

    def find_by_category(self, category):
        kab_category = []
        for item_id in self._item:
            kab = self._item[item_id]
            if kab.category == category:
                kab_category.append(kab)
        return kab_category

    def find_by_name(self, query):
        kab_name = []
        for item_id in self._item:
            kab = self._item[item_id]
            if query.lower() in kab.name.lower():
                kab_name.append(kab)
        return kab_name

    def __len__(self):
        return len(self._item)

    def __iter__(self):
        return iter(self._item.values())

    def __contains__(self, item_id):
        return item_id in self._item

    def load(self, path):
        new_item = {}
        try:
            with open(path, "r", encoding="utf-8") as f:
                doc = json.load(f)
        except (FileNotFoundError, json.JSONDecodeError):
            raise BreakFileError("файл не найден или некорректный")
        if not isinstance(doc, dict):
            raise BreakFileError("В файле не словарь")
        vers = doc.get("format_version")
        if vers != FORMAT_VERSION:
            raise UnsupportedFormatVersionError("формат версии не совпадает")
        if not isinstance(doc.get("items"), list):
            raise BreakFileError("item должен быть списком")
        for raw in doc.get("items"):
            try:
                obj = Classroom(**raw)
            except TypeError:
                raise BreakFileError("некорректный элемент")
            if obj.id in new_item:
                raise DuplicateIdError("id должен быть уникален")
            new_item[obj.id] = obj
        self._item = new_item


    def save(self, path):
        kab = []
        for item in self._item.values():
            kab.append(asdict(item))
        doc = {
            "format_version": FORMAT_VERSION,
            "items": kab
        }
        with open(path, "w", encoding="utf-8") as f:
            json.dump(doc, f, ensure_ascii=False, indent=3)