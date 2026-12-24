from __future__ import annotations

from dataclasses import dataclass

from aixm.models.abstract_segment_leg_type import AbstractSegmentLegType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AbstractSegmentLeg(AbstractSegmentLegType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
