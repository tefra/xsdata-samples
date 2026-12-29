from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDuration

from .journey_timing_versioned_child_structure import (
    JourneyTimingVersionedChildStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TurnaroundTimeLimitTimeVersionedChildStructure(
    JourneyTimingVersionedChildStructure
):
    """
    Type for TURNAROUND TIME LIMIT.

    Attributes:
        minimum_duration: Minimum turnaround time as an interval.
        maximum_duration: Maximum turnaround time as an interval.
    """

    class Meta:
        name = "TurnaroundTimeLimitTime_VersionedChildStructure"

    minimum_duration: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "MinimumDuration",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    maximum_duration: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "MaximumDuration",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
