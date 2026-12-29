from __future__ import annotations

from dataclasses import dataclass, field

from .journey_frequency_group_version_structure import (
    JourneyFrequencyGroupVersionStructure,
)
from .timeband_refs_rel_structure import TimebandRefsRelStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RhythmicalJourneyGroupVersionStructure(
    JourneyFrequencyGroupVersionStructure
):
    """
    Type for Rhythmical JOURNEY GROUP.

    Attributes:
        timebands: TIMEBANDS associated with JOURNEY FREQUENCY GROUP.
    """

    class Meta:
        name = "RhythmicalJourneyGroup_VersionStructure"

    timebands: TimebandRefsRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
