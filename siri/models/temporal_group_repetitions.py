from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.day_type import DayType

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class TemporalGroupRepetitions:
    class Meta:
        global_type = False

    day_type: list[DayType] = field(
        default_factory=list,
        metadata={
            "name": "DayType",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "min_occurs": 1,
        },
    )
