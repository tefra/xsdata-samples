from __future__ import annotations

from dataclasses import dataclass

from .taxi_service_place_assignment_version_structure import (
    TaxiServicePlaceAssignmentVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TaxiServicePlaceAssignment(TaxiServicePlaceAssignmentVersionStructure):
    """
    The allocation of a TAXI SERVICE to a TAXI PARKING or a TAXI STAND.
    +V1.2.2.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
