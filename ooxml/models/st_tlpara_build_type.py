from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


class StTlparaBuildType(StrEnum):
    ALL_AT_ONCE = "allAtOnce"
    P = "p"
    CUST = "cust"
    WHOLE = "whole"
