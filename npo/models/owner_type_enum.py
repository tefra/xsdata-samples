from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "urn:vpro:shared:2009"


class OwnerTypeEnum(StrEnum):
    BROADCASTER = "BROADCASTER"
    NEBO = "NEBO"
    NPO = "NPO"
    MIS = "MIS"
    CERES = "CERES"
    PLUTO = "PLUTO"
    PROJECTM = "PROJECTM"
    WHATS_ON = "WHATS_ON"
    IMMIX = "IMMIX"
    AUTHORITY = "AUTHORITY"
    RADIOBOX = "RADIOBOX"
    BEELDENGELUID = "BEELDENGELUID"
    TEMPORARY = "TEMPORARY"
    INHERITED = "INHERITED"


OwnerTypeEnum.INHERITED.__doc__ = (
    "The value is inherited from the parent object. E.g. the target group of a"
    " broadcast is inherited\nfrom the series/season if it doesn't itself have"
    " target group.\nSince 8.10."
)
