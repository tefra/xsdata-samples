from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.abstract_functional_service_request_structure import (
    AbstractFunctionalServiceRequestStructure,
)
from siri.models.closed_timestamp_range_structure import (
    ClosedTimestampRangeStructure,
)
from siri.models.direction_ref_structure import DirectionRefStructure
from siri.models.extensions_1 import Extensions1
from siri.models.include_translations import IncludeTranslations
from siri.models.line_ref_structure import LineRefStructure
from siri.models.monitoring_ref_structure import MonitoringRefStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class StopTimetableRequestStructure(AbstractFunctionalServiceRequestStructure):
    """
    Type for Functional Service Request for Stop Timetables.

    :ivar departure_window: Earliest and latest departure time. If
        absent, default to the data horizon of the service.
    :ivar monitoring_ref: The stop monitoring point about which data is
        requested. May be a STOP POINT, timing point or other display
        point.
    :ivar line_ref: Filter the results to include only data for journeys
        for the given LINE.
    :ivar direction_ref: Filter the results to include only data for
        journeys running in a specific relative DIRECTION, for example,
        "inbound" or "outbound".
    :ivar language: Preferred languages in which to return text values.
    :ivar include_translations:
    :ivar extensions:
    :ivar version: Version number of request. Fixed
    """

    departure_window: ClosedTimestampRangeStructure | None = field(
        default=None,
        metadata={
            "name": "DepartureWindow",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    monitoring_ref: MonitoringRefStructure = field(
        metadata={
            "name": "MonitoringRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    line_ref: LineRefStructure | None = field(
        default=None,
        metadata={
            "name": "LineRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    direction_ref: DirectionRefStructure | None = field(
        default=None,
        metadata={
            "name": "DirectionRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    language: list[str] = field(
        default_factory=list,
        metadata={
            "name": "Language",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "en",
        },
    )
    include_translations: IncludeTranslations | None = field(
        default=None,
        metadata={
            "name": "IncludeTranslations",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    extensions: Extensions1 | None = field(
        default=None,
        metadata={
            "name": "Extensions",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    version: str = field(
        default="2.3",
        metadata={
            "type": "Attribute",
        },
    )
