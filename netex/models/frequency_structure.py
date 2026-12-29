from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDuration

from .headway_use_enumeration import HeadwayUseEnumeration
from .multilingual_string import MultilingualString

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class FrequencyStructure:
    """
    Type for a HEADWAY INTERVAL.

    Attributes:
        scheduled_headway_interval: Scheduled normal headway interval.
        minimum_headway_interval: Minimum headway interval.
        maximum_headway_interval: Maximum headway interval.
        headway_display: Use to be made of Headway information when
            displaying to public. Default is Display Instead of Passing
            Times.
        frequency_regulated: Whether service falls under regulations for
            frequency service.
        description: Descriptive phrase to use for frequency. e.g.
            "Every x minus" If not specified generate from individual
            elements.
    """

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
            "empty_value": "DisplayInsteadOfPassingTimes",
        },
    )
    frequency_regulated: bool | None = field(
        default=None,
        metadata={
            "name": "FrequencyRegulated",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    description: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Description",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
