from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.physical_support_enum_1 import PhysicalSupportEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/vms"


@dataclass(kw_only=True)
class PhysicalSupportEnum2:
    class Meta:
        name = "_PhysicalSupportEnum"

    value: PhysicalSupportEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
