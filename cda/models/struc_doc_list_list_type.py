from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class StrucDocListListType(StrEnum):
    ORDERED = "ordered"
    UNORDERED = "unordered"
