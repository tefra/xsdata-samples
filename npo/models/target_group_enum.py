from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:vpro:media:2009"


class TargetGroupEnum(StrEnum):
    EVERYONE = "EVERYONE"
    KIDS_6 = "KIDS_6"
    KIDS_9 = "KIDS_9"
    KIDS_12 = "KIDS_12"
    KIDS_14 = "KIDS_14"
    KIDS_16 = "KIDS_16"
    YOUNG_ADULTS = "YOUNG_ADULTS"
    ADULTS = "ADULTS"
    ADULTS_WITH_KIDS_6 = "ADULTS_WITH_KIDS_6"
    ADULTS_WITH_KIDS_12 = "ADULTS_WITH_KIDS_12"
