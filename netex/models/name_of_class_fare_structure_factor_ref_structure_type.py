from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassFareStructureFactorRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    FareStructureFactor.
    """

    FARE_DEMAND_FACTOR = "FareDemandFactor"
    FARE_QUOTA_FACTOR = "FareQuotaFactor"
    FARE_STRUCTURE_FACTOR = "FareStructureFactor"
    GEOGRAPHICAL_STRUCTURE_FACTOR = "GeographicalStructureFactor"
    PARKING_CHARGE_BAND = "ParkingChargeBand"
    QUALITY_STRUCTURE_FACTOR = "QualityStructureFactor"
    TIME_STRUCTURE_FACTOR = "TimeStructureFactor"
