from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.holding_pattern_duration import HoldingPatternDuration

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class HoldingPatternDurationPropertyType(AbstractAixmpropertyType):
    holding_pattern_duration: HoldingPatternDuration | None = field(
        metadata={
            "name": "HoldingPatternDuration",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
