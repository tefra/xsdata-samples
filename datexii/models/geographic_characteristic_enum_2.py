from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.geographic_characteristic_enum_1 import (
    GeographicCharacteristicEnum1,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/locationReferencing"


@dataclass(kw_only=True)
class GeographicCharacteristicEnum2:
    class Meta:
        name = "_GeographicCharacteristicEnum"

    value: GeographicCharacteristicEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
