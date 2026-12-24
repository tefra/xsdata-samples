from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.taxiway_time_slice import TaxiwayTimeSlice

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class TaxiwayTimeSlicePropertyType:
    taxiway_time_slice: TaxiwayTimeSlice = field(
        metadata={
            "name": "TaxiwayTimeSlice",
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
