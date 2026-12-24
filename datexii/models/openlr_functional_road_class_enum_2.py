from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.openlr_functional_road_class_enum_1 import (
    OpenlrFunctionalRoadClassEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class OpenlrFunctionalRoadClassEnum2:
    class Meta:
        name = "_OpenlrFunctionalRoadClassEnum"

    value: OpenlrFunctionalRoadClassEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
