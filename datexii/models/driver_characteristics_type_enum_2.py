from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.driver_characteristics_type_enum_1 import (
    DriverCharacteristicsTypeEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


@dataclass(kw_only=True)
class DriverCharacteristicsTypeEnum2:
    class Meta:
        name = "_DriverCharacteristicsTypeEnum"

    value: DriverCharacteristicsTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
