from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.onward_call_structure import OnwardCallStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class OnwardCallsStructure:
    """
    Type for CALLing pattern for JOURNEY PATTERN.
    """

    onward_call: list[OnwardCallStructure] = field(
        default_factory=list,
        metadata={
            "name": "OnwardCall",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "min_occurs": 1,
        },
    )
