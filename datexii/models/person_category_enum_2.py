from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.person_category_enum_1 import PersonCategoryEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class PersonCategoryEnum2:
    class Meta:
        name = "_PersonCategoryEnum"

    value: PersonCategoryEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
