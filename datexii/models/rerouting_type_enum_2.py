from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.rerouting_type_enum_1 import ReroutingTypeEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/reroutingManagementEnhanced"


@dataclass(kw_only=True)
class ReroutingTypeEnum2:
    class Meta:
        name = "_ReroutingTypeEnum"

    value: ReroutingTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
