from __future__ import annotations

from dataclasses import dataclass

from aixm.models.visual_glide_slope_indicator_time_slice_type import (
    VisualGlideSlopeIndicatorTimeSliceType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class VisualGlideSlopeIndicatorTimeSlice(
    VisualGlideSlopeIndicatorTimeSliceType
):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
