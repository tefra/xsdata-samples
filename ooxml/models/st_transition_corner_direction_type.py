from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


class StTransitionCornerDirectionType(StrEnum):
    LU = "lu"
    RU = "ru"
    LD = "ld"
    RD = "rd"
