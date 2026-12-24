from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.traffic_type_enum_1 import TrafficTypeEnum1
from datexii.models.traffic_type_enum_extension_type import (
    TrafficTypeEnumExtensionType,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class TrafficTypeEnum2:
    class Meta:
        name = "_TrafficTypeEnum"

    value: TrafficTypeEnum1 = field()
    extended_value: TrafficTypeEnumExtensionType | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
