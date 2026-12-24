from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.traffic_constriction_type_enum_1 import (
    TrafficConstrictionTypeEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class TrafficConstrictionTypeEnum2:
    class Meta:
        name = "_TrafficConstrictionTypeEnum"

    value: TrafficConstrictionTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
