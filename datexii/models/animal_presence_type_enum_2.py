from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.animal_presence_type_enum_1 import AnimalPresenceTypeEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class AnimalPresenceTypeEnum2:
    class Meta:
        name = "_AnimalPresenceTypeEnum"

    value: AnimalPresenceTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
