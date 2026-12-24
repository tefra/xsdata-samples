from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.delay_band_enum_1 import DelayBandEnum1

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class DelayBandEnum2:
    class Meta:
        name = "_DelayBandEnum"

    value: DelayBandEnum1 = field()
    extended_value: str | None = field(
        default=None,
        metadata={
            "name": "_extendedValue",
            "type": "Attribute",
        },
    )
