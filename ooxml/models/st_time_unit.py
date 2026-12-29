from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/chart"


class StTimeUnit(StrEnum):
    DAYS = "days"
    MONTHS = "months"
    YEARS = "years"
