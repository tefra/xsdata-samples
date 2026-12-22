from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from siri.models.direction_ref_structure import DirectionRefStructure
from siri.models.line_ref_structure import LineRefStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ConnectingTimeFilterStructure:
    """
    Type for time filter for connecting journeys.

    :ivar line_ref: Feeder LINE for which data is to be supplied.
    :ivar direction_ref: Feeder for which data is to be supplied.
    :ivar earliest_arrival_time: Earliest managed arrival time at the
        connection point.
    :ivar latest_arrival_time: Latest managedarrival time at the
        connection point.
    """

    line_ref: LineRefStructure = field(
        metadata={
            "name": "LineRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    direction_ref: DirectionRefStructure = field(
        metadata={
            "name": "DirectionRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    earliest_arrival_time: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "EarliestArrivalTime",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    latest_arrival_time: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "LatestArrivalTime",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
