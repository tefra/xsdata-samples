from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassMobilityServiceConstraintZoneRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    MobilityServiceConstraintZone.
    """

    MOBILITY_SERVICE_CONSTRAINT_ZONE = "MobilityServiceConstraintZone"
    ZONE = "Zone"
