from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.passenger_capacity_structure import PassengerCapacityStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class VehicleTypePropertiesGroupMaximumPassengerCapacities:
    class Meta:
        global_type = False

    maximum_passenger_capacity: list[PassengerCapacityStructure] = field(
        default_factory=list,
        metadata={
            "name": "MaximumPassengerCapacity",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "min_occurs": 1,
        },
    )
