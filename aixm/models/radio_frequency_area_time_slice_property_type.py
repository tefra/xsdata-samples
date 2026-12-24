from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.radio_frequency_area_time_slice import (
    RadioFrequencyAreaTimeSlice,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class RadioFrequencyAreaTimeSlicePropertyType:
    radio_frequency_area_time_slice: RadioFrequencyAreaTimeSlice = field(
        metadata={
            "name": "RadioFrequencyAreaTimeSlice",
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
