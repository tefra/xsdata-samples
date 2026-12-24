from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/commonExtension"


class OwnerTypeEnum1(StrEnum):
    LOCAL_BUSINESS = "localBusiness"
    OWNER_OF_LOCAL_PROPERTY = "ownerOfLocalProperty"
    PERMANENT_RESIDENT = "permanentResident"
    EXTENDED = "_extended"
