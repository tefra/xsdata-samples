from __future__ import annotations

from dataclasses import dataclass

from siri.models.vehicle_occupancy_structure import VehicleOccupancyStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ExpectedDepartureOccupancy(VehicleOccupancyStructure):
    """
    Expected/Predicted real-time occupancies of a VEHICLE and reservations
    after departing from a given stop. (since SIRI 2.1).
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
