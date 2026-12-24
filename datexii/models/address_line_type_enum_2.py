from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.address_line_type_enum_1 import AddressLineTypeEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/locationExtension"


@dataclass(kw_only=True)
class AddressLineTypeEnum2:
    class Meta:
        name = "_AddressLineTypeEnum"

    value: AddressLineTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
