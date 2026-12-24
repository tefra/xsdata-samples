from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/vms"


class CompositePictogramEnum1(StrEnum):
    CONDITION_ON_CURRENT_SECTION_AFTER_NEXT_EXIT = (
        "conditionOnCurrentSectionAfterNextExit"
    )
    CONDITION_AT_NEXT_EXIT = "conditionAtNextExit"
    CONDITION_ON_CURRENT_SECTION_AFTER_SECONDT_EXIT = (
        "conditionOnCurrentSectionAfterSecondtExit"
    )
    CONDITION_AT_SECOND_EXIT = "conditionAtSecondExit"
    RESTRICTION_ON_CURRENT_SECTION_AFTER_NEXT_EXIT = (
        "restrictionOnCurrentSectionAfterNextExit"
    )
    RESTRICTION_AT_NEXT_EXIT = "restrictionAtNextExit"
    RESTRICTION_ON_CURRENT_SECTION_AFTER_SECOND_EXIT = (
        "restrictionOnCurrentSectionAfterSecondExit"
    )
    RESTRICTION_AT_SECONDT_EXIT = "restrictionAtSecondtExit"
    EXTENDED = "_extended"
