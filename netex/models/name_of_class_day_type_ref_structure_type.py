from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassDayTypeRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    DayType.
    """

    DAY_TYPE = "DayType"
    FARE_DAY_TYPE = "FareDayType"
    ORGANISATION_DAY_TYPE = "OrganisationDayType"
