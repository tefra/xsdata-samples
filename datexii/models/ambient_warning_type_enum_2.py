from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.ambient_warning_type_enum_1 import AmbientWarningTypeEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


@dataclass(kw_only=True)
class AmbientWarningTypeEnum2:
    class Meta:
        name = "_AmbientWarningTypeEnum"

    value: AmbientWarningTypeEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
