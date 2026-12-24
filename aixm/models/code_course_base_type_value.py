from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


class CodeCourseBaseTypeValue(StrEnum):
    TRUE_TRACK = "TRUE_TRACK"
    MAG_TRACK = "MAG_TRACK"
    TRUE_BRG = "TRUE_BRG"
    MAG_BRG = "MAG_BRG"
    HDG = "HDG"
    RDL = "RDL"
