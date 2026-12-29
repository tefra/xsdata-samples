from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


class StMailMergeSourceType(StrEnum):
    DATABASE = "database"
    ADDRESS_BOOK = "addressBook"
    DOCUMENT1 = "document1"
    DOCUMENT2 = "document2"
    TEXT = "text"
    EMAIL = "email"
    NATIVE = "native"
    LEGACY = "legacy"
    MASTER = "master"
