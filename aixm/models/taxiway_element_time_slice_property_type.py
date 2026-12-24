from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.taxiway_element_time_slice import TaxiwayElementTimeSlice

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class TaxiwayElementTimeSlicePropertyType:
    taxiway_element_time_slice: TaxiwayElementTimeSlice = field(
        metadata={
            "name": "TaxiwayElementTimeSlice",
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
