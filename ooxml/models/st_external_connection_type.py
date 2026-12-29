from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


class StExternalConnectionType(StrEnum):
    GENERAL = "general"
    TEXT = "text"
    MDY = "MDY"
    DMY = "DMY"
    YMD = "YMD"
    MYD = "MYD"
    DYM = "DYM"
    YDM = "YDM"
    SKIP = "skip"
    EMD = "EMD"
