from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.middle_call_structure import MiddleCallStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class TimedCalls:
    timed_call: list[MiddleCallStructure] = field(
        default_factory=list,
        metadata={
            "name": "TimedCall",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "min_occurs": 1,
        },
    )
