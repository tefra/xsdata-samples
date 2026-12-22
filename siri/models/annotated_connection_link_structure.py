from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.connection_link_ref_structure import (
    ConnectionLinkRefStructure,
)
from siri.models.natural_language_string_structure import (
    NaturalLanguageStringStructure,
)
from siri.models.stop_point_ref_structure import StopPointRefStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class AnnotatedConnectionLinkStructure:
    """
    View of a SCHEDULED CONNECTION LINK description.

    :ivar connection_link_ref: Identifier of the connection link.
        DetailLevel=minimum
    :ivar feeder_stop_point_ref: Identifier of the feeder's stop.
        DetailLevel=normal
    :ivar distributor_stop_point_ref: Identifier of the distributor's
        stop. DetailLevel=normal
    :ivar monitored: Whether real-time data is available for the
        connection link. Default is 'true'. DetailLevel=minimum
    :ivar connection_link_name: Name of SCHEDULED CONNECTION LINK.
        DetailLevel=minimum
    :ivar feeder_stop_point_name: Name of the feeder's stop.
        DetailLevel=full
    :ivar distributor_stop_point_name: Name of the distributor's stop.
        DetailLevel=full
    :ivar url: Web page associated with connection link.
        DetailLevel=full
    """

    connection_link_ref: ConnectionLinkRefStructure = field(
        metadata={
            "name": "ConnectionLinkRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    feeder_stop_point_ref: StopPointRefStructure | None = field(
        default=None,
        metadata={
            "name": "FeederStopPointRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    distributor_stop_point_ref: StopPointRefStructure | None = field(
        default=None,
        metadata={
            "name": "DistributorStopPointRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    monitored: bool | None = field(
        default=None,
        metadata={
            "name": "Monitored",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "true",
        },
    )
    connection_link_name: list[NaturalLanguageStringStructure] = field(
        default_factory=list,
        metadata={
            "name": "ConnectionLinkName",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    feeder_stop_point_name: list[NaturalLanguageStringStructure] = field(
        default_factory=list,
        metadata={
            "name": "FeederStopPointName",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    distributor_stop_point_name: list[NaturalLanguageStringStructure] = field(
        default_factory=list,
        metadata={
            "name": "DistributorStopPointName",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    url: str | None = field(
        default=None,
        metadata={
            "name": "Url",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
