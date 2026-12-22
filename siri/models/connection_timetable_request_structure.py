from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.abstract_functional_service_request_structure import (
    AbstractFunctionalServiceRequestStructure,
)
from siri.models.closed_timestamp_range_structure import (
    ClosedTimestampRangeStructure,
)
from siri.models.connection_link_ref_structure import (
    ConnectionLinkRefStructure,
)
from siri.models.direction_ref_structure import DirectionRefStructure
from siri.models.extensions_1 import Extensions1
from siri.models.include_translations import IncludeTranslations
from siri.models.line_ref_structure import LineRefStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ConnectionTimetableRequestStructure(
    AbstractFunctionalServiceRequestStructure
):
    """
    Type for Request for Connection Timetable Service.

    :ivar arrival_window: Earliest and latest time. If absent, default
        to the data horizon of the service.
    :ivar connection_link_ref: CONNECTION link for which data is to be
        supplied.
    :ivar line_ref: Feeder LINE for which data is to be supplied.
    :ivar direction_ref: Feeder DIRECTION for which data is to be
        supplied.
    :ivar language: Preferred languages in which to return text values.
    :ivar include_translations:
    :ivar extensions:
    :ivar version: Version number of request. Fixed
    """

    arrival_window: ClosedTimestampRangeStructure | None = field(
        default=None,
        metadata={
            "name": "ArrivalWindow",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    connection_link_ref: ConnectionLinkRefStructure = field(
        metadata={
            "name": "ConnectionLinkRef",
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
