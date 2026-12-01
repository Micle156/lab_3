class CatalogError(Exception):
    """базовое исключение каталога"""


class InvalidItemError(CatalogError):
    """некорректно заданная учебная аудитория"""


class DuplicateIdError(CatalogError):
    """дубликат id"""


class ObjectNotFoundError(CatalogError):
    """не найден объект по id"""


class UnsupportedFormatVersionError(CatalogError):
    """несоответствие формата версий"""


class BreakFileError(CatalogError):
    """невалидный файл"""