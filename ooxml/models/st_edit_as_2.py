from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:schemas-microsoft-com:vml"


class StEditAs2(StrEnum):
    CANVAS = "canvas"
    ORGCHART = "orgchart"
    RADIAL = "radial"
    CYCLE = "cycle"
    STACKED = "stacked"
    VENN = "venn"
    BULLSEYE = "bullseye"
