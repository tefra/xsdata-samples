from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


class StRefMode(StrEnum):
    A1 = "A1"
    R1_C1 = "R1C1"
