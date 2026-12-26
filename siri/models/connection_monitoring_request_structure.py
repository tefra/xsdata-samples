from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDuration

from siri.models.abstract_functional_service_request_structure import (
    AbstractFunctionalServiceRequestStructure,
)
from siri.models.connecting_journey_filter_structure import (
    ConnectingJourneyFilterStructure,
)
from siri.models.connecting_time_filter_structure import (
    ConnectingTimeFilterStructure,
)
from siri.models.connection_link_ref_structure import (
    ConnectionLinkRefStructure,
)
from siri.models.connection_monitoring_detail_enumeration import (
    ConnectionMonitoringDetailEnumeration,
)
from siri.models.extensions_1 import Extensions1
from siri.models.include_translations import IncludeTranslations

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ConnectionMonitoringRequestStructure(
    AbstractFunctionalServiceRequestStructure
):
    """
    Type for Request Connection Monitoring Service.

    :ivar preview_interval: Forward duration for which events should be
        included, that is, interval before predicted arrival at the stop
        for which to include events: only journeys which will arrive or
        depart within this time span will be returned.
    :ivar connection_link_ref: CONNECTION LINK for which data is to be
        supplied.
    :ivar connecting_time_filter_or_connecting_journey_filter:
    :ivar language: Preferred languages in which to return text values.
    :ivar include_translations:
    :ivar connection_monitoring_detail_level: Level of detail to include
        in response. Default is 'normal'.
    :ivar extensions:
    :ivar version: Version number of request. Fixed
    """

    preview_interval: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "PreviewInterval",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "min_inclusive": XmlDuration("PT0S"),
        },
    )
    connection_link_ref: ConnectionLinkRefStructure = field(
        metadata={
            "name": "ConnectionLinkRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    connecting_time_filter_or_connecting_journey_filter: list[
        ConnectingTimeFilterStructure | ConnectingJourneyFilterStructure
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "ConnectingTimeFilter",
                    "type": ConnectingTimeFilterStructure,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "ConnectingJourneyFilter",
                    "type": ConnectingJourneyFilterStructure,
                    "namespace": "http://www.siri.org.uk/siri",
                },
            ),
            "min_occurs": 1,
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
    connection_monitoring_detail_level: (
        ConnectionMonitoringDetailEnumeration | None
    ) = field(
        default=None,
        metadata={
            "name": "ConnectionMonitoringDetailLevel",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "normal",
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
