from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.regulation_enum_1 import RegulationEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class RegulationEnum2:
    class Meta:
        name = "_RegulationEnum"

    value: RegulationEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
