from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


class StMdxSetOrder(StrEnum):
    U = "u"
    A = "a"
    D = "d"
    AA = "aa"
    AD = "ad"
    NA = "na"
    ND = "nd"
