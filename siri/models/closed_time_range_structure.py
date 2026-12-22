from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlTime

from siri.models.end_time_precision_enumeration import (
    EndTimePrecisionEnumeration,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ClosedTimeRangeStructure:
    """
    Type for a range of times.

    Both start and end time are required.

    :ivar start_time: The (inclusive) start time.
    :ivar end_time: The (inclusive) end time.
    :ivar end_time_precision: Precision with which to interpret the
        inclusive end time. Default is to the second.
    """

    start_time: XmlTime = field(
        metadata={
            "name": "StartTime",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    end_time: XmlTime = field(
        metadata={
            "name": "EndTime",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    end_time_precision: EndTimePrecisionEnumeration | None = field(
        default=None,
        metadata={
            "name": "EndTimePrecision",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "second",
        },
    )
