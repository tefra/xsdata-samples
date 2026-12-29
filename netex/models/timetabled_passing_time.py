from __future__ import annotations

from dataclasses import dataclass, field

from .timetabled_passing_time_versioned_child_structure import (
    TimetabledPassingTimeVersionedChildStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TimetabledPassingTime(TimetabledPassingTimeVersionedChildStructure):
    """
    TIMETABLED PASSING TIME at TIMING POINT.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
