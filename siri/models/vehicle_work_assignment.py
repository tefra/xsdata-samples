from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.block_ref_structure import BlockRefStructure
from siri.models.framed_vehicle_journey_ref_structure import (
    FramedVehicleJourneyRefStructure,
)
from siri.models.vehicle_ref import VehicleRef

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class VehicleWorkAssignment:
    """
    :ivar vehicle_ref:
    :ivar de_assignment: if "true" this information is a deassignment
        (default "false")
    :ivar driver_ref: A reference to the DRIVER or Crew currently logged
        in to operate a monitored VEHICLE.
    :ivar driver_name: The name of the Driver or Crew
    :ivar dated_block_ref_or_dated_vehicle_journey_ref:
    """

    vehicle_ref: VehicleRef = field(
        metadata={
            "name": "VehicleRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    de_assignment: bool | None = field(
        default=None,
        metadata={
            "name": "DeAssignment",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "false",
        },
    )
    driver_ref: str | None = field(
        default=None,
        metadata={
            "name": "DriverRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    driver_name: str | None = field(
        default=None,
        metadata={
            "name": "DriverName",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    dated_block_ref_or_dated_vehicle_journey_ref: (
        BlockRefStructure | FramedVehicleJourneyRefStructure
    ) = field(
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "DatedBlockRef",
                    "type": BlockRefStructure,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "DatedVehicleJourneyRef",
                    "type": FramedVehicleJourneyRefStructure,
                    "namespace": "http://www.siri.org.uk/siri",
                },
            ),
        }
    )
