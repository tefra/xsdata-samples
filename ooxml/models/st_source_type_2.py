from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://schemas.openxmlformats.org/spreadsheetml/2006/main"


class StSourceType2(StrEnum):
    WORKSHEET = "worksheet"
    EXTERNAL = "external"
    CONSOLIDATION = "consolidation"
    SCENARIO = "scenario"
