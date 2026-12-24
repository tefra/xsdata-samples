from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.precipitation_intensity_enum_1 import (
    PrecipitationIntensityEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


@dataclass(kw_only=True)
class PrecipitationIntensityEnum2:
    class Meta:
        name = "_PrecipitationIntensityEnum"

    value: PrecipitationIntensityEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
