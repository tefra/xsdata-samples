from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.access_restriction_type_enum_1 import (
    AccessRestrictionTypeEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


@dataclass(kw_only=True)
class AccessRestrictionTypeEnum2:
    class Meta:
        name = "_AccessRestrictionTypeEnum"

    value: AccessRestrictionTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
