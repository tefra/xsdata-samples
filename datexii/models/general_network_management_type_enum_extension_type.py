from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


class GeneralNetworkManagementTypeEnumExtensionType(StrEnum):
    RESTRICTED_AREAS_ACCESS_IN_OPERATION = "restrictedAreasAccessInOperation"
    TOLLING_IN_OPERATION = "tollingInOperation"
    TOLLING_NOT_IN_OPERATION = "tollingNotInOperation"
