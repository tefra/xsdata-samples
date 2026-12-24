from __future__ import annotations

from dataclasses import dataclass

from aixm.models.standard_instrument_departure_time_slice_type import (
    StandardInstrumentDepartureTimeSliceType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class StandardInstrumentDepartureTimeSlice(
    StandardInstrumentDepartureTimeSliceType
):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
