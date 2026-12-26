from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDuration

from siri.models.abstract_item_structure import AbstractItemStructure
from siri.models.branding_ref_structure import BrandingRefStructure
from siri.models.branding_structure import BrandingStructure
from siri.models.dated_vehicle_journey_structure import (
    DatedVehicleJourneyStructure,
)
from siri.models.direction_ref_structure import DirectionRefStructure
from siri.models.extensions_1 import Extensions1
from siri.models.first_or_last_journey_enumeration import (
    FirstOrLastJourneyEnumeration,
)
from siri.models.group_of_lines_ref_structure import GroupOfLinesRefStructure
from siri.models.journey_pattern_ref_structure import (
    JourneyPatternRefStructure,
)
from siri.models.line_ref_structure import LineRefStructure
from siri.models.natural_language_string_structure import (
    NaturalLanguageStringStructure,
)
from siri.models.operator_ref_structure import OperatorRefStructure
from siri.models.product_category_ref_structure import (
    ProductCategoryRefStructure,
)
from siri.models.published_line_name import PublishedLineName
from siri.models.removed_dated_vehicle_journey_structure import (
    RemovedDatedVehicleJourneyStructure,
)
from siri.models.removed_service_journey_interchange_structure import (
    RemovedServiceJourneyInterchangeStructure,
)
from siri.models.route_ref_structure import RouteRefStructure
from siri.models.service_feature_ref import ServiceFeatureRef
from siri.models.service_journey_interchange_structure import (
    ServiceJourneyInterchangeStructure,
)
from siri.models.timetable_validity_period import TimetableValidityPeriod
from siri.models.vehicle_feature_ref_structure import (
    VehicleFeatureRefStructure,
)
from siri.models.vehicle_modes_of_transport_enumeration import (
    VehicleModesOfTransportEnumeration,
)
from siri.models.version_ref_structure import VersionRefStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class DatedTimetableVersionFrameStructure(AbstractItemStructure):
    """
    Type for Production Timetable of a LINE.

    :ivar version_ref: Timetable Version.
    :ivar validity_period:
    :ivar shortest_possible_cycle: Minimum interval at which updates for
        this DATED TIMETABLE VERSION FRAME can be sent. (since SIRI 2.1)
    :ivar line_ref: Reference to a LINE.
    :ivar direction_ref: Reference to a LINE DIRECTION DIRECTION,
        typically outward or return.
    :ivar journey_pattern_ref: Identifier of JOURNEY PATTERN that
        journey follows.
    :ivar journey_pattern_name: Name of Journey Pattern
    :ivar vehicle_mode: A means of transportation such as bus, rail,
        etc.
    :ivar route_ref: Identifier of ROUTE that journey follows.
    :ivar published_line_name: Name or Number by which the LINE is known
        to the public. (Unbounded since SIRI 2.0)
    :ivar group_of_lines_ref: Reference to a GROUP OF LINEs to which
        journey belongs. SIRI 2.0
    :ivar direction_name: Description of the DIRECTION. May correspond
        to a DESTINATION DISPLAY. (Unbounded since SIRI 2.0)
    :ivar external_line_ref: Alternative identifier of LINE that an
        external system may associate with journey.
    :ivar branding_ref_or_branding:
    :ivar operator_ref: OPERATOR of a VEHICLE JOURNEY. Note that the
        operator may change over the course of a journey. This should
        show the operator for the current point in the journey. Use
        Journey Parts tp record all the operators in the whole journeyh.
    :ivar product_category_ref: Product Classification of VEHICLE
        JOURNEY- subdivides a transport mode. e.g. express, local.
    :ivar service_feature_ref: Classification of service into arbitrary
        Service categories, e.g. school bus. Recommended SIRI values
        based on TPEG are given in SIRI documentation and enumerated in
        the siri_facilities package. Corresponds to NeTEX TYPE OF
        SERVICE.
    :ivar vehicle_feature_ref: Features of VEHICLE providing journey.
        Recommended SIRI values based on TPEG are given in SIRI
        documentation and enumerated in the siri_facilities package.
    :ivar origin_display: Description of the origin stop (vehicle
        signage) to show on vehicle, Can be overwritten for a journey,
        and then also section by section by the entry in an Individual
        Call. (since SIRI 2.0)
    :ivar destination_display: Description of the destination stop
        (vehicle signage) to show on vehicle, Can be overwritten for a
        journey, and then also section by section by the entry in an
        Individual Call. (Unbounded since SIRI 2.0)
    :ivar line_note: Additional Text associated with LINE. (Unbounded
        since SIRI 2.0)
    :ivar first_or_last_journey: Whether journey is first or last
        jouurney of day. (since SIRI 2.0)
    :ivar headway_service: Whether this is a Headway Service, that is,
        one shown as operating at a prescribed interval rather than to a
        fixed timetable.
    :ivar monitored: Whether VEHICLE JOURNEYs of LINE are normally
        monitored. Provides a default value for the Monitored element on
        individual journeys of the timetable.
    :ivar dated_vehicle_journey: Complete list of all planned VEHICLE
        JOURNEYs for this LINE and DIRECTION.
    :ivar removed_dated_vehicle_journey: List of all removed VEHICLE
        JOURNEYs for this LINE and DIRECTION. A data producer may
        silently remove a journey from the plan if it was previously
        provided in error. Careful: Removal is different from
        Cancellation. Minimal information, or no information at all, of
        a RemovedDatedVehicleJourney or the removal itself must be
        communicated to the passengers, i.e., it is "silently" removed.
        A Cancellation, on the other hand, is possibly the most
        important information to provide to the passengers. It is
        strongly advised to only use this feature in cases where a
        journey was sent in error and it can be assumed that as few
        passengers as possible have seen the erroneous information to
        avoid confusion. (since SIRI 2.1)
    :ivar service_journey_interchange: Connection parameters for a
        SERVICE JOURNEY INTERCHANGE between a feeder and distributor
        journey. SIRI 2.0
    :ivar removed_service_journey_interchange: List of all removed
        SERVICE JOURNEY INTERCHANGEs. A data producer may silently
        remove an interchange from the plan if it was previously
        provided in error. Careful: Removal is different from
        Cancellation. Minimal information, or no information at all, of
        a RemovedServiceJourneyInterchange or the removal itself must be
        communicated to the passengers, i.e., it is "silently" removed.
        A Cancellation, on the other hand, is possibly the most
        important information to provide to the passengers. It is
        strongly advised to only use this feature in cases where an
        interchange was sent in error and it can be assumed that as few
        passengers as possible have seen the erroneous information to
        avoid confusion. (since SIRI 2.1)
    :ivar extensions:
    """

    version_ref: VersionRefStructure | None = field(
        default=None,
        metadata={
            "name": "VersionRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    validity_period: TimetableValidityPeriod | None = field(
        default=None,
        metadata={
            "name": "ValidityPeriod",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    shortest_possible_cycle: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "ShortestPossibleCycle",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "min_inclusive": XmlDuration("PT0S"),
        },
    )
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
    journey_pattern_ref: JourneyPatternRefStructure | None = field(
        default=None,
        metadata={
            "name": "JourneyPatternRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    journey_pattern_name: NaturalLanguageStringStructure | None = field(
        default=None,
        metadata={
            "name": "JourneyPatternName",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    vehicle_mode: list[VehicleModesOfTransportEnumeration] = field(
        default_factory=list,
        metadata={
            "name": "VehicleMode",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    route_ref: RouteRefStructure | None = field(
        default=None,
        metadata={
            "name": "RouteRef",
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
    group_of_lines_ref: GroupOfLinesRefStructure | None = field(
        default=None,
        metadata={
            "name": "GroupOfLinesRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    direction_name: list[NaturalLanguageStringStructure] = field(
        default_factory=list,
        metadata={
            "name": "DirectionName",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    external_line_ref: LineRefStructure | None = field(
        default=None,
        metadata={
            "name": "ExternalLineRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    branding_ref_or_branding: (
        BrandingRefStructure | BrandingStructure | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "BrandingRef",
                    "type": BrandingRefStructure,
                    "namespace": "http://www.siri.org.uk/siri",
                },
                {
                    "name": "Branding",
                    "type": BrandingStructure,
                    "namespace": "http://www.siri.org.uk/siri",
                },
            ),
        },
    )
    operator_ref: OperatorRefStructure | None = field(
        default=None,
        metadata={
            "name": "OperatorRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    product_category_ref: ProductCategoryRefStructure | None = field(
        default=None,
        metadata={
            "name": "ProductCategoryRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    service_feature_ref: list[ServiceFeatureRef] = field(
        default_factory=list,
        metadata={
            "name": "ServiceFeatureRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    vehicle_feature_ref: list[VehicleFeatureRefStructure] = field(
        default_factory=list,
        metadata={
            "name": "VehicleFeatureRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    origin_display: list[NaturalLanguageStringStructure] = field(
        default_factory=list,
        metadata={
            "name": "OriginDisplay",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    destination_display: list[NaturalLanguageStringStructure] = field(
        default_factory=list,
        metadata={
            "name": "DestinationDisplay",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    line_note: list[NaturalLanguageStringStructure] = field(
        default_factory=list,
        metadata={
            "name": "LineNote",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    first_or_last_journey: FirstOrLastJourneyEnumeration | None = field(
        default=None,
        metadata={
            "name": "FirstOrLastJourney",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "unspecified",
        },
    )
    headway_service: bool | None = field(
        default=None,
        metadata={
            "name": "HeadwayService",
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
    dated_vehicle_journey: list[DatedVehicleJourneyStructure] = field(
        default_factory=list,
        metadata={
            "name": "DatedVehicleJourney",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    removed_dated_vehicle_journey: list[
        RemovedDatedVehicleJourneyStructure
    ] = field(
        default_factory=list,
        metadata={
            "name": "RemovedDatedVehicleJourney",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    service_journey_interchange: list[ServiceJourneyInterchangeStructure] = (
        field(
            default_factory=list,
            metadata={
                "name": "ServiceJourneyInterchange",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
    )
    removed_service_journey_interchange: list[
        RemovedServiceJourneyInterchangeStructure
    ] = field(
        default_factory=list,
        metadata={
            "name": "RemovedServiceJourneyInterchange",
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
