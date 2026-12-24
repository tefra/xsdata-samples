from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


class CodeHoldingCategoryBaseTypeValue(StrEnum):
    NON_PRECISION = "NON_PRECISION"
    CAT_I = "CAT_I"
    CAT_II_III = "CAT_II_III"
