from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.rerouting_management_type_enum_1 import (
    ReroutingManagementTypeEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class ReroutingManagementTypeEnum2:
    class Meta:
        name = "_ReroutingManagementTypeEnum"

    value: ReroutingManagementTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
