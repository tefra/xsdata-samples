from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.taxiway_light_system_time_slice import (
    TaxiwayLightSystemTimeSlice,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class TaxiwayLightSystemTimeSlicePropertyType:
    taxiway_light_system_time_slice: TaxiwayLightSystemTimeSlice = field(
        metadata={
            "name": "TaxiwayLightSystemTimeSlice",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
    owns: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
