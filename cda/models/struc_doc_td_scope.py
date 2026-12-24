from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:hl7-org:v3"


class StrucDocTdScope(StrEnum):
    ROW = "row"
    COL = "col"
    ROWGROUP = "rowgroup"
    COLGROUP = "colgroup"
