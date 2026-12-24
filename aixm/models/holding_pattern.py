from __future__ import annotations

from dataclasses import dataclass

from aixm.models.holding_pattern_type import HoldingPatternType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class HoldingPattern(HoldingPatternType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"
