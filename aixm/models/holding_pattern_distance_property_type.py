from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.holding_pattern_distance import HoldingPatternDistance

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class HoldingPatternDistancePropertyType(AbstractAixmpropertyType):
    holding_pattern_distance: HoldingPatternDistance | None = field(
        metadata={
            "name": "HoldingPatternDistance",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
