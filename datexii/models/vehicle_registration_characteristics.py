from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/commonExtension"


@dataclass(kw_only=True)
class VehicleRegistrationCharacteristics:
    registered_historic_vehicle: bool | None = field(
        default=None,
        metadata={
            "name": "registeredHistoricVehicle",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/commonExtension",
        },
    )
    vehicle_registration_characteristics_extension: ExtensionType | None = (
        field(
            default=None,
            metadata={
                "name": "_vehicleRegistrationCharacteristicsExtension",
                "type": "Element",
                "namespace": "http://datex2.eu/schema/3/commonExtension",
            },
        )
    )
