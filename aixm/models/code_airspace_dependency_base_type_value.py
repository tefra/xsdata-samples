from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


class CodeAirspaceDependencyBaseTypeValue(StrEnum):
    FULL_GEOMETRY = "FULL_GEOMETRY"
    HORZ_PROJECTION = "HORZ_PROJECTION"
