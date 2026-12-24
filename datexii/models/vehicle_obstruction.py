from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.obstruction import Obstruction
from datexii.models.vehicle import Vehicle
from datexii.models.vehicle_obstruction_type_enum_2 import (
    VehicleObstructionTypeEnum2,
)
from datexii.models.vehicle_problem_cause_enum_2 import (
    VehicleProblemCauseEnum2,
)
from datexii.models.vehicle_type_enum_2 import VehicleTypeEnum2

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class VehicleObstruction(Obstruction):
    vehicle_obstruction_type: VehicleObstructionTypeEnum2 = field(
        metadata={
            "name": "vehicleObstructionType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        }
    )
    involved_vehicle_type: VehicleTypeEnum2 | None = field(
        default=None,
        metadata={
            "name": "involvedVehicleType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    vehicle_problem_cause: VehicleProblemCauseEnum2 | None = field(
        default=None,
        metadata={
            "name": "vehicleProblemCause",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    obstructing_vehicle: list[Vehicle] = field(
        default_factory=list,
        metadata={
            "name": "obstructingVehicle",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    vehicle_obstruction_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_vehicleObstructionExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
