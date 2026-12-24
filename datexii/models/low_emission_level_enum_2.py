from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.low_emission_level_enum_1 import LowEmissionLevelEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


@dataclass(kw_only=True)
class LowEmissionLevelEnum2:
    class Meta:
        name = "_LowEmissionLevelEnum"

    value: LowEmissionLevelEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
