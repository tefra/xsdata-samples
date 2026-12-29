from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


class StFormulaExpression(StrEnum):
    REF = "ref"
    REF_ERROR = "refError"
    AREA = "area"
    AREA_ERROR = "areaError"
    COMPUTED_AREA = "computedArea"
