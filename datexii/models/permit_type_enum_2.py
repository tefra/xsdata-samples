from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.permit_type_enum_1 import PermitTypeEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


@dataclass(kw_only=True)
class PermitTypeEnum2:
    class Meta:
        name = "_PermitTypeEnum"

    value: PermitTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
