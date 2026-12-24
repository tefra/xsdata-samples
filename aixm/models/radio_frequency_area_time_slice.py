from __future__ import annotations

from dataclasses import dataclass

from aixm.models.radio_frequency_area_time_slice_type import (
    RadioFrequencyAreaTimeSliceType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class RadioFrequencyAreaTimeSlice(RadioFrequencyAreaTimeSliceType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
