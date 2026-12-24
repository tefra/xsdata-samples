from __future__ import annotations

from dataclasses import dataclass

from aixm.models.holding_pattern_duration_type import (
    HoldingPatternDurationType,
)

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class HoldingPatternDuration(HoldingPatternDurationType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
