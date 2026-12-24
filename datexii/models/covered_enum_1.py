from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


class CoveredEnum1(StrEnum):
    COVERED = "covered"
    NOT_COVERED = "notCovered"
    PARTIALLY_COVERED = "partiallyCovered"
    TOP_LEVEL_NOT_COVERED = "topLevelNotCovered"
    EXTENDED = "_extended"
