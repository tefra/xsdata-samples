from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


class StMdxFunctionType(StrEnum):
    M = "m"
    V = "v"
    S = "s"
    C = "c"
    R = "r"
    P = "p"
    K = "k"
