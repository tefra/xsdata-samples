from __future__ import annotations

from dataclasses import dataclass

from aixm.models.runway_blast_pad_time_slice_type import (
    RunwayBlastPadTimeSliceType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class RunwayBlastPadTimeSlice(RunwayBlastPadTimeSliceType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
