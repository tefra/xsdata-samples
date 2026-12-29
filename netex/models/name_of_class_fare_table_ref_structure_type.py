from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassFareTableRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    FareTable.
    """

    FARE_TABLE = "FareTable"
    FARE_TABLE_IN_CONTEXT = "FareTableInContext"
    STANDARD_FARE_TABLE = "StandardFareTable"
