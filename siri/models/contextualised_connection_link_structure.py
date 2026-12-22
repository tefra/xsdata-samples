from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDuration

from siri.models.stop_point_name import StopPointName
from siri.models.stop_point_ref import StopPointRef

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ContextualisedConnectionLinkStructure:
    """
    Connection between two stops within a connection area.

    Used within the context of one or other end.

    :ivar connection_link_code: Identifier of CONNECTION LINk.
    :ivar stop_point_ref:
    :ivar stop_point_name:
    :ivar default_duration: Default time (Duration) needed to traverse
        SERVICE JOURNEY INTERCHANGE from feeder to distributor.
    :ivar frequent_traveller_duration: Time needed by a traveller who is
        familiar with SERVICE JOURNEY INTERCHANGE to traverse it. If
        absent, use DefaultDuration.
    :ivar occasional_traveller_duration: Time needed by a traveller who
        is not familiar with SERVICE JOURNEY INTERCHANGE to traverse it.
        If absent, use DefaultDuration and a standard weighting.
    :ivar impaired_access_duration: Time needed by a traveller wos is
        mobility impaired to traverse SERVICE JOURNEY INTERCHANGE. If
        absent, use DefaultDuration and a standard impaired travel
        speed.
    """

    connection_link_code: str | None = field(
        default=None,
        metadata={
            "name": "ConnectionLinkCode",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    stop_point_ref: StopPointRef | None = field(
        default=None,
        metadata={
            "name": "StopPointRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    stop_point_name: StopPointName | None = field(
        default=None,
        metadata={
            "name": "StopPointName",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    default_duration: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "DefaultDuration",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "min_inclusive": XmlDuration("PT0S"),
        },
    )
    frequent_traveller_duration: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "FrequentTravellerDuration",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "min_inclusive": XmlDuration("PT0S"),
        },
    )
    occasional_traveller_duration: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "OccasionalTravellerDuration",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "min_inclusive": XmlDuration("PT0S"),
        },
    )
    impaired_access_duration: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "ImpairedAccessDuration",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "min_inclusive": XmlDuration("PT0S"),
        },
    )
