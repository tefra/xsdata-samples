from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


class ValidityStatusEnum1(StrEnum):
    ACTIVE = "active"
    PLANNED = "planned"
    SUSPENDED = "suspended"
    DEFINED_BY_VALIDITY_TIME_SPEC = "definedByValidityTimeSpec"
    EXTENDED = "_extended"
