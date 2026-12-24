from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.facility_1 import Facility1

__NAMESPACE__ = "http://datex2.eu/schema/3/energyInfrastructure"


@dataclass(kw_only=True)
class VehicleSpace(Facility1):
    parking_allowed_after_charging: bool | None = field(
        default=None,
        metadata={
            "name": "parkingAllowedAfterCharging",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
    vehicle_space_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_vehicleSpaceExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/energyInfrastructure",
        },
    )
