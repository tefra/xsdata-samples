from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.affected_path_link_structure import AffectedPathLinkStructure
from siri.models.connection_direction_enumeration import (
    ConnectionDirectionEnumeration,
)
from siri.models.connection_link_ref_structure import (
    ConnectionLinkRefStructure,
)
from siri.models.empty_type import EmptyType
from siri.models.extensions_1 import Extensions1
from siri.models.line_ref import LineRef
from siri.models.natural_language_string_structure import (
    NaturalLanguageStringStructure,
)
from siri.models.published_line_name import PublishedLineName
from siri.models.stop_point_ref_structure import StopPointRefStructure
from siri.models.zone_ref_structure import ZoneRefStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class AffectedConnectionLinkStructure:
    """
    Type for a reference Information about a CONNECTION link from a given
    stop that is affected by a SITUATION.

    :ivar connection_link_ref: Reference to a CONNECTION link affected
        by a SITUATION.
    :ivar connection_name: Name of CONNECTION link affected by a
        SITUATION.
    :ivar all_lines:
    :ivar line_ref:
    :ivar published_line_name:
    :ivar connecting_stop_point_ref: Reference to other connecting STOP
        POINT of a CONNECTION link. If blank, both feeder and
        distributor vehicles go to same stop. Reference to a STOP POINT.
    :ivar connecting_stop_point_name: Name of other connecting STOP
        POINT of a CONNECTION link. Derivable from StopRef. (Unbounded
        since SIRI 2.0)
    :ivar connecting_zone_ref: Zone in which connecting stop lies.
    :ivar connection_direction: Direction of SERVICE JOURNEY
        INTERCHANGE. Default is 'both'.
    :ivar affected_path_link: PATH LINKs affected by a SITUATION.
    :ivar extensions:
    """

    connection_link_ref: list[ConnectionLinkRefStructure] = field(
        default_factory=list,
        metadata={
            "name": "ConnectionLinkRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    connection_name: NaturalLanguageStringStructure | None = field(
        default=None,
        metadata={
            "name": "ConnectionName",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    all_lines: EmptyType | None = field(
        default=None,
        metadata={
            "name": "AllLines",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    line_ref: LineRef | None = field(
        default=None,
        metadata={
            "name": "LineRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    published_line_name: list[PublishedLineName] = field(
        default_factory=list,
        metadata={
            "name": "PublishedLineName",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    connecting_stop_point_ref: StopPointRefStructure | None = field(
        default=None,
        metadata={
            "name": "ConnectingStopPointRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    connecting_stop_point_name: list[NaturalLanguageStringStructure] = field(
        default_factory=list,
        metadata={
            "name": "ConnectingStopPointName",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    connecting_zone_ref: ZoneRefStructure | None = field(
        default=None,
        metadata={
            "name": "ConnectingZoneRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    connection_direction: ConnectionDirectionEnumeration | None = field(
        default=None,
        metadata={
            "name": "ConnectionDirection",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "both",
        },
    )
    affected_path_link: list[AffectedPathLinkStructure] = field(
        default_factory=list,
        metadata={
            "name": "AffectedPathLink",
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
