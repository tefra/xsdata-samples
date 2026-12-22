from __future__ import annotations

from dataclasses import dataclass

from siri.models.vehicle_journey_ref_structure import (
    VehicleJourneyRefStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class VehicleJourneyRef(VehicleJourneyRefStructure):
    """
    Reference to a VEHICLE JOURNEY.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
