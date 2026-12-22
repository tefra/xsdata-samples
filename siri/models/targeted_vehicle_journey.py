from __future__ import annotations

from dataclasses import dataclass

from siri.models.targeted_vehicle_journey_structure import (
    TargetedVehicleJourneyStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class TargetedVehicleJourney(TargetedVehicleJourneyStructure):
    """
    Timetabled VEHICLE JOURNEY.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
