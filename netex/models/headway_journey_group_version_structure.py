from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDuration

from .headway_use_enumeration import HeadwayUseEnumeration
from .journey_frequency_group_version_structure import (
    JourneyFrequencyGroupVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class HeadwayJourneyGroupVersionStructure(
    JourneyFrequencyGroupVersionStructure
):
    """
    Type for HEADWAY JOURNEY GROUP.

    Attributes:
        scheduled_headway_interval: Scheduled normal headway interval.
        minimum_headway_interval: Minimum headway interval.
        maximum_headway_interval: Maximum headway interval.
        headway_display: How headway value should be displayed to
            public.
    """

    class Meta:
        name = "HeadwayJourneyGroup_VersionStructure"

    scheduled_headway_interval: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "ScheduledHeadwayInterval",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    minimum_headway_interval: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "MinimumHeadwayInterval",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    maximum_headway_interval: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "MaximumHeadwayInterval",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    headway_display: HeadwayUseEnumeration | None = field(
        default=None,
        metadata={
            "name": "HeadwayDisplay",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
