from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.speed_management_type_enum_1 import (
    SpeedManagementTypeEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class SpeedManagementTypeEnum2:
    class Meta:
        name = "_SpeedManagementTypeEnum"

    value: SpeedManagementTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
