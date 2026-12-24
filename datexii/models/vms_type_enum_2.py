from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.vms_type_enum_1 import VmsTypeEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/vms"


@dataclass(kw_only=True)
class VmsTypeEnum2:
    class Meta:
        name = "_VmsTypeEnum"

    value: VmsTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
