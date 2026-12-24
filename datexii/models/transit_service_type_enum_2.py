from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.transit_service_type_enum_1 import TransitServiceTypeEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class TransitServiceTypeEnum2:
    class Meta:
        name = "_TransitServiceTypeEnum"

    value: TransitServiceTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
