from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlTime

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class OpenTimeRangeStructure:
    """
    Data Type for a range of times.

    Start time must be specified, end time is optional.

    Attributes:
        start_time: The (inclusive) start time.
        end_time: The (inclusive) end time. If omitted, the range end is
            open-ended, that is, it should be interpreted as "forever".
    """

    start_time: XmlTime | None = field(
        default=None,
        metadata={
            "name": "StartTime",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    end_time: XmlTime | None = field(
        default=None,
        metadata={
            "name": "EndTime",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
