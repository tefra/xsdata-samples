from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.roadside_assistance_type_enum_1 import (
    RoadsideAssistanceTypeEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class RoadsideAssistanceTypeEnum2:
    class Meta:
        name = "_RoadsideAssistanceTypeEnum"

    value: RoadsideAssistanceTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
