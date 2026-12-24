from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.public_transport_type_enum_1 import (
    PublicTransportTypeEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/reroutingManagementEnhanced"


@dataclass(kw_only=True)
class PublicTransportTypeEnum3:
    class Meta:
        name = "_PublicTransportTypeEnum"

    value: PublicTransportTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
