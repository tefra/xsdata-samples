from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassQualityStructureFactorPriceRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    QualityStructureFactorPrice.
    """

    QUALITY_STRUCTURE_FACTOR_PRICE = "QualityStructureFactorPrice"
