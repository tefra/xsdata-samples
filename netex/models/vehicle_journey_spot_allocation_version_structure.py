from __future__ import annotations

from dataclasses import dataclass, field

from .dated_vehicle_journey_ref import DatedVehicleJourneyRef
from .entity_in_version_structure import DataManagedObjectStructure
from .passenger_spot_allocations_rel_structure import (
    PassengerSpotAllocationsRelStructure,
)
from .seat_allocation_method_enumeration import SeatAllocationMethodEnumeration
from .spot_allocation_method_ref import SpotAllocationMethodRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleJourneySpotAllocationVersionStructure(DataManagedObjectStructure):
    """
    Type for VEHICLE JOURNEY SPOT ALLOCATION.

    Attributes:
        dated_vehicle_journey_ref:
        seat_allocation_method: Method used to allocate seat. Default is
            autoassigned.
        spot_allocation_method_ref:
        passenger_spot_allocations: FARE CONTRACTs belonging to VEHICLE
            JOURNEY SPOT ALLOCATION.
    """

    class Meta:
        name = "VehicleJourneySpotAllocation_VersionStructure"

    dated_vehicle_journey_ref: DatedVehicleJourneyRef | None = field(
        default=None,
        metadata={
            "name": "DatedVehicleJourneyRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    seat_allocation_method: SeatAllocationMethodEnumeration | None = field(
        default=None,
        metadata={
            "name": "SeatAllocationMethod",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "autoAssigned",
        },
    )
    spot_allocation_method_ref: SpotAllocationMethodRef | None = field(
        default=None,
        metadata={
            "name": "SpotAllocationMethodRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    passenger_spot_allocations: PassengerSpotAllocationsRelStructure | None = (
        field(
            default=None,
            metadata={
                "name": "passengerSpotAllocations",
                "type": "Element",
                "namespace": "http://www.netex.org.uk/netex",
            },
        )
    )
