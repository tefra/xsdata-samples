from __future__ import annotations

from dataclasses import dataclass

from siri.models.estimated_vehicle_journey_structure import (
    EstimatedVehicleJourneyStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class EstimatedVehicleJourney(EstimatedVehicleJourneyStructure):
    """
    A VEHICLE JOURNEY taking place on a particular date that will be
    managed by an AVMs.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
