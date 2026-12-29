from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassSeriesConstraintPriceRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    SeriesConstraintPrice.
    """

    SERIES_CONSTRAINT_PRICE = "SeriesConstraintPrice"
