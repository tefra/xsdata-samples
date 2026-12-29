from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/drawingml/2006/main"


class StTextStrikeType(StrEnum):
    NO_STRIKE = "noStrike"
    SNG_STRIKE = "sngStrike"
    DBL_STRIKE = "dblStrike"
