from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.special_date_time_slice import SpecialDateTimeSlice

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class SpecialDateTimeSlicePropertyType:
    special_date_time_slice: SpecialDateTimeSlice = field(
        metadata={
            "name": "SpecialDateTimeSlice",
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
