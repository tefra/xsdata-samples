from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


class HeightGradeEnum1(StrEnum):
    ABOVE_GRADE = "aboveGrade"
    AT_GRADE = "atGrade"
    BELOW_GRADE = "belowGrade"
    EXTENDED = "_extended"
