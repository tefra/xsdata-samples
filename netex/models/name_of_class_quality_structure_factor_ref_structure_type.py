from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassQualityStructureFactorRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    QualityStructureFactor.
    """

    FARE_DEMAND_FACTOR = "FareDemandFactor"
    FARE_QUOTA_FACTOR = "FareQuotaFactor"
    QUALITY_STRUCTURE_FACTOR = "QualityStructureFactor"
