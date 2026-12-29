from __future__ import annotations

from dataclasses import dataclass, field

from .journey_ref_structure import JourneyRefStructure
from .passing_time_versioned_child_structure import (
    PassingTimeVersionedChildStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DatedPassingTimeVersionedChildStructure(
    PassingTimeVersionedChildStructure
):
    """
    Type for DATED PASSING TIME.

    Attributes:
        dated_journey_ref: Dated journey for which this is the PASSING
            TIME. If given by context does not need to be restated.
    """

    class Meta:
        name = "DatedPassingTime_VersionedChildStructure"

    dated_journey_ref: JourneyRefStructure | None = field(
        default=None,
        metadata={
            "name": "DatedJourneyRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
