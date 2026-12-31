from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.vehicle_detecting_structure import VehicleDetectingStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ControlActionPayloadGroupVehicleDetectings:
    """
    :ivar vehicle_detecting: Describes a vehicle detection
    """

    class Meta:
        global_type = False

    vehicle_detecting: list[VehicleDetectingStructure] = field(
        default_factory=list,
        metadata={
            "name": "VehicleDetecting",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "min_occurs": 1,
        },
    )
