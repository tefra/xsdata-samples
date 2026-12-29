from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


class StBuiltInUnit(StrEnum):
    HUNDREDS = "hundreds"
    THOUSANDS = "thousands"
    TEN_THOUSANDS = "tenThousands"
    HUNDRED_THOUSANDS = "hundredThousands"
    MILLIONS = "millions"
    TEN_MILLIONS = "tenMillions"
    HUNDRED_MILLIONS = "hundredMillions"
    BILLIONS = "billions"
    TRILLIONS = "trillions"
