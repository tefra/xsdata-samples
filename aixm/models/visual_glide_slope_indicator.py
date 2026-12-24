from __future__ import annotations

from dataclasses import dataclass

from aixm.models.visual_glide_slope_indicator_type import (
    VisualGlideSlopeIndicatorType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class VisualGlideSlopeIndicator(VisualGlideSlopeIndicatorType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
