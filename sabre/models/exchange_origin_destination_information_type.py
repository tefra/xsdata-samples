from __future__ import annotations

from dataclasses import dataclass, field

from sabre.models.cabin_pref_type import CabinPrefType
from sabre.models.exchange_origin_destination_flight_type import (
    ExchangeOriginDestinationFlightType,
)
from sabre.models.origin_destination_information_tpa_extensions_group_alternate_time import (
    OriginDestinationInformationTpaExtensionsGroupAlternateTime,
)
from sabre.models.origin_destination_information_tpa_extensions_group_connection_time import (
    OriginDestinationInformationTpaExtensionsGroupConnectionTime,
)
from sabre.models.origin_destination_information_tpa_extensions_group_date_flexibility import (
    OriginDestinationInformationTpaExtensionsGroupDateFlexibility,
)
from sabre.models.origin_destination_information_tpa_extensions_group_max_one_way_options import (
    OriginDestinationInformationTpaExtensionsGroupMaxOneWayOptions,
)
from sabre.models.origin_destination_information_tpa_extensions_group_num_one_way_options import (
    OriginDestinationInformationTpaExtensionsGroupNumOneWayOptions,
)
from sabre.models.origin_destination_information_tpa_extensions_group_segment_type import (
    OriginDestinationInformationTpaExtensionsGroupSegmentType,
)
from sabre.models.origin_destination_information_tpa_extensions_group_sister_destination_mileage import (
    OriginDestinationInformationTpaExtensionsGroupSisterDestinationMileage,
)
from sabre.models.origin_destination_information_tpa_extensions_group_sister_origin_mileage import (
    OriginDestinationInformationTpaExtensionsGroupSisterOriginMileage,
)
from sabre.models.origin_destination_information_tpa_extensions_group_total_travel_time import (
    OriginDestinationInformationTpaExtensionsGroupTotalTravelTime,
)
from sabre.models.origin_destination_information_type import (
    OriginDestinationInformationType,
)
from sabre.models.request_location_type import RequestLocationType

__NAMESPACE__ = "http://www.opentravel.org/OTA/2003/05"


@dataclass(kw_only=True)
class ExchangeOriginDestinationInformationType(
    OriginDestinationInformationType
):
    """
    Attributes:
        flight:
        date_flexibility: The number of alternate days around the travel
            date to search.
        sister_destination_location: List of alternate destination
            cities to search
        sister_destination_mileage:
        sister_origin_location: List of alternate origin cities to
            search
        sister_origin_mileage:
        segment_type:
        alternate_time: Maximum time difference/deviation allowed.
        max_one_way_options: Maximum number of options to return.
        num_one_way_options: Number of options for requested date.
        cabin_pref: Defines preferred cabin to be used in a search for
            this leg level (if SegmentType is "O") or segment (if
            SegmentType is "X"). The cabin type specified in this
            element will override the cabin type specified at the
            request level for this leg/segment. If a cabin type is not
            specified for this element the cabin type at request level
            will be used as default for this leg or segment. If the
            cabin type is not specified at both the leg/segment level
            and request level a default cabin of "Economy" will be used?
        connection_time: Connection time between segments.
        total_travel_time: Total travel time settings
    """

    flight: list[ExchangeOriginDestinationFlightType] = field(
        default_factory=list,
        metadata={
            "name": "Flight",
            "type": "Element",
            "namespace": "http://www.opentravel.org/OTA/2003/05",
            "min_occurs": 1,
        },
    )
    date_flexibility: list[
        OriginDestinationInformationTpaExtensionsGroupDateFlexibility
    ] = field(
        default_factory=list,
        metadata={
            "name": "DateFlexibility",
            "type": "Element",
            "namespace": "http://www.opentravel.org/OTA/2003/05",
            "max_occurs": 2,
        },
    )
    sister_destination_location: list[RequestLocationType] = field(
        default_factory=list,
        metadata={
            "name": "SisterDestinationLocation",
            "type": "Element",
            "namespace": "http://www.opentravel.org/OTA/2003/05",
        },
    )
    sister_destination_mileage: (
        OriginDestinationInformationTpaExtensionsGroupSisterDestinationMileage
        | None
    ) = field(
        default=None,
        metadata={
            "name": "SisterDestinationMileage",
            "type": "Element",
            "namespace": "http://www.opentravel.org/OTA/2003/05",
        },
    )
    sister_origin_location: list[RequestLocationType] = field(
        default_factory=list,
        metadata={
            "name": "SisterOriginLocation",
            "type": "Element",
            "namespace": "http://www.opentravel.org/OTA/2003/05",
        },
    )
    sister_origin_mileage: (
        OriginDestinationInformationTpaExtensionsGroupSisterOriginMileage
        | None
    ) = field(
        default=None,
        metadata={
            "name": "SisterOriginMileage",
            "type": "Element",
            "namespace": "http://www.opentravel.org/OTA/2003/05",
        },
    )
    segment_type: (
        OriginDestinationInformationTpaExtensionsGroupSegmentType | None
    ) = field(
        default=None,
        metadata={
            "name": "SegmentType",
            "type": "Element",
            "namespace": "http://www.opentravel.org/OTA/2003/05",
        },
    )
    alternate_time: (
        OriginDestinationInformationTpaExtensionsGroupAlternateTime | None
    ) = field(
        default=None,
        metadata={
            "name": "AlternateTime",
            "type": "Element",
            "namespace": "http://www.opentravel.org/OTA/2003/05",
        },
    )
    max_one_way_options: (
        OriginDestinationInformationTpaExtensionsGroupMaxOneWayOptions | None
    ) = field(
        default=None,
        metadata={
            "name": "MaxOneWayOptions",
            "type": "Element",
            "namespace": "http://www.opentravel.org/OTA/2003/05",
        },
    )
    num_one_way_options: (
        OriginDestinationInformationTpaExtensionsGroupNumOneWayOptions | None
    ) = field(
        default=None,
        metadata={
            "name": "NumOneWayOptions",
            "type": "Element",
            "namespace": "http://www.opentravel.org/OTA/2003/05",
        },
    )
    cabin_pref: CabinPrefType | None = field(
        default=None,
        metadata={
            "name": "CabinPref",
            "type": "Element",
            "namespace": "http://www.opentravel.org/OTA/2003/05",
        },
    )
    connection_time: (
        OriginDestinationInformationTpaExtensionsGroupConnectionTime | None
    ) = field(
        default=None,
        metadata={
            "name": "ConnectionTime",
            "type": "Element",
            "namespace": "http://www.opentravel.org/OTA/2003/05",
        },
    )
    total_travel_time: (
        OriginDestinationInformationTpaExtensionsGroupTotalTravelTime | None
    ) = field(
        default=None,
        metadata={
            "name": "TotalTravelTime",
            "type": "Element",
            "namespace": "http://www.opentravel.org/OTA/2003/05",
        },
    )
