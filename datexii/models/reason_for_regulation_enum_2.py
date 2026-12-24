from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.reason_for_regulation_enum_1 import (
    ReasonForRegulationEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


@dataclass(kw_only=True)
class ReasonForRegulationEnum2:
    class Meta:
        name = "_ReasonForRegulationEnum"

    value: ReasonForRegulationEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
