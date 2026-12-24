from __future__ import annotations

from dataclasses import dataclass

from aixm.models.unplanned_holding_time_slice_type import (
    UnplannedHoldingTimeSliceType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class UnplannedHoldingTimeSlice(UnplannedHoldingTimeSliceType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
