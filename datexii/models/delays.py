from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.delay_band_enum_2 import DelayBandEnum2
from datexii.models.delays_type_enum_2 import DelaysTypeEnum2
from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class Delays:
    delay_band: DelayBandEnum2 | None = field(
        default=None,
        metadata={
            "name": "delayBand",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    delays_type: DelaysTypeEnum2 | None = field(
        default=None,
        metadata={
            "name": "delaysType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    delay_time_value: float | None = field(
        default=None,
        metadata={
            "name": "delayTimeValue",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    delays_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_delaysExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
