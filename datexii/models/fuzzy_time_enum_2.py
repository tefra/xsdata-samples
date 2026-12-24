from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.fuzzy_time_enum_1 import FuzzyTimeEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/commonExtension"


@dataclass(kw_only=True)
class FuzzyTimeEnum2:
    class Meta:
        name = "_FuzzyTimeEnum"

    value: FuzzyTimeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
