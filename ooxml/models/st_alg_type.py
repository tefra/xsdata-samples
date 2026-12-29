from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = (
    "http://schemas.openxmlformats.org/officeDocument/2006/sharedTypes"
)


class StAlgType(StrEnum):
    TYPE_ANY = "typeAny"
    CUSTOM = "custom"
