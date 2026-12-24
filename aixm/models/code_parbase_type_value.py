from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


class CodeParbaseTypeValue(StrEnum):
    FPN16 = "FPN16"
    FPN62 = "FPN62"
    GPN22 = "GPN22"
    GPN25 = "GPN25"
    MPN14_K = "MPN14K"
    TPN19 = "TPN19"
