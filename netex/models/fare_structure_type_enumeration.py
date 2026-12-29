from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class FareStructureTypeEnumeration(StrEnum):
    """
    Allowed values for FARE STRUCTURE TYPE.

    Attributes:
        NETWORK_FLAT_FARE:
        LINE_FLAT_FARE:
        ZONAL_FARE:
        ZONE_TO_ZONE_FARE:
        ZONE_SEQUENCE_FARE:
        CAPPED_FLAT_FARE:
        CAPPED_POINT_TO_POINT_FARE:
        CAPPED_ZONAL_FARE:
        POINT_TO_POINT_FARE:
        POINT_TO_POINT_DISTANCE_FARE:
        STAGE_FARE:
        PENALTY_FARE: +v1.2.2
        OTHER:
    """

    NETWORK_FLAT_FARE = "networkFlatFare"
    LINE_FLAT_FARE = "lineFlatFare"
    ZONAL_FARE = "zonalFare"
    ZONE_TO_ZONE_FARE = "zoneToZoneFare"
    ZONE_SEQUENCE_FARE = "zoneSequenceFare"
    CAPPED_FLAT_FARE = "cappedFlatFare"
    CAPPED_POINT_TO_POINT_FARE = "cappedPointToPointFare"
    CAPPED_ZONAL_FARE = "cappedZonalFare"
    POINT_TO_POINT_FARE = "pointToPointFare"
    POINT_TO_POINT_DISTANCE_FARE = "pointToPointDistanceFare"
    STAGE_FARE = "stageFare"
    PENALTY_FARE = "penaltyFare"
    OTHER = "other"
