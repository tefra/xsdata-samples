from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassFareTableRowRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    FareTableRow.
    """

    FARE_TABLE_ROW = "FareTableRow"
