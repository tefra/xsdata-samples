from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.public_transport_vehicle_type_1 import (
    PublicTransportVehicleType1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/reroutingManagementEnhanced"


@dataclass(kw_only=True)
class PublicTransportVehicleType3:
    class Meta:
        name = "_PublicTransportVehicleType"

    value: PublicTransportVehicleType1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
