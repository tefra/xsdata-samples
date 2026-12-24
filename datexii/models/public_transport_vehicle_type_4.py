from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.public_transport_vehicle_type_2 import (
    PublicTransportVehicleType2,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class PublicTransportVehicleType4:
    class Meta:
        name = "_PublicTransportVehicleType"

    value: PublicTransportVehicleType2 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
