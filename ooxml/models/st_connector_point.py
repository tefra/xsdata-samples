from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/diagram"


class StConnectorPoint(StrEnum):
    AUTO = "auto"
    B_CTR = "bCtr"
    CTR = "ctr"
    MID_L = "midL"
    MID_R = "midR"
    T_CTR = "tCtr"
    B_L = "bL"
    B_R = "bR"
    T_L = "tL"
    T_R = "tR"
    RADIAL = "radial"
