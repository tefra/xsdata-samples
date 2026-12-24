from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.information_type_enum_1 import InformationTypeEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/vms"


@dataclass(kw_only=True)
class InformationTypeEnum2:
    class Meta:
        name = "_InformationTypeEnum"

    value: InformationTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
