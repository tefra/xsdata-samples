from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:vpro:media:2009"


class ScheduleEventTypeEnum(StrEnum):
    STRAND = "STRAND"
    ON_DEMAND = "ON_DEMAND"


ScheduleEventTypeEnum.ON_DEMAND.__doc__ = (
    "This type is used for schedule events which are not broadcasted, but only"
    " available as VOD. This is used for example for NPO Start.\n\nNew since "
    "poms 8.13"
)
