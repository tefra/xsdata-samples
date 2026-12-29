from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


class StMailMergeDest(StrEnum):
    NEW_DOCUMENT = "newDocument"
    PRINTER = "printer"
    EMAIL = "email"
    FAX = "fax"
