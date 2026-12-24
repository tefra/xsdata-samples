from __future__ import annotations

from dataclasses import dataclass

from aixm.models.standard_instrument_arrival_time_slice_type import (
    StandardInstrumentArrivalTimeSliceType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class StandardInstrumentArrivalTimeSlice(
    StandardInstrumentArrivalTimeSliceType
):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
