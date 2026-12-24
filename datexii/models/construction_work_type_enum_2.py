from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.construction_work_type_enum_1 import (
    ConstructionWorkTypeEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class ConstructionWorkTypeEnum2:
    class Meta:
        name = "_ConstructionWorkTypeEnum"

    value: ConstructionWorkTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
