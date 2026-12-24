from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.taxiway_marking_time_slice import TaxiwayMarkingTimeSlice

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class TaxiwayMarkingTimeSlicePropertyType:
    taxiway_marking_time_slice: TaxiwayMarkingTimeSlice = field(
        metadata={
            "name": "TaxiwayMarkingTimeSlice",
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
