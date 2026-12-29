from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/diagram"


class StHierBranchStyle(StrEnum):
    L = "l"
    R = "r"
    HANG = "hang"
    STD = "std"
    INIT = "init"
