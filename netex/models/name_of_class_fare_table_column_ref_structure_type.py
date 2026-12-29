from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassFareTableColumnRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    FareTableColumn.
    """

    FARE_TABLE_COLUMN = "FareTableColumn"
