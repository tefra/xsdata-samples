from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.permit_owner_type_enum_1 import PermitOwnerTypeEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


@dataclass(kw_only=True)
class PermitOwnerTypeEnum2:
    class Meta:
        name = "_PermitOwnerTypeEnum"

    value: PermitOwnerTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
