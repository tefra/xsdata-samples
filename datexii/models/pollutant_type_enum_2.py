from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.pollutant_type_enum_1 import PollutantTypeEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


@dataclass(kw_only=True)
class PollutantTypeEnum2:
    class Meta:
        name = "_PollutantTypeEnum"

    value: PollutantTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
