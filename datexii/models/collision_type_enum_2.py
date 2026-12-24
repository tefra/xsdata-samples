from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.collision_type_enum_1 import CollisionTypeEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class CollisionTypeEnum2:
    class Meta:
        name = "_CollisionTypeEnum"

    value: CollisionTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
