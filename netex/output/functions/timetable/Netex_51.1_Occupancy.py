from decimal import Decimal
from netex.models.all_public_transport_modes_enumeration import AllPublicTransportModesEnumeration
from netex.models.arrival_structure import ArrivalStructure
from netex.models.assistance_facility_enumeration import AssistanceFacilityEnumeration
from netex.models.assistance_facility_list import AssistanceFacilityList
from netex.models.authority_ref_structure import AuthorityRefStructure
from netex.models.block_ref import BlockRef
from netex.models.call import Call
from netex.models.calls_rel_structure import CallsRelStructure
from netex.models.codespace import Codespace
from netex.models.codespace_ref_structure import CodespaceRefStructure
from netex.models.codespaces_rel_structure import CodespacesRelStructure
from netex.models.contact_structure import ContactStructure
from netex.models.data_objects_rel_structure import DataObjectsRelStructure
from netex.models.day_of_week_enumeration import DayOfWeekEnumeration
from netex.models.day_type_assignment import DayTypeAssignment
from netex.models.day_type_assignments_in_frame_rel_structure import DayTypeAssignmentsInFrameRelStructure
from netex.models.day_type_ref import DayTypeRef
from netex.models.day_type_refs_rel_structure import DayTypeRefsRelStructure
from netex.models.day_types_in_frame_rel_structure import DayTypesInFrameRelStructure
from netex.models.delivery_variant import DeliveryVariant
from netex.models.delivery_variant_type_enumeration import DeliveryVariantTypeEnumeration
from netex.models.delivery_variants_rel_structure import DeliveryVariantsRelStructure
from netex.models.departure_structure import DepartureStructure
from netex.models.destination_display import DestinationDisplay
from netex.models.destination_display_ref import DestinationDisplayRef
from netex.models.destination_displays_in_frame_rel_structure import DestinationDisplaysInFrameRelStructure
from netex.models.direction import Direction
from netex.models.direction_ref import DirectionRef
from netex.models.direction_type import DirectionType
from netex.models.directions_in_frame_rel_structure import DirectionsInFrameRelStructure
from netex.models.entity_in_version_structure import AvailabilityCondition
from netex.models.entity_in_version_structure import DayType
from netex.models.entity_in_version_structure import OperatingDay
from netex.models.entity_in_version_structure import ValidityConditionsRelStructure
from netex.models.fare_class_enumeration import FareClassEnumeration
from netex.models.fare_classes import FareClasses
from netex.models.general_version_frame_structure import CompositeFrame
from netex.models.general_version_frame_structure import FramesRelStructure
from netex.models.group_of_links import GroupOfLinks
from netex.models.group_of_links_in_frame_rel_structure import GroupOfLinksInFrameRelStructure
from netex.models.group_of_timing_links_ref import GroupOfTimingLinksRef
from netex.models.holiday_type_enumeration import HolidayTypeEnumeration
from netex.models.journey_accounting import JourneyAccounting
from netex.models.journey_accounting_enumeration import JourneyAccountingEnumeration
from netex.models.journey_accountings_rel_structure import JourneyAccountingsRelStructure
from netex.models.journey_pattern_refs_rel_structure import JourneyPatternRefsRelStructure
from netex.models.journey_pattern_run_time import JourneyPatternRunTime
from netex.models.journey_pattern_run_times_rel_structure import JourneyPatternRunTimesRelStructure
from netex.models.journey_pattern_view import JourneyPatternView
from netex.models.journey_patterns_in_frame_rel_structure import JourneyPatternsInFrameRelStructure
from netex.models.journey_run_time import JourneyRunTime
from netex.models.journey_run_times_rel_structure import JourneyRunTimesRelStructure
from netex.models.journey_wait_time import JourneyWaitTime
from netex.models.journey_wait_times_rel_structure import JourneyWaitTimesRelStructure
from netex.models.journeys_in_frame_rel_structure import JourneysInFrameRelStructure
from netex.models.line import Line
from netex.models.line_ref import LineRef
from netex.models.lines_in_frame_rel_structure import LinesInFrameRelStructure
from netex.models.link_refs_rel_structure import LinkRefsRelStructure
from netex.models.links_in_journey_pattern_rel_structure import LinksInJourneyPatternRelStructure
from netex.models.locale import Locale
from netex.models.location_structure_2 import LocationStructure2
from netex.models.luggage_carriage_enumeration import LuggageCarriageEnumeration
from netex.models.luggage_carriage_facility_list import LuggageCarriageFacilityList
from netex.models.mobility_facility_enumeration import MobilityFacilityEnumeration
from netex.models.mobility_facility_list import MobilityFacilityList
from netex.models.multilingual_string import MultilingualString
from netex.models.notice import Notice
from netex.models.notice_assignment import NoticeAssignment
from netex.models.notice_assignments_rel_structure import NoticeAssignmentsRelStructure
from netex.models.notice_ref import NoticeRef
from netex.models.notices_in_frame_rel_structure import NoticesInFrameRelStructure
from netex.models.nuisance_facility_enumeration import NuisanceFacilityEnumeration
from netex.models.nuisance_facility_list import NuisanceFacilityList
from netex.models.occupancy_enumeration import OccupancyEnumeration
from netex.models.occupancy_view_in_frame_rel_structure import OccupancyViewInFrameRelStructure
from netex.models.occupancy_view_ref_structure import OccupancyViewRefStructure
from netex.models.occupancy_view_rel_structure import OccupancyViewRelStructure
from netex.models.occupancy_view_version_structure import OccupancyViewVersionStructure
from netex.models.onward_timing_link_view import OnwardTimingLinkView
from netex.models.operating_day_ref import OperatingDayRef
from netex.models.operating_day_ref_structure import OperatingDayRefStructure
from netex.models.operating_days_in_frame_rel_structure import OperatingDaysInFrameRelStructure
from netex.models.operating_period import OperatingPeriod
from netex.models.operating_periods_in_frame_rel_structure import OperatingPeriodsInFrameRelStructure
from netex.models.operator import Operator
from netex.models.operator_ref import OperatorRef
from netex.models.organisation_ref_structure import OrganisationRefStructure
from netex.models.organisations_in_frame_rel_structure import OrganisationsInFrameRelStructure
from netex.models.participant_ref import ParticipantRef
from netex.models.passenger_information_facility_enumeration import PassengerInformationFacilityEnumeration
from netex.models.passenger_information_facility_list import PassengerInformationFacilityList
from netex.models.points_in_journey_pattern_rel_structure import PointsInJourneyPatternRelStructure
from netex.models.presentation_structure import PresentationStructure
from netex.models.properties_of_day_rel_structure import PropertiesOfDayRelStructure
from netex.models.property_of_day import PropertyOfDay
from netex.models.property_of_day_structure import PropertyOfDayStructure
from netex.models.public_code_structure import PublicCodeStructure
from netex.models.publication_delivery import PublicationDelivery
from netex.models.resource_frame import ResourceFrame
from netex.models.resource_frame_ref import ResourceFrameRef
from netex.models.route import Route
from netex.models.route_ref import RouteRef
from netex.models.route_ref_structure import RouteRefStructure
from netex.models.route_refs_rel_structure import RouteRefsRelStructure
from netex.models.routes_in_frame_rel_structure import RoutesInFrameRelStructure
from netex.models.scheduled_stop_point import ScheduledStopPoint
from netex.models.scheduled_stop_point_ref import ScheduledStopPointRef
from netex.models.scheduled_stop_point_ref_structure import ScheduledStopPointRefStructure
from netex.models.scheduled_stop_points_in_frame_rel_structure import ScheduledStopPointsInFrameRelStructure
from netex.models.season_enumeration import SeasonEnumeration
from netex.models.service_calendar import ServiceCalendar
from netex.models.service_calendar_frame import ServiceCalendarFrame
from netex.models.service_calendar_frame_ref import ServiceCalendarFrameRef
from netex.models.service_facility_set import ServiceFacilitySet
from netex.models.service_facility_set_ref import ServiceFacilitySetRef
from netex.models.service_facility_sets_in_frame_rel_structure import ServiceFacilitySetsInFrameRelStructure
from netex.models.service_facility_sets_rel_structure import ServiceFacilitySetsRelStructure
from netex.models.service_frame import ServiceFrame
from netex.models.service_frame_ref import ServiceFrameRef
from netex.models.service_journey import ServiceJourney
from netex.models.service_journey_pattern import ServiceJourneyPattern
from netex.models.service_journey_pattern_ref import ServiceJourneyPatternRef
from netex.models.service_link import ServiceLink
from netex.models.service_link_in_journey_pattern import ServiceLinkInJourneyPattern
from netex.models.service_link_ref import ServiceLinkRef
from netex.models.service_link_ref_structure import ServiceLinkRefStructure
from netex.models.service_links_in_frame_rel_structure import ServiceLinksInFrameRelStructure
from netex.models.service_links_in_journey_pattern_rel_structure import ServiceLinksInJourneyPatternRelStructure
from netex.models.service_pattern import ServicePattern
from netex.models.service_pattern_ref import ServicePatternRef
from netex.models.service_patterns_in_frame_rel_structure import ServicePatternsInFrameRelStructure
from netex.models.stop_point_in_journey_pattern import StopPointInJourneyPattern
from netex.models.stop_point_in_journey_pattern_ref import StopPointInJourneyPatternRef
from netex.models.stop_points_in_journey_pattern_rel_structure import StopPointsInJourneyPatternRelStructure
from netex.models.stop_type_enumeration import StopTypeEnumeration
from netex.models.ticketing_service_facility_enumeration import TicketingServiceFacilityEnumeration
from netex.models.ticketing_service_facility_list import TicketingServiceFacilityList
from netex.models.time_demand_type import TimeDemandType
from netex.models.time_demand_type_assignment import TimeDemandTypeAssignment
from netex.models.time_demand_type_assignments_in_frame_rel_structure import TimeDemandTypeAssignmentsInFrameRelStructure
from netex.models.time_demand_type_ref import TimeDemandTypeRef
from netex.models.time_demand_type_ref_structure import TimeDemandTypeRefStructure
from netex.models.time_demand_types_in_frame_rel_structure import TimeDemandTypesInFrameRelStructure
from netex.models.timeband_ref import TimebandRef
from netex.models.timetable_frame import TimetableFrame
from netex.models.timetabled_passing_time import TimetabledPassingTime
from netex.models.timetabled_passing_times_rel_structure import TimetabledPassingTimesRelStructure
from netex.models.timing_link import TimingLink
from netex.models.timing_link_ref import TimingLinkRef
from netex.models.timing_link_ref_structure import TimingLinkRefStructure
from netex.models.timing_links_in_frame_rel_structure import TimingLinksInFrameRelStructure
from netex.models.timing_pattern import TimingPattern
from netex.models.timing_patterns_in_frame_rel_structure import TimingPatternsInFrameRelStructure
from netex.models.timing_point import TimingPoint
from netex.models.timing_point_in_journey_pattern import TimingPointInJourneyPattern
from netex.models.timing_point_in_journey_pattern_ref import TimingPointInJourneyPatternRef
from netex.models.timing_point_ref import TimingPointRef
from netex.models.timing_point_ref_structure import TimingPointRefStructure
from netex.models.timing_point_status_enumeration import TimingPointStatusEnumeration
from netex.models.timing_points_in_frame_rel_structure import TimingPointsInFrameRelStructure
from netex.models.timing_points_in_journey_pattern_rel_structure import TimingPointsInJourneyPatternRelStructure
from netex.models.vehicle_journey_run_time import VehicleJourneyRunTime
from netex.models.vehicle_journey_run_times_rel_structure import VehicleJourneyRunTimesRelStructure
from netex.models.version_frame_defaults_structure import VersionFrameDefaultsStructure
from netex.models.version_frame_refs_rel_structure import VersionFrameRefsRelStructure
from netex.models.via_versioned_child_structure import ViaVersionedChildStructure
from netex.models.vias_rel_structure import ViasRelStructure
from xsdata.formats.dataclass.models.generics import DerivedElement
from xsdata.models.datatype import XmlDate
from xsdata.models.datatype import XmlDateTime
from xsdata.models.datatype import XmlDuration
from xsdata.models.datatype import XmlPeriod
from xsdata.models.datatype import XmlTime


obj = PublicationDelivery(
    publication_timestamp=XmlDateTime(2010, 12, 17, 9, 30, 47, 0, 0),
    participant_ref=ParticipantRef(
        value='SYS001'
    ),
    data_objects=DataObjectsRelStructure(
        choice=[
            CompositeFrame(
                id='hde:ACS@Line_24',
                version='1.0',
                codespaces=CodespacesRelStructure(
                    codespace_ref_or_codespace=[
                        Codespace(
                            id='mybus',
                            xmlns='mybus',
                            xmlns_url='http://www.mybuses.eu/stuff',
                            description=MultilingualString(
                                content=[
                                    'My buses',
                                ]
                            )
                        ),
                    ]
                ),
                frame_defaults=VersionFrameDefaultsStructure(
                    default_codespace_ref=CodespaceRefStructure(
                        value='',
                        ref='mybus'
                    )
                ),
                frames=FramesRelStructure(
                    common_frame=[
                        ServiceFrame(
                            id='mybus:ACS@Line_24@network',
                            version='1.0',
                            name=MultilingualString(
                                content=[
                                    'Stops for Winter timetable for route 24 ',
                                ]
                            ),
                            codespaces=CodespacesRelStructure(
                                codespace_ref_or_codespace=[
                                    Codespace(
                                        id='hde',
                                        xmlns='hde',
                                        xmlns_url='http://www.halt.de/',
                                        description=MultilingualString(
                                            content=[
                                                'Stop data  data',
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            prerequisites=VersionFrameRefsRelStructure(
                                version_frame_ref=[
                                    ResourceFrameRef(
                                        value='',
                                        version='1.0',
                                        ref='acs:ACS@Common_resources'
                                    ),
                                ]
                            ),
                            directions=DirectionsInFrameRelStructure(
                                direction=[
                                    Direction(
                                        id='mybus:DR_Westbound',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Westbound',
                                            ]
                                        )
                                    ),
                                    Direction(
                                        id='mybus:DR_Southbound',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Eastbound',
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            routes=RoutesInFrameRelStructure(
                                route_dummy=[
                                    Route(
                                        id='mybus:RT_24o',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Line 24 Alpha to Charley  (Details not GIVEN)',
                                            ]
                                        ),
                                        direction_type=DirectionType(

                                        ),
                                        direction_ref=DirectionRef(
                                            value='',
                                            version='any',
                                            ref='mybus:DR_Westbound'
                                        )
                                    ),
                                ]
                            ),
                            lines=LinesInFrameRelStructure(
                                line_dummy=[
                                    Line(
                                        id='mybus:LN_24',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Line 24 Alpha to Charley',
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            content=[
                                                'Line 24',
                                            ]
                                        ),
                                        transport_mode=AllPublicTransportModesEnumeration.BUS,
                                        public_code=PublicCodeStructure(
                                            value='24'
                                        ),
                                        operator_ref=OperatorRef(
                                            value='',
                                            version='1.0',
                                            ref='acs:ACS'
                                        ),
                                        routes=RouteRefsRelStructure(
                                            route_ref=[
                                                RouteRef(
                                                    value='',
                                                    ref='mybus:RT_24o'
                                                ),
                                            ]
                                        ),
                                        presentation=PresentationStructure(
                                            colour_name='Red'
                                        )
                                    ),
                                ]
                            ),
                            destination_displays=DestinationDisplaysInFrameRelStructure(
                                destination_display=[
                                    DestinationDisplay(
                                        id='mybus:DST_Bravo',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Bravo',
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            content=[
                                                'Bravo',
                                            ]
                                        ),
                                        public_code=PublicCodeStructure(
                                            value='Bravo'
                                        )
                                    ),
                                    DestinationDisplay(
                                        id='mybus:DST_Charley',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Charley',
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            content=[
                                                'Charley G',
                                            ]
                                        ),
                                        public_code=PublicCodeStructure(
                                            value='Charley'
                                        )
                                    ),
                                ]
                            ),
                            scheduled_stop_points=ScheduledStopPointsInFrameRelStructure(
                                scheduled_stop_point=[
                                    ScheduledStopPoint(
                                        id='mybus:SSP_001',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Alpha & Castle',
                                            ]
                                        ),
                                        location=LocationStructure2(
                                            longitude=Decimal('53.0000'),
                                            latitude=Decimal('0.1000')
                                        ),
                                        timing_point_status=TimingPointStatusEnumeration.TIMING_POINT,
                                        short_name=MultilingualString(
                                            content=[
                                                'Alpha',
                                            ]
                                        ),
                                        public_code=PublicCodeStructure(
                                            value='ALPH'
                                        ),
                                        stop_type=StopTypeEnumeration.ONSTREET_BUS,
                                        vehicle_modes=[
                                            AllPublicTransportModesEnumeration.BUS,
                                        ]
                                    ),
                                    ScheduledStopPoint(
                                        id='mybus:SSP_002',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Bravo Street',
                                            ]
                                        ),
                                        location=LocationStructure2(
                                            longitude=Decimal('53.2000'),
                                            latitude=Decimal('0.2000')
                                        ),
                                        timing_point_status=TimingPointStatusEnumeration.TIMING_POINT,
                                        short_name=MultilingualString(
                                            content=[
                                                'Bravo',
                                            ]
                                        ),
                                        public_code=PublicCodeStructure(
                                            value='BRAV'
                                        ),
                                        stop_type=StopTypeEnumeration.ONSTREET_BUS,
                                        vehicle_modes=[
                                            AllPublicTransportModesEnumeration.BUS,
                                        ]
                                    ),
                                    ScheduledStopPoint(
                                        id='mybus:SSP_077',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Charley Crescent',
                                            ]
                                        ),
                                        location=LocationStructure2(
                                            longitude=Decimal('53.3000'),
                                            latitude=Decimal('0.3000')
                                        ),
                                        timing_point_status=TimingPointStatusEnumeration.TIMING_POINT,
                                        short_name=MultilingualString(
                                            content=[
                                                'Charley',
                                            ]
                                        ),
                                        public_code=PublicCodeStructure(
                                            value='CHAS'
                                        ),
                                        stop_type=StopTypeEnumeration.ONSTREET_BUS,
                                        vehicle_modes=[
                                            AllPublicTransportModesEnumeration.BUS,
                                        ]
                                    ),
                                ]
                            ),
                            service_links=ServiceLinksInFrameRelStructure(
                                service_link=[
                                    ServiceLink(
                                        id='mybus:SSP_001_to_SSP_002',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Alpha & Castle to Bravo',
                                            ]
                                        ),
                                        from_point_ref=ScheduledStopPointRefStructure(
                                            value='',
                                            version='any',
                                            ref='mybus:SSP_001'
                                        ),
                                        to_point_ref=ScheduledStopPointRefStructure(
                                            value='',
                                            version='any',
                                            ref='mybus:SSP_002'
                                        )
                                    ),
                                    ServiceLink(
                                        id='mybus:SSP_002_to_SSP_077',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Bravo to Charley',
                                            ]
                                        ),
                                        from_point_ref=ScheduledStopPointRefStructure(
                                            value='',
                                            version='any',
                                            ref='mybus:SSP_002'
                                        ),
                                        to_point_ref=ScheduledStopPointRefStructure(
                                            value='',
                                            version='any',
                                            ref='mybus:SSP_077'
                                        )
                                    ),
                                ]
                            ),
                            service_patterns=ServicePatternsInFrameRelStructure(
                                service_pattern_or_journey_pattern_view=[
                                    ServicePattern(
                                        id='hde:svp_24o',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Alpha to Charley',
                                            ]
                                        ),
                                        route_ref_or_route_view=RouteRef(
                                            value='',
                                            version='any',
                                            ref='mybus:RT_24o'
                                        ),
                                        direction_type=DirectionType(

                                        ),
                                        journey_patterns=JourneyPatternRefsRelStructure(
                                            journey_pattern_ref=[
                                                ServiceJourneyPatternRef(
                                                    value='',
                                                    version='any',
                                                    ref='hde:sjp_24o'
                                                ),
                                            ]
                                        ),
                                        points_in_sequence=StopPointsInJourneyPatternRelStructure(
                                            stop_point_in_journey_pattern=[
                                                StopPointInJourneyPattern(
                                                    id='hde:spijp_24o_01',
                                                    version='any',
                                                    order=1,
                                                    scheduled_stop_point_ref=ScheduledStopPointRef(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:SSP_001'
                                                    ),
                                                    onward_service_link_ref=ServiceLinkRefStructure(
                                                        value='Redundant Information!',
                                                        version='any',
                                                        ref='mybus:SSP_001_to_SSP_002'
                                                    ),
                                                    for_alighting=False,
                                                    notice_assignments=NoticeAssignmentsRelStructure(
                                                        sales_notice_assignment_or_notice_assignment_or_notice_assignment_view=[
                                                            NoticeAssignment(
                                                                id='mybus:spijp_24o_01',
                                                                version='any',
                                                                name=MultilingualString(
                                                                    content=[
                                                                        'Next Stop Announcement for SSP_001',
                                                                    ]
                                                                ),
                                                                order=1,
                                                                notice_ref_or_group_of_notices_ref_or_notice=NoticeRef(
                                                                    value='',
                                                                    version='any',
                                                                    ref='mybus:Nxa_SSP_001'
                                                                ),
                                                                advertised=True
                                                            ),
                                                        ]
                                                    )
                                                ),
                                                StopPointInJourneyPattern(
                                                    id='hde:spijp_24o_02',
                                                    version='any',
                                                    order=2,
                                                    scheduled_stop_point_ref=ScheduledStopPointRef(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:SSP_002'
                                                    ),
                                                    onward_service_link_ref=ServiceLinkRefStructure(
                                                        value='Redundant Information!',
                                                        version='any',
                                                        ref='mybus:SSP_002_to_SSP_077'
                                                    ),
                                                    notice_assignments=NoticeAssignmentsRelStructure(
                                                        sales_notice_assignment_or_notice_assignment_or_notice_assignment_view=[
                                                            NoticeAssignment(
                                                                id='mybus:spijp_24o_02',
                                                                version='any',
                                                                name=MultilingualString(
                                                                    content=[
                                                                        'Next Stop Announcement for SSP_002',
                                                                    ]
                                                                ),
                                                                order=1,
                                                                notice_ref_or_group_of_notices_ref_or_notice=NoticeRef(
                                                                    value='',
                                                                    version='any',
                                                                    ref='mybus:Nxa_SSP_002'
                                                                ),
                                                                advertised=True
                                                            ),
                                                        ]
                                                    )
                                                ),
                                                StopPointInJourneyPattern(
                                                    id='hde:spijp_24o_03',
                                                    version='any',
                                                    order=3,
                                                    scheduled_stop_point_ref=ScheduledStopPointRef(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:SSP_077'
                                                    ),
                                                    for_boarding=False,
                                                    notice_assignments=NoticeAssignmentsRelStructure(
                                                        sales_notice_assignment_or_notice_assignment_or_notice_assignment_view=[
                                                            NoticeAssignment(
                                                                id='mybus:spijp_24o_03',
                                                                version='any',
                                                                name=MultilingualString(
                                                                    content=[
                                                                        'Next Stop Announcement for SSP_077',
                                                                    ]
                                                                ),
                                                                order=1,
                                                                notice_ref_or_group_of_notices_ref_or_notice=NoticeRef(
                                                                    value='',
                                                                    version='any',
                                                                    ref='mybus:Nxa_SSP_077'
                                                                ),
                                                                advertised=True
                                                            ),
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        links_in_sequence=ServiceLinksInJourneyPatternRelStructure(
                                            service_link_in_journey_pattern=[
                                                ServiceLinkInJourneyPattern(
                                                    id='hde:slijp_24o_01',
                                                    version='any',
                                                    order=1,
                                                    service_link_ref=ServiceLinkRef(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:SSP_001_to_SSP_002'
                                                    )
                                                ),
                                                ServiceLinkInJourneyPattern(
                                                    id='hde:slijp_24o_02',
                                                    version='any',
                                                    order=2,
                                                    service_link_ref=ServiceLinkRef(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:SSP_002_to_SSP_077'
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            timing_points=TimingPointsInFrameRelStructure(
                                timing_point=[
                                    TimingPoint(
                                        id='mybus:SSP_001_t1',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Between  Alpha   and Bravo Point 1',
                                            ]
                                        ),
                                        location=LocationStructure2(
                                            longitude=Decimal('53.2000'),
                                            latitude=Decimal('0.2000')
                                        ),
                                        timing_point_status=TimingPointStatusEnumeration.TIMING_POINT
                                    ),
                                    TimingPoint(
                                        id='mybus:SSP_001_t2',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Between  Alpha   and Bravo  Point 2',
                                            ]
                                        ),
                                        location=LocationStructure2(
                                            longitude=Decimal('53.3000'),
                                            latitude=Decimal('0.3000')
                                        ),
                                        timing_point_status=TimingPointStatusEnumeration.TIMING_POINT
                                    ),
                                    TimingPoint(
                                        id='mybus:SSP_002_t3',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Between  Bravo   and Charley  Point 1',
                                            ]
                                        ),
                                        location=LocationStructure2(
                                            longitude=Decimal('53.4000'),
                                            latitude=Decimal('0.4000')
                                        ),
                                        timing_point_status=TimingPointStatusEnumeration.TIMING_POINT
                                    ),
                                ]
                            ),
                            timing_links=TimingLinksInFrameRelStructure(
                                timing_link=[
                                    TimingLink(
                                        id='mybus:SSP_001_to_SSP_077',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Overall timing Alpha  to  Charley reen',
                                            ]
                                        ),
                                        from_point_ref=ScheduledStopPointRefStructure(
                                            value='',
                                            version='any',
                                            ref='mybus:SSP_001'
                                        ),
                                        to_point_ref=ScheduledStopPointRefStructure(
                                            value='',
                                            version='any',
                                            ref='mybus:SSP_077'
                                        )
                                    ),
                                    TimingLink(
                                        id='mybus:SSP_001_to_SSP_001_t1',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'After Alpha   t1',
                                            ]
                                        ),
                                        from_point_ref=ScheduledStopPointRefStructure(
                                            value='',
                                            version='any',
                                            ref='mybus:SSP_001'
                                        ),
                                        to_point_ref=TimingPointRefStructure(
                                            value='',
                                            version='any',
                                            ref='mybus:SSP_001_t1'
                                        )
                                    ),
                                    TimingLink(
                                        id='mybus:SSP_001_t1_to_SSP_001_t2',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'After Alpha   t1 to After Alpha  t2',
                                            ]
                                        ),
                                        from_point_ref=TimingPointRefStructure(
                                            value='',
                                            version='any',
                                            ref='mybus:SSP_001_t1'
                                        ),
                                        to_point_ref=TimingPointRefStructure(
                                            value='',
                                            version='any',
                                            ref='mybus:SSP_002_t3'
                                        )
                                    ),
                                    TimingLink(
                                        id='mybus:SSP_001_t2_to_SSP_002',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'After Alpha  t2 to Bravo',
                                            ]
                                        ),
                                        from_point_ref=TimingPointRefStructure(
                                            value='',
                                            version='any',
                                            ref='mybus:SSP_001_t2'
                                        ),
                                        to_point_ref=ScheduledStopPointRefStructure(
                                            value='',
                                            version='any',
                                            ref='mybus:SSP_002'
                                        )
                                    ),
                                    TimingLink(
                                        id='mybus:SSP_002_to_SSP_002_t3',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Bravo to After Bravo t1',
                                            ]
                                        ),
                                        from_point_ref=ScheduledStopPointRefStructure(
                                            value='',
                                            version='any',
                                            ref='mybus:SSP_002'
                                        ),
                                        to_point_ref=TimingPointRefStructure(
                                            value='',
                                            version='any',
                                            ref='mybus:SSP_002_t3'
                                        )
                                    ),
                                    TimingLink(
                                        id='mybus:SSP_002_t3_to_SSP_077',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'After Bravo t1 to Charley',
                                            ]
                                        ),
                                        from_point_ref=TimingPointRefStructure(
                                            value='',
                                            version='any',
                                            ref='mybus:SSP_002_t3'
                                        ),
                                        to_point_ref=ScheduledStopPointRefStructure(
                                            value='',
                                            version='any',
                                            ref='mybus:SSP_077'
                                        )
                                    ),
                                ]
                            ),
                            timing_patterns=TimingPatternsInFrameRelStructure(
                                timing_pattern=[
                                    TimingPattern(
                                        id='hde:tp_24o',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Route 24',
                                            ]
                                        ),
                                        route_ref=RouteRefStructure(
                                            value='',
                                            version='any',
                                            ref='mybus:RT_24o'
                                        ),
                                        direction_type=DirectionType(

                                        ),
                                        points_in_sequence=TimingPointsInJourneyPatternRelStructure(
                                            timing_point_in_journey_pattern=[
                                                TimingPointInJourneyPattern(
                                                    id='hde:tpijp_24o_01',
                                                    version='any',
                                                    order=1,
                                                    choice_1=DerivedElement(
                                                        qname='{http://www.netex.org.uk/netex}TimingPointRef',
                                                        value=ScheduledStopPointRefStructure(
                                                            value='',
                                                            version='any',
                                                            ref='mybus:SSP_001'
                                                        ),
                                                        type='{http://www.netex.org.uk/netex}ScheduledStopPointRefStructure'
                                                    ),
                                                    onward_timing_link_ref=TimingLinkRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:SSP_001_to_SSP_001_t1'
                                                    )
                                                ),
                                                TimingPointInJourneyPattern(
                                                    id='hde:tpijp_24o_02',
                                                    version='any',
                                                    order=2,
                                                    choice_1=TimingPointRef(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:SSP_001_t1'
                                                    ),
                                                    onward_timing_link_ref=TimingLinkRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:SSP_001_t1_to_SSP_001_t2'
                                                    )
                                                ),
                                                TimingPointInJourneyPattern(
                                                    id='hde:tpijp_24o_03',
                                                    version='any',
                                                    order=3,
                                                    choice_1=TimingPointRef(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:SSP_001_t2'
                                                    ),
                                                    onward_timing_link_ref=TimingLinkRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:SSP_001_t2_to_SSP_002'
                                                    )
                                                ),
                                                TimingPointInJourneyPattern(
                                                    id='hde:tpijp_24o_04',
                                                    version='any',
                                                    order=4,
                                                    choice_1=TimingPointRef(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:SSP_002'
                                                    ),
                                                    onward_timing_link_ref=TimingLinkRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:SSP_002_to_SSP_002_t3'
                                                    )
                                                ),
                                                TimingPointInJourneyPattern(
                                                    id='hde:tpijp_24o_05',
                                                    version='any',
                                                    order=5,
                                                    choice_1=TimingPointRef(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:SSP_002_t3'
                                                    ),
                                                    onward_timing_link_ref=TimingLinkRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:SSP_002_t3_to_SSP_077'
                                                    )
                                                ),
                                                TimingPointInJourneyPattern(
                                                    id='hde:tpijp_24o_06',
                                                    version='any',
                                                    order=6,
                                                    choice_1=TimingPointRef(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:SSP_077'
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            journey_patterns=JourneyPatternsInFrameRelStructure(
                                journey_pattern_dummy=[
                                    ServiceJourneyPattern(
                                        id='hde:sjp_24o',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Alpha to Charley - All POINTs',
                                            ]
                                        ),
                                        route_ref_or_route_view=RouteRef(
                                            value='',
                                            version='any',
                                            ref='mybus:RT_24o'
                                        ),
                                        direction_type=DirectionType(

                                        ),
                                        run_times=JourneyPatternRunTimesRelStructure(
                                            journey_pattern_run_time_ref_or_journey_pattern_run_time=[
                                                JourneyPatternRunTime(
                                                    id='mybus:jprt_24o1_SSP_001_to_SSP_077',
                                                    version='any',
                                                    time_demand_type_ref_or_timeband_ref=TimeDemandTypeRef(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:tdt_01'
                                                    ),
                                                    timing_link_ref=TimingLinkRef(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:SSP_001_to_SSP_077'
                                                    ),
                                                    run_time=XmlDuration("PT70M")
                                                ),
                                            ]
                                        ),
                                        points_in_sequence=PointsInJourneyPatternRelStructure(
                                            point_in_journey_pattern_or_stop_point_in_journey_pattern_or_timing_point_in_journey_pattern=[
                                                StopPointInJourneyPattern(
                                                    id='hde:pijp_24o_01',
                                                    version='any',
                                                    order=1,
                                                    scheduled_stop_point_ref=ScheduledStopPointRef(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:SSP_001'
                                                    )
                                                ),
                                                TimingPointInJourneyPattern(
                                                    id='hde:pijp_24o_02',
                                                    version='any',
                                                    order=2,
                                                    choice_1=TimingPointRef(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:SSP_001_t1'
                                                    ),
                                                    notice_assignments=NoticeAssignmentsRelStructure(
                                                        sales_notice_assignment_or_notice_assignment_or_notice_assignment_view=[
                                                            NoticeAssignment(
                                                                id='mybus:pijp_24o_02',
                                                                version='any',
                                                                name=MultilingualString(
                                                                    content=[
                                                                        'Next Stop Announcement for SSP_001',
                                                                    ]
                                                                ),
                                                                order=1,
                                                                notice_ref_or_group_of_notices_ref_or_notice=NoticeRef(
                                                                    value='',
                                                                    version='any',
                                                                    ref='mybus:Nxa_SSP_001'
                                                                ),
                                                                advertised=True
                                                            ),
                                                        ]
                                                    )
                                                ),
                                                TimingPointInJourneyPattern(
                                                    id='hde:pijp_24o_03',
                                                    version='any',
                                                    order=3,
                                                    choice_1=TimingPointRef(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:SSP_001_t2'
                                                    )
                                                ),
                                                StopPointInJourneyPattern(
                                                    id='hde:pijp_24o_04',
                                                    version='any',
                                                    order=4,
                                                    scheduled_stop_point_ref=ScheduledStopPointRef(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:SSP_002'
                                                    ),
                                                    notice_assignments=NoticeAssignmentsRelStructure(
                                                        sales_notice_assignment_or_notice_assignment_or_notice_assignment_view=[
                                                            NoticeAssignment(
                                                                id='mybus:pijp_24o_04',
                                                                version='any',
                                                                name=MultilingualString(
                                                                    content=[
                                                                        'Next Stop Announcement for SSP_002',
                                                                    ]
                                                                ),
                                                                order=1,
                                                                notice_ref_or_group_of_notices_ref_or_notice=NoticeRef(
                                                                    value='',
                                                                    version='any',
                                                                    ref='mybus:Nxa_SSP_002'
                                                                ),
                                                                advertised=True
                                                            ),
                                                        ]
                                                    )
                                                ),
                                                TimingPointInJourneyPattern(
                                                    id='hde:tpip_24o_05',
                                                    version='any',
                                                    order=5,
                                                    choice_1=TimingPointRef(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:SSP_002_t3'
                                                    )
                                                ),
                                                StopPointInJourneyPattern(
                                                    id='hde:tpip_24o_06',
                                                    version='any',
                                                    order=6,
                                                    scheduled_stop_point_ref=ScheduledStopPointRef(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:SSP_077'
                                                    ),
                                                    notice_assignments=NoticeAssignmentsRelStructure(
                                                        sales_notice_assignment_or_notice_assignment_or_notice_assignment_view=[
                                                            NoticeAssignment(
                                                                id='mybus:tpip_24o_06',
                                                                version='any',
                                                                name=MultilingualString(
                                                                    content=[
                                                                        'Next Stop Announcement for SSP_077',
                                                                    ]
                                                                ),
                                                                order=1,
                                                                notice_ref_or_group_of_notices_ref_or_notice=NoticeRef(
                                                                    value='',
                                                                    version='any',
                                                                    ref='mybus:Nxa_SSP_077'
                                                                ),
                                                                advertised=True
                                                            ),
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        links_in_sequence=LinksInJourneyPatternRelStructure(
                                            service_link_in_journey_pattern_or_timing_link_in_journey_pattern=[
                                                ServiceLinkInJourneyPattern(
                                                    id='hde:lijp_24o_01',
                                                    version='any',
                                                    order=1,
                                                    service_link_ref=ServiceLinkRef(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:SSP_001_to_SSP_002'
                                                    )
                                                ),
                                                ServiceLinkInJourneyPattern(
                                                    id='hde:lijp_24o_02',
                                                    version='any',
                                                    order=2,
                                                    service_link_ref=ServiceLinkRef(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:SSP_002_to_SSP_077'
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            time_demand_types=TimeDemandTypesInFrameRelStructure(
                                time_demand_type=[
                                    TimeDemandType(
                                        id='mybus:tdt_01',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Normal Day',
                                            ]
                                        ),
                                        run_times=JourneyRunTimesRelStructure(
                                            journey_run_time=[
                                                JourneyRunTime(
                                                    id='mybus:tdtr_TD01_SSP_001_to_SSP_001_t1',
                                                    version='any',
                                                    timing_link_ref=TimingLinkRef(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:SSP_001_to_SSP_001_t1'
                                                    ),
                                                    run_time=XmlDuration("PT10M")
                                                ),
                                                JourneyRunTime(
                                                    id='mybus:tdtr_TD01_SSP_001_t1_to_SSP_001_t2',
                                                    version='any',
                                                    timing_link_ref=TimingLinkRef(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:SSP_001_t1_to_SSP_001_t2'
                                                    ),
                                                    run_time=XmlDuration("PT10M")
                                                ),
                                                JourneyRunTime(
                                                    id='mybus:tdtr_TD01_SSP_001_t2_to_SSP_002',
                                                    version='any',
                                                    timing_link_ref=TimingLinkRef(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:SSP_001_t2_to_SSP_002'
                                                    ),
                                                    run_time=XmlDuration("PT10M")
                                                ),
                                                JourneyRunTime(
                                                    id='mybus:tdtr_TD01_SSP_002_to_SSP_002_t3',
                                                    version='any',
                                                    timing_link_ref=TimingLinkRef(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:SSP_002_to_SSP_002_t3'
                                                    ),
                                                    run_time=XmlDuration("PT18M")
                                                ),
                                                JourneyRunTime(
                                                    id='mybus:tdtr_TD01_SSP_002_t3_to_SSP_077',
                                                    version='any',
                                                    timing_link_ref=TimingLinkRef(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:SSP_002_t3_to_SSP_077'
                                                    ),
                                                    run_time=XmlDuration("PT20M")
                                                ),
                                            ]
                                        ),
                                        wait_times=JourneyWaitTimesRelStructure(
                                            journey_wait_time=[
                                                JourneyWaitTime(
                                                    id='mybus:tdwt_24o1_SSP_002',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Wait at Stop B',
                                                        ]
                                                    ),
                                                    choice=ScheduledStopPointRef(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:SSP_002'
                                                    ),
                                                    wait_time=XmlDuration("PT2M")
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            time_demand_type_assignments=TimeDemandTypeAssignmentsInFrameRelStructure(
                                time_demand_type_assignment=[
                                    TimeDemandTypeAssignment(
                                        id='mybus:TA_001',
                                        version='any',
                                        order=1,
                                        time_demand_type_ref=TimeDemandTypeRef(
                                            value='',
                                            version='any',
                                            ref='mybus:tdt_01'
                                        ),
                                        timeband_ref=TimebandRef(
                                            value='',
                                            ref='mybus:tdt_01'
                                        ),
                                        group_of_timing_links_ref=GroupOfTimingLinksRef(
                                            value='',
                                            version='any',
                                            ref='mybus:Bogus'
                                        )
                                    ),
                                ]
                            ),
                            timing_link_groups=GroupOfLinksInFrameRelStructure(
                                group_of_links=[
                                    GroupOfLinks(
                                        id='mybus:Bogus',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'bogus group',
                                            ]
                                        ),
                                        members=LinkRefsRelStructure(
                                            choice=[
                                                TimingLinkRef(
                                                    value='',
                                                    version='any',
                                                    ref='mybus:SSP_001_t2_to_SSP_002'
                                                ),
                                                TimingLinkRef(
                                                    value='',
                                                    version='any',
                                                    ref='mybus:SSP_002_to_SSP_002_t3'
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            notices=NoticesInFrameRelStructure(
                                notice=[
                                    Notice(
                                        id='mybus:Nxa_SSP_001',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Next Stop Announcement for SSP_002',
                                            ]
                                        ),
                                        text=MultilingualString(
                                            lang='en',
                                            content=[
                                                'Welcome This service goes to Charley Crescent. Stopping everywhere',
                                            ]
                                        ),
                                        variants=DeliveryVariantsRelStructure(
                                            delivery_variant=[
                                                DeliveryVariant(
                                                    id='mybus:Nxa_SSP_001_en',
                                                    version='any',
                                                    delivery_variant_media_type=DeliveryVariantTypeEnumeration.TEXT_TO_SPEECH,
                                                    variant_text=MultilingualString(
                                                        lang='de',
                                                        content=[
                                                            'Welcome This service goes to Charley Crescent.',
                                                        ]
                                                    )
                                                ),
                                                DeliveryVariant(
                                                    id='mybus:Nxa_SSP_001_de',
                                                    version='any',
                                                    delivery_variant_media_type=DeliveryVariantTypeEnumeration.TEXT_TO_SPEECH,
                                                    variant_text=MultilingualString(
                                                        lang='de',
                                                        content=[
                                                            'Willkommen  Dieser Dienst   fahrt nach Charley Crescent.',
                                                        ]
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    Notice(
                                        id='mybus:Nxa_SSP_002',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Next Stop Announcement for SSP_002',
                                            ]
                                        ),
                                        text=MultilingualString(
                                            lang='en',
                                            content=[
                                                'Next Stop is Bravo Road. Alight here for Chocolate Museum',
                                            ]
                                        ),
                                        variants=DeliveryVariantsRelStructure(
                                            delivery_variant=[
                                                DeliveryVariant(
                                                    id='mybus:Nxa_SSP_002_en',
                                                    version='any',
                                                    delivery_variant_media_type=DeliveryVariantTypeEnumeration.TEXT_TO_SPEECH,
                                                    variant_text=MultilingualString(
                                                        lang='de',
                                                        content=[
                                                            'Next Stop is Bravo Road',
                                                        ]
                                                    )
                                                ),
                                                DeliveryVariant(
                                                    id='mybus:Nxa_SSP_002_de',
                                                    version='any',
                                                    delivery_variant_media_type=DeliveryVariantTypeEnumeration.TEXT_TO_SPEECH,
                                                    variant_text=MultilingualString(
                                                        lang='de',
                                                        content=[
                                                            'Nachste Haltstelle Bravo Road.  ',
                                                        ]
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    Notice(
                                        id='mybus:Nxa_SSP_077',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Next Stop Announcement for SSP_077',
                                            ]
                                        ),
                                        text=MultilingualString(
                                            lang='en',
                                            content=[
                                                'Next Stop is Charley Road. Service Terminates here',
                                            ]
                                        ),
                                        variants=DeliveryVariantsRelStructure(
                                            delivery_variant=[
                                                DeliveryVariant(
                                                    id='mybus:Nxa_SSP_002_en',
                                                    version='any',
                                                    delivery_variant_media_type=DeliveryVariantTypeEnumeration.TEXT_TO_SPEECH,
                                                    variant_text=MultilingualString(
                                                        lang='de',
                                                        content=[
                                                            'Next Stop is Charley Crescent. All alight here.',
                                                        ]
                                                    )
                                                ),
                                                DeliveryVariant(
                                                    id='mybus:Nxa_SSP_002_de',
                                                    version='any',
                                                    delivery_variant_media_type=DeliveryVariantTypeEnumeration.TEXT_TO_SPEECH,
                                                    variant_text=MultilingualString(
                                                        lang='de',
                                                        content=[
                                                            'Nachste Haltstelle Charley Crescent. Aussteigen',
                                                        ]
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            )
                        ),
                        TimetableFrame(
                            id='hde:LN_24',
                            validity_conditions_or_valid_between=[
                                ValidityConditionsRelStructure(
                                    choice=[
                                        AvailabilityCondition(
                                            id='hde:Cnd001',
                                            version='any',
                                            description=MultilingualString(
                                                content=[
                                                    'Sept  to April',
                                                ]
                                            ),
                                            from_date=XmlDateTime(2010, 11, 1, 0, 0, 0, 0, 0),
                                            to_date=XmlDateTime(2011, 4, 30, 0, 0, 0, 0, 0)
                                        ),
                                    ]
                                ),
                            ],
                            version='1.0',
                            name=MultilingualString(
                                content=[
                                    'Winter timetable for route 23 outbound',
                                ]
                            ),
                            prerequisites=VersionFrameRefsRelStructure(
                                version_frame_ref=[
                                    ServiceFrameRef(
                                        value='',
                                        version='1.0',
                                        ref='mybus:ACS@Line_24@network'
                                    ),
                                    ServiceCalendarFrameRef(
                                        value='',
                                        version='1.0',
                                        ref='hde:Calendar@2010'
                                    ),
                                ]
                            ),
                            vehicle_modes=[
                                AllPublicTransportModesEnumeration.BUS,
                            ],
                            vehicle_journeys=JourneysInFrameRelStructure(
                                choice=[
                                    ServiceJourney(
                                        id='hde:sj_24o_01',
                                        version='any',
                                        journey_accountings=JourneyAccountingsRelStructure(
                                            journey_accounting_ref_or_journey_accounting=[
                                                JourneyAccounting(
                                                    id='mytim:ac02',
                                                    version='any',
                                                    order=1,
                                                    organisation_ref_dummy_or_other_organisation_ref_or_transport_organisation_ref=DerivedElement(
                                                        qname='{http://www.netex.org.uk/netex}OrganisationRef',
                                                        value=AuthorityRefStructure(
                                                            value='EXTERNAL',
                                                            ref='txc:xshire'
                                                        ),
                                                        type='{http://www.netex.org.uk/netex}AuthorityRefStructure'
                                                    ),
                                                    accounting_type=JourneyAccountingEnumeration.SUBSIDY,
                                                    partial=[
                                                        False,
                                                    ],
                                                    distance=Decimal(20)
                                                ),
                                                JourneyAccounting(
                                                    id='mytim:ac03',
                                                    version='any',
                                                    order=2,
                                                    organisation_ref_dummy_or_other_organisation_ref_or_transport_organisation_ref=DerivedElement(
                                                        qname='{http://www.netex.org.uk/netex}OrganisationRef',
                                                        value=AuthorityRefStructure(
                                                            value='EXTERNAL',
                                                            ref='txc:xshire'
                                                        ),
                                                        type='{http://www.netex.org.uk/netex}AuthorityRefStructure'
                                                    ),
                                                    accounting_type=JourneyAccountingEnumeration.CONTRACT,
                                                    partial=[
                                                        False,
                                                    ],
                                                    distance=Decimal(20)
                                                ),
                                            ]
                                        ),
                                        departure_time=XmlTime(14, 20, 0, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    version='any',
                                                    ref='hde:DT_02-Everyday-NotHoliday'
                                                ),
                                                DayTypeRef(
                                                    value='',
                                                    version='any',
                                                    ref='hde:DT_ChristmasEve'
                                                ),
                                                DayTypeRef(
                                                    value='',
                                                    version='any',
                                                    ref='hde:DT_ChristmasDay'
                                                ),
                                                DayTypeRef(
                                                    value='',
                                                    version='any',
                                                    ref='hde:DT_ChristmasDayDisplacement'
                                                ),
                                                DayTypeRef(
                                                    value='',
                                                    version='any',
                                                    ref='hde:DT_NewYearsEve'
                                                ),
                                                DayTypeRef(
                                                    value='',
                                                    version='any',
                                                    ref='hde:DT_NewYearsDay'
                                                ),
                                                DayTypeRef(
                                                    value='',
                                                    version='any',
                                                    ref='hde:DT_2ndJanuary'
                                                ),
                                                DayTypeRef(
                                                    value='',
                                                    version='any',
                                                    ref='hde:DT_GoodFriday'
                                                ),
                                                DayTypeRef(
                                                    value='',
                                                    version='any',
                                                    ref='hde:DT_EasterSunday'
                                                ),
                                                DayTypeRef(
                                                    value='',
                                                    version='any',
                                                    ref='hde:DT_EasterMonday'
                                                ),
                                            ]
                                        ),
                                        journey_pattern_ref=ServicePatternRef(
                                            value='',
                                            version='any',
                                            ref='hde:svp_24o'
                                        ),
                                        time_demand_type_ref=TimeDemandTypeRefStructure(
                                            value='',
                                            version='any',
                                            ref='mybus:tdt_01'
                                        ),
                                        block_ref=BlockRef(
                                            value='EXTERNAL',
                                            ref='mybus:BLK_24o5'
                                        ),
                                        choice=LineRef(
                                            value='',
                                            version='any',
                                            ref='mybus:LN_24'
                                        ),
                                        journey_pattern_view=JourneyPatternView(
                                            route_ref_or_route_view=RouteRef(
                                                value='',
                                                version='any',
                                                ref='mybus:RT_24o'
                                            ),
                                            direction_type=DirectionType(

                                            ),
                                            destination_display_ref_or_destination_display_view=DestinationDisplayRef(
                                                value='',
                                                version='any',
                                                ref='mybus:DST_Charley'
                                            )
                                        ),
                                        run_times=VehicleJourneyRunTimesRelStructure(
                                            vehicle_journey_run_time=[
                                                VehicleJourneyRunTime(
                                                    id='hde:vjrt_sj_24o_01',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Overall run time',
                                                        ]
                                                    ),
                                                    time_demand_type_ref_or_timeband_ref=TimeDemandTypeRef(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:tdt_01'
                                                    ),
                                                    timing_link_ref=TimingLinkRef(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:SSP_001_to_SSP_077'
                                                    ),
                                                    run_time=XmlDuration("PT70M")
                                                ),
                                            ]
                                        ),
                                        passing_times=TimetabledPassingTimesRelStructure(
                                            timetabled_passing_time=[
                                                TimetabledPassingTime(
                                                    id='mybus:tpt_24o_01_SSP_001',
                                                    version='any',
                                                    point_in_journey_pattern_ref=StopPointInJourneyPatternRef(
                                                        value='',
                                                        version='any',
                                                        ref='hde:spijp_24o_01'
                                                    ),
                                                    departure_time=XmlTime(14, 0, 0, 0, 0)
                                                ),
                                                TimetabledPassingTime(
                                                    id='hde:tpt_24o_01_SSP_001_t1',
                                                    version='any',
                                                    point_in_journey_pattern_ref=TimingPointInJourneyPatternRef(
                                                        value='',
                                                        version='any',
                                                        ref='hde:tpijp_24o_02'
                                                    ),
                                                    departure_time=XmlTime(14, 10, 0, 0, 0),
                                                    occupancies=OccupancyViewRelStructure(
                                                        occupancy_view_or_occupancy_view_ref=[
                                                            OccupancyViewVersionStructure(
                                                                id='occ1',
                                                                version='any',
                                                                occupancy_level=OccupancyEnumeration.FEW_SEATS_AVAILABLE
                                                            ),
                                                        ]
                                                    )
                                                ),
                                                TimetabledPassingTime(
                                                    id='hde:tpt_24o_01_SSP_001_t2',
                                                    version='any',
                                                    point_in_journey_pattern_ref=TimingPointInJourneyPatternRef(
                                                        value='',
                                                        version='any',
                                                        ref='hde:tpijp_24o_03'
                                                    ),
                                                    departure_time=XmlTime(14, 20, 0, 0, 0)
                                                ),
                                                TimetabledPassingTime(
                                                    id='mybus:tpt_24o_01_SSP_002',
                                                    version='any',
                                                    point_in_journey_pattern_ref=StopPointInJourneyPatternRef(
                                                        value='',
                                                        version='any',
                                                        ref='hde:spijp_24o_02'
                                                    ),
                                                    departure_time=XmlTime(14, 30, 0, 0, 0)
                                                ),
                                                TimetabledPassingTime(
                                                    id='hde:tpt_24o_01_SSP_002_t3',
                                                    version='any',
                                                    point_in_journey_pattern_ref=TimingPointInJourneyPatternRef(
                                                        value='',
                                                        version='any',
                                                        ref='hde:tpijp_24o_05'
                                                    ),
                                                    departure_time=XmlTime(14, 50, 0, 0, 0),
                                                    occupancies=OccupancyViewRelStructure(
                                                        occupancy_view_or_occupancy_view_ref=[
                                                            OccupancyViewVersionStructure(
                                                                id='occ2',
                                                                version='any',
                                                                passenger_category=MultilingualString(
                                                                    content=[
                                                                        'adult',
                                                                    ]
                                                                ),
                                                                occupancy_percentage=Decimal(60)
                                                            ),
                                                            OccupancyViewRefStructure(
                                                                value='',
                                                                version='any',
                                                                ref='occ4'
                                                            ),
                                                        ]
                                                    )
                                                ),
                                                TimetabledPassingTime(
                                                    id='mybus:tpt_24o_01_SSP_077',
                                                    version='any',
                                                    point_in_journey_pattern_ref=StopPointInJourneyPatternRef(
                                                        value='',
                                                        version='any',
                                                        ref='hde:spijp_24o_03'
                                                    ),
                                                    arrival_time=XmlTime(15, 10, 0, 0, 0)
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='hde:sj_24o_01_001',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:SSP_001'
                                                    ),
                                                    onward_timing_link_view=OnwardTimingLinkView(
                                                        timing_link_ref=TimingLinkRef(
                                                            value='',
                                                            version='any',
                                                            ref='mybus:SSP_001_to_SSP_001_t1'
                                                        ),
                                                        to_point_ref=TimingPointRefStructure(
                                                            value='',
                                                            version='any',
                                                            ref='mybus:SSP_001_t1'
                                                        )
                                                    ),
                                                    onward_service_link_ref_or_onward_service_link_view=ServiceLinkRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:SSP_001_to_SSP_002'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        for_alighting=False
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(14, 0, 0, 0, 0)
                                                    ),
                                                    order=1
                                                ),
                                                Call(
                                                    id='hde:sj_24o_01_002',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:SSP_002'
                                                    ),
                                                    onward_timing_link_view=OnwardTimingLinkView(
                                                        timing_link_ref=TimingLinkRef(
                                                            value='',
                                                            version='any',
                                                            ref='mybus:SSP_002_to_SSP_002_t3'
                                                        ),
                                                        to_point_ref=TimingPointRefStructure(
                                                            value='',
                                                            version='any',
                                                            ref='mybus:SSP_002_t3'
                                                        )
                                                    ),
                                                    onward_service_link_ref_or_onward_service_link_view=ServiceLinkRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:SSP_002_to_SSP_077'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(14, 30, 0, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(14, 32, 0, 0, 0),
                                                        wait_time=XmlDuration("PT2M"),
                                                        occupancies=OccupancyViewRelStructure(
                                                            occupancy_view_or_occupancy_view_ref=[
                                                                OccupancyViewVersionStructure(
                                                                    id='occ3',
                                                                    version='any',
                                                                    onboard_count=20
                                                                ),
                                                                OccupancyViewRefStructure(
                                                                    value='',
                                                                    version='any',
                                                                    ref='occ4'
                                                                ),
                                                            ]
                                                        )
                                                    ),
                                                    note=MultilingualString(
                                                        content=[
                                                            'Arrival at Terminus',
                                                        ]
                                                    ),
                                                    order=2
                                                ),
                                                Call(
                                                    id='hde:sj_24o_01_003',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:SSP_077'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(15, 10, 0, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        for_boarding=False
                                                    ),
                                                    order=3
                                                ),
                                            ]
                                        ),
                                        facilities=ServiceFacilitySetsRelStructure(
                                            restricted_service_facility_set_ref_or_service_facility_set_ref_or_service_facility_set=[
                                                ServiceFacilitySetRef(
                                                    value='',
                                                    version='any',
                                                    ref='hde:sfs_24o_01'
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='hde:sj_24o_02',
                                        version='any',
                                        departure_time=XmlTime(15, 20, 0, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    version='any',
                                                    ref='hde:DT_01-MF-NotHoliday'
                                                ),
                                            ]
                                        ),
                                        journey_pattern_ref=ServicePatternRef(
                                            value='',
                                            version='any',
                                            ref='hde:svp_24o'
                                        ),
                                        time_demand_type_ref=TimeDemandTypeRefStructure(
                                            value='',
                                            version='any',
                                            ref='mybus:tdt_01'
                                        ),
                                        block_ref=BlockRef(
                                            value='EXTERNAL',
                                            ref='mybus:BLK_24o8'
                                        ),
                                        choice=LineRef(
                                            value='',
                                            version='any',
                                            ref='mybus:LN_24'
                                        ),
                                        journey_pattern_view=JourneyPatternView(
                                            route_ref_or_route_view=RouteRef(
                                                value='',
                                                version='any',
                                                ref='mybus:RT_24o'
                                            ),
                                            direction_type=DirectionType(

                                            ),
                                            destination_display_ref_or_destination_display_view=DestinationDisplayRef(
                                                value='',
                                                version='any',
                                                ref='mybus:DST_Charley'
                                            )
                                        ),
                                        run_times=VehicleJourneyRunTimesRelStructure(
                                            vehicle_journey_run_time=[
                                                VehicleJourneyRunTime(
                                                    id='hde:vjrt_sj_24o_02',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Overall run time',
                                                        ]
                                                    ),
                                                    time_demand_type_ref_or_timeband_ref=TimeDemandTypeRef(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:tdt_01'
                                                    ),
                                                    timing_link_ref=TimingLinkRef(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:SSP_001_to_SSP_077'
                                                    ),
                                                    run_time=XmlDuration("PT70M")
                                                ),
                                            ]
                                        ),
                                        passing_times=TimetabledPassingTimesRelStructure(
                                            timetabled_passing_time=[
                                                TimetabledPassingTime(
                                                    id='mybus:tpt_24o_02_SSP_001',
                                                    version='any',
                                                    point_in_journey_pattern_ref=StopPointInJourneyPatternRef(
                                                        value='',
                                                        version='any',
                                                        ref='hde:spijp_24o_01'
                                                    ),
                                                    departure_time=XmlTime(15, 0, 0, 0, 0)
                                                ),
                                                TimetabledPassingTime(
                                                    id='hde:tpt_24o_02_SSP_001_t1',
                                                    version='any',
                                                    point_in_journey_pattern_ref=TimingPointInJourneyPatternRef(
                                                        value='',
                                                        version='any',
                                                        ref='hde:tpijp_24o_02'
                                                    ),
                                                    departure_time=XmlTime(15, 10, 0, 0, 0)
                                                ),
                                                TimetabledPassingTime(
                                                    id='hde:tpt_24o_02_SSP_001_t2',
                                                    version='any',
                                                    point_in_journey_pattern_ref=TimingPointInJourneyPatternRef(
                                                        value='',
                                                        version='any',
                                                        ref='hde:tpijp_24o_03'
                                                    ),
                                                    departure_time=XmlTime(15, 20, 0, 0, 0)
                                                ),
                                                TimetabledPassingTime(
                                                    id='mybus:tpt_24o_02_SSP_002',
                                                    version='any',
                                                    point_in_journey_pattern_ref=StopPointInJourneyPatternRef(
                                                        value='',
                                                        version='any',
                                                        ref='hde:spijp_24o_02'
                                                    ),
                                                    departure_time=XmlTime(15, 30, 0, 0, 0)
                                                ),
                                                TimetabledPassingTime(
                                                    id='hde:tpt_24o_02_SSP_002_t3',
                                                    version='any',
                                                    point_in_journey_pattern_ref=TimingPointInJourneyPatternRef(
                                                        value='',
                                                        version='any',
                                                        ref='hde:tpijp_24o_05'
                                                    ),
                                                    departure_time=XmlTime(15, 50, 0, 0, 0)
                                                ),
                                                TimetabledPassingTime(
                                                    id='mybus:tpt_24o_02_SSP_077',
                                                    version='any',
                                                    point_in_journey_pattern_ref=StopPointInJourneyPatternRef(
                                                        value='',
                                                        version='any',
                                                        ref='hde:spijp_24o_03'
                                                    ),
                                                    arrival_time=XmlTime(16, 10, 0, 0, 0)
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='hde:sj_24o_02_001',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:SSP_001'
                                                    ),
                                                    onward_timing_link_view=OnwardTimingLinkView(
                                                        timing_link_ref=TimingLinkRef(
                                                            value='',
                                                            version='any',
                                                            ref='mybus:SSP_001_to_SSP_001_t1'
                                                        ),
                                                        to_point_ref=TimingPointRefStructure(
                                                            value='',
                                                            version='any',
                                                            ref='mybus:SSP_001_t1'
                                                        )
                                                    ),
                                                    onward_service_link_ref_or_onward_service_link_view=ServiceLinkRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:SSP_001_to_SSP_002'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        for_alighting=False
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(15, 0, 0, 0, 0)
                                                    ),
                                                    vias=ViasRelStructure(
                                                        none_or_via=[
                                                            ViaVersionedChildStructure(
                                                                destination_display_ref_or_destination_display_view_or_name=DestinationDisplayRef(
                                                                    value='',
                                                                    version='any',
                                                                    ref='mybus:DST_Bravo'
                                                                )
                                                            ),
                                                        ]
                                                    ),
                                                    change_of_destination_display=False,
                                                    order=1
                                                ),
                                                Call(
                                                    id='hde:sj_24o_02_002',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:SSP_002'
                                                    ),
                                                    onward_timing_link_view=OnwardTimingLinkView(
                                                        timing_link_ref=TimingLinkRef(
                                                            value='',
                                                            version='any',
                                                            ref='mybus:SSP_002_to_SSP_002_t3'
                                                        ),
                                                        to_point_ref=TimingPointRefStructure(
                                                            value='',
                                                            version='any',
                                                            ref='mybus:SSP_002_t3'
                                                        )
                                                    ),
                                                    onward_service_link_ref_or_onward_service_link_view=ServiceLinkRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:SSP_002_to_SSP_077'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(15, 30, 0, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(15, 32, 0, 0, 0),
                                                        wait_time=XmlDuration("PT2M")
                                                    ),
                                                    order=2
                                                ),
                                                Call(
                                                    id='hde:sj_24o_02_003',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:SSP_077'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(16, 10, 0, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        for_boarding=False
                                                    ),
                                                    order=3
                                                ),
                                            ]
                                        ),
                                        facilities=ServiceFacilitySetsRelStructure(
                                            restricted_service_facility_set_ref_or_service_facility_set_ref_or_service_facility_set=[
                                                ServiceFacilitySetRef(
                                                    value='',
                                                    version='any',
                                                    ref='hde:sfs_24o_01'
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            service_facility_sets=ServiceFacilitySetsInFrameRelStructure(
                                service_facility_set=[
                                    ServiceFacilitySet(
                                        id='hde:sfs_24o_01',
                                        version='any',
                                        provided_by_ref=OrganisationRefStructure(
                                            value='EXTERNAL',
                                            ref='xyz:4567'
                                        ),
                                        assistance_facility_list=AssistanceFacilityList(
                                            value=[
                                                AssistanceFacilityEnumeration.BOARDING_ASSISTANCE,
                                                AssistanceFacilityEnumeration.CONDUCTOR,
                                                AssistanceFacilityEnumeration.WHEELCHAIR_ASSISTANCE,
                                            ]
                                        ),
                                        fare_classes=FareClasses(
                                            value=[
                                                FareClassEnumeration.STANDARD_CLASS,
                                            ]
                                        ),
                                        mobility_facility_list=MobilityFacilityList(
                                            value=[
                                                MobilityFacilityEnumeration.STEP_FREE_ACCESS,
                                                MobilityFacilityEnumeration.SUITABLE_FOR_WHEELCHAIRS,
                                            ]
                                        ),
                                        nuisance_facility_list=NuisanceFacilityList(
                                            value=[
                                                NuisanceFacilityEnumeration.NO_SMOKING,
                                            ]
                                        ),
                                        passenger_information_facility_list=PassengerInformationFacilityList(
                                            value=[
                                                PassengerInformationFacilityEnumeration.NEXT_STOP_INDICATOR,
                                                PassengerInformationFacilityEnumeration.REAL_TIME_CONNECTIONS,
                                                PassengerInformationFacilityEnumeration.STOP_ANNOUNCEMENTS,
                                            ]
                                        ),
                                        ticketing_service_facility_list=TicketingServiceFacilityList(
                                            value=[
                                                TicketingServiceFacilityEnumeration.PURCHASE,
                                            ]
                                        ),
                                        luggage_carriage_facility_list=LuggageCarriageFacilityList(
                                            value=[
                                                LuggageCarriageEnumeration.NO_BAGGAGE_STORAGE,
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            occupancies=OccupancyViewInFrameRelStructure(
                                occupancy_view=OccupancyViewVersionStructure(
                                    id='occ4',
                                    version='any',
                                    wheelchairs_onboard_count=2
                                )
                            )
                        ),
                        ServiceCalendarFrame(
                            id='hde:Calendar@2010',
                            version='1.0',
                            name=MultilingualString(
                                content=[
                                    'Service Calendar Nov to April 2010  (Compact Coding) ',
                                ]
                            ),
                            service_calendar=ServiceCalendar(
                                id='hde:Calendar@2010',
                                version='any',
                                from_date=XmlDate(2010, 11, 1),
                                to_date=XmlDate(2010, 11, 14)
                            ),
                            day_types=DayTypesInFrameRelStructure(
                                day_type_dummy=[
                                    DayType(
                                        id='hde:DT_01-MF-NotHoliday',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Weekdays unless a holiday',
                                            ]
                                        ),
                                        properties=PropertiesOfDayRelStructure(
                                            property_of_day=[
                                                PropertyOfDay(
                                                    days_of_week=[
                                                        DayOfWeekEnumeration.MONDAY,
                                                        DayOfWeekEnumeration.TUESDAY,
                                                        DayOfWeekEnumeration.WEDNESDAY,
                                                        DayOfWeekEnumeration.THURSDAY,
                                                        DayOfWeekEnumeration.FRIDAY,
                                                    ],
                                                    holiday_types=[
                                                        HolidayTypeEnumeration.NOT_HOLIDAY,
                                                    ]
                                                ),
                                            ]
                                        )
                                    ),
                                    DayType(
                                        id='hde:DT_02-Everyday-NotHoliday',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Everyday unless a holiday',
                                            ]
                                        ),
                                        properties=PropertiesOfDayRelStructure(
                                            property_of_day=[
                                                PropertyOfDay(
                                                    days_of_week=[
                                                        DayOfWeekEnumeration.EVERYDAY,
                                                    ],
                                                    holiday_types=[
                                                        HolidayTypeEnumeration.NOT_HOLIDAY,
                                                    ]
                                                ),
                                            ]
                                        )
                                    ),
                                    DayType(
                                        id='hde:DT_03-WE-NotHoliday',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Weekends unless a holiday',
                                            ]
                                        ),
                                        properties=PropertiesOfDayRelStructure(
                                            property_of_day=[
                                                PropertyOfDay(
                                                    days_of_week=[
                                                        DayOfWeekEnumeration.SATURDAY,
                                                        DayOfWeekEnumeration.SUNDAY,
                                                    ],
                                                    holiday_types=[
                                                        HolidayTypeEnumeration.NOT_HOLIDAY,
                                                    ]
                                                ),
                                            ]
                                        )
                                    ),
                                    DayType(
                                        id='hde:DT_04-AA-NotHoliday',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Holidays',
                                            ]
                                        ),
                                        properties=PropertiesOfDayRelStructure(
                                            property_of_day=[
                                                PropertyOfDay(
                                                    days_of_week=[
                                                        DayOfWeekEnumeration.EVERYDAY,
                                                    ],
                                                    holiday_types=[
                                                        HolidayTypeEnumeration.ANY_HOLIDAY,
                                                    ]
                                                ),
                                            ]
                                        )
                                    ),
                                    DayType(
                                        id='hde:DT_ChristmasEve',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Christmas Ev e  ',
                                            ]
                                        ),
                                        properties=PropertiesOfDayRelStructure(
                                            property_of_day=[
                                                PropertyOfDay(
                                                    month_of_year_or_day_of_month_or_day_of_year=PropertyOfDayStructure.DayOfYear(
                                                        value=XmlPeriod("--12-24")
                                                    ),
                                                    holiday_types=[
                                                        HolidayTypeEnumeration.EVE_OF_HOLIDAY,
                                                    ]
                                                ),
                                            ]
                                        )
                                    ),
                                    DayType(
                                        id='hde:DT_ChristmasDay',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Christmas Day  ',
                                            ]
                                        ),
                                        properties=PropertiesOfDayRelStructure(
                                            property_of_day=[
                                                PropertyOfDay(
                                                    month_of_year_or_day_of_month_or_day_of_year=PropertyOfDayStructure.DayOfYear(
                                                        value=XmlPeriod("--12-25")
                                                    ),
                                                    holiday_types=[
                                                        HolidayTypeEnumeration.NATIONAL_HOLIDAY,
                                                    ]
                                                ),
                                            ]
                                        )
                                    ),
                                    DayType(
                                        id='hde:DT_ChristmasDayDisplacement',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Christmas Day Displacement holidday ',
                                            ]
                                        ),
                                        properties=PropertiesOfDayRelStructure(
                                            property_of_day=[
                                                PropertyOfDay(
                                                    days_of_week=[
                                                        DayOfWeekEnumeration.MONDAY,
                                                        DayOfWeekEnumeration.TUESDAY,
                                                        DayOfWeekEnumeration.WEDNESDAY,
                                                        DayOfWeekEnumeration.THURSDAY,
                                                        DayOfWeekEnumeration.FRIDAY,
                                                    ],
                                                    holiday_types=[
                                                        HolidayTypeEnumeration.HOLIDAY_DISPLACEMENT_DAY,
                                                    ]
                                                ),
                                            ]
                                        )
                                    ),
                                    DayType(
                                        id='hde:DT_NewYearsEve',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                "NewYear's Eve  ",
                                            ]
                                        ),
                                        properties=PropertiesOfDayRelStructure(
                                            property_of_day=[
                                                PropertyOfDay(
                                                    month_of_year_or_day_of_month_or_day_of_year=PropertyOfDayStructure.DayOfYear(
                                                        value=XmlPeriod("--12-31")
                                                    ),
                                                    holiday_types=[
                                                        HolidayTypeEnumeration.EVE_OF_HOLIDAY,
                                                    ]
                                                ),
                                            ]
                                        )
                                    ),
                                    DayType(
                                        id='hde:DT_NewYearsDay',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                "NewYear's  Day  ",
                                            ]
                                        ),
                                        properties=PropertiesOfDayRelStructure(
                                            property_of_day=[
                                                PropertyOfDay(
                                                    month_of_year_or_day_of_month_or_day_of_year=PropertyOfDayStructure.DayOfYear(
                                                        value=XmlPeriod("--01-01")
                                                    ),
                                                    holiday_types=[
                                                        HolidayTypeEnumeration.NATIONAL_HOLIDAY,
                                                    ]
                                                ),
                                            ]
                                        )
                                    ),
                                    DayType(
                                        id='hde:DT_2ndJanuary',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                '2nd January Holiday (Scotland)  ',
                                            ]
                                        ),
                                        properties=PropertiesOfDayRelStructure(
                                            property_of_day=[
                                                PropertyOfDay(
                                                    month_of_year_or_day_of_month_or_day_of_year=PropertyOfDayStructure.DayOfYear(
                                                        value=XmlPeriod("--02-01")
                                                    ),
                                                    holiday_types=[
                                                        HolidayTypeEnumeration.REGIONAL_HOLIDAY,
                                                    ]
                                                ),
                                            ]
                                        )
                                    ),
                                    DayType(
                                        id='hde:DT_NewYearsDayDisplacement',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                "NewYear's  Day Displacement holiday ",
                                            ]
                                        ),
                                        properties=PropertiesOfDayRelStructure(
                                            property_of_day=[
                                                PropertyOfDay(
                                                    days_of_week=[
                                                        DayOfWeekEnumeration.MONDAY,
                                                        DayOfWeekEnumeration.TUESDAY,
                                                        DayOfWeekEnumeration.WEDNESDAY,
                                                        DayOfWeekEnumeration.THURSDAY,
                                                        DayOfWeekEnumeration.FRIDAY,
                                                    ],
                                                    holiday_types=[
                                                        HolidayTypeEnumeration.HOLIDAY_DISPLACEMENT_DAY,
                                                    ]
                                                ),
                                            ]
                                        )
                                    ),
                                    DayType(
                                        id='hde:DT_GoodFriday',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Good Friday ',
                                            ]
                                        ),
                                        properties=PropertiesOfDayRelStructure(
                                            property_of_day=[
                                                PropertyOfDay(
                                                    days_of_week=[
                                                        DayOfWeekEnumeration.FRIDAY,
                                                    ],
                                                    holiday_types=[
                                                        HolidayTypeEnumeration.NATIONAL_HOLIDAY,
                                                    ]
                                                ),
                                            ]
                                        )
                                    ),
                                    DayType(
                                        id='hde:DT_EasterSunday',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Easter Sunday  ',
                                            ]
                                        ),
                                        properties=PropertiesOfDayRelStructure(
                                            property_of_day=[
                                                PropertyOfDay(
                                                    days_of_week=[
                                                        DayOfWeekEnumeration.SUNDAY,
                                                    ],
                                                    holiday_types=[
                                                        HolidayTypeEnumeration.NATIONAL_HOLIDAY,
                                                    ]
                                                ),
                                            ]
                                        )
                                    ),
                                    DayType(
                                        id='hde:DT_EasterMonday',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Easter Monday',
                                            ]
                                        ),
                                        properties=PropertiesOfDayRelStructure(
                                            property_of_day=[
                                                PropertyOfDay(
                                                    days_of_week=[
                                                        DayOfWeekEnumeration.MONDAY,
                                                    ],
                                                    holiday_types=[
                                                        HolidayTypeEnumeration.NATIONAL_HOLIDAY,
                                                    ]
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            operating_days=OperatingDaysInFrameRelStructure(
                                operating_day=[
                                    OperatingDay(
                                        id='hde:OD_2010-11-01',
                                        version='any',
                                        calendar_date=XmlDate(2010, 11, 1),
                                        name=MultilingualString(
                                            content=[
                                                'Monday 2010-11-01',
                                            ]
                                        ),
                                        earliest_time=XmlTime(2, 0, 0, 0),
                                        day_length=XmlDuration("PT24H")
                                    ),
                                    OperatingDay(
                                        id='hde:OD_2011-04-30',
                                        version='any',
                                        calendar_date=XmlDate(2011, 4, 30),
                                        name=MultilingualString(
                                            content=[
                                                'Saturday 2011-04-30',
                                            ]
                                        ),
                                        earliest_time=XmlTime(2, 0, 0, 0),
                                        day_length=XmlDuration("PT24H")
                                    ),
                                ]
                            ),
                            operating_periods=OperatingPeriodsInFrameRelStructure(
                                operating_period_or_uic_operating_period=[
                                    OperatingPeriod(
                                        id='hde:op_010',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'WInter 2011',
                                            ]
                                        ),
                                        from_operating_day_ref_or_from_date=OperatingDayRefStructure(
                                            value='',
                                            version='any',
                                            ref='hde:OD_2010-11-01'
                                        ),
                                        to_operating_day_ref_or_to_date=OperatingDayRefStructure(
                                            value='',
                                            version='any',
                                            ref='hde:OD_2011-04-30'
                                        ),
                                        holiday_type=[
                                            HolidayTypeEnumeration.NOT_HOLIDAY,
                                        ],
                                        season=[
                                            SeasonEnumeration.WINTER,
                                        ]
                                    ),
                                ]
                            ),
                            day_type_assignments=DayTypeAssignmentsInFrameRelStructure(
                                day_type_assignment=[
                                    DayTypeAssignment(
                                        id='hde:DayAsgn_2010-11-01',
                                        version='any',
                                        description=MultilingualString(
                                            content=[
                                                'Monday 2010-11-01',
                                            ]
                                        ),
                                        order=1,
                                        choice=OperatingDayRef(
                                            value='',
                                            version='any',
                                            ref='hde:OD_2010-11-01'
                                        ),
                                        day_type_ref=DayTypeRef(
                                            value='',
                                            version='any',
                                            ref='hde:DT_01-MF-NotHoliday'
                                        )
                                    ),
                                    DayTypeAssignment(
                                        id='hde:DayAsgn_2010-11-02',
                                        version='any',
                                        description=MultilingualString(
                                            content=[
                                                'Tuesday 2010-11-02',
                                            ]
                                        ),
                                        order=1,
                                        choice=XmlDate(2010, 11, 2),
                                        day_type_ref=DayTypeRef(
                                            value='',
                                            version='any',
                                            ref='hde:DT_01-MF-NotHoliday'
                                        )
                                    ),
                                    DayTypeAssignment(
                                        id='hde:DayAsgn_2010-11-03',
                                        version='any',
                                        description=MultilingualString(
                                            content=[
                                                'Wednesday 2010-11-03',
                                            ]
                                        ),
                                        order=1,
                                        choice=XmlDate(2010, 11, 3),
                                        day_type_ref=DayTypeRef(
                                            value='',
                                            version='any',
                                            ref='hde:DT_01-MF-NotHoliday'
                                        )
                                    ),
                                    DayTypeAssignment(
                                        id='hde:DayAsgn_2010-11-04',
                                        version='any',
                                        description=MultilingualString(
                                            content=[
                                                'Thusday 2010-11-04',
                                            ]
                                        ),
                                        order=1,
                                        choice=XmlDate(2010, 11, 4),
                                        day_type_ref=DayTypeRef(
                                            value='',
                                            version='any',
                                            ref='hde:DT_01-MF-NotHoliday'
                                        )
                                    ),
                                    DayTypeAssignment(
                                        id='hde:DayAsgn_2010-11-05',
                                        version='any',
                                        description=MultilingualString(
                                            content=[
                                                'MFriday 2010-11-05',
                                            ]
                                        ),
                                        order=1,
                                        choice=XmlDate(2010, 11, 5),
                                        day_type_ref=DayTypeRef(
                                            value='',
                                            version='any',
                                            ref='hde:DT_01-MF-NotHoliday'
                                        )
                                    ),
                                    DayTypeAssignment(
                                        id='hde:DayAsgn_2010-11-06',
                                        version='any',
                                        description=MultilingualString(
                                            content=[
                                                'Saturday 2010-11-06',
                                            ]
                                        ),
                                        order=1,
                                        choice=XmlDate(2010, 11, 6),
                                        day_type_ref=DayTypeRef(
                                            value='',
                                            version='any',
                                            ref='hde:DT_03-WE-NotHoliday'
                                        )
                                    ),
                                    DayTypeAssignment(
                                        id='hde:DayAsgn_2010-11-07',
                                        version='any',
                                        description=MultilingualString(
                                            content=[
                                                'Sunday 2010-11-07',
                                            ]
                                        ),
                                        order=1,
                                        choice=XmlDate(2010, 11, 7),
                                        day_type_ref=DayTypeRef(
                                            value='',
                                            version='any',
                                            ref='hde:DT_03-WE-NotHoliday'
                                        )
                                    ),
                                    DayTypeAssignment(
                                        id='hde:DayAsgn_2010-11-08',
                                        version='any',
                                        description=MultilingualString(
                                            content=[
                                                'Monday 2010-11-08',
                                            ]
                                        ),
                                        order=1,
                                        choice=XmlDate(2010, 11, 8),
                                        day_type_ref=DayTypeRef(
                                            value='',
                                            version='any',
                                            ref='hde:DT_01-MF-NotHoliday'
                                        )
                                    ),
                                    DayTypeAssignment(
                                        id='hde:DayAsgn_2010-11-09',
                                        version='any',
                                        description=MultilingualString(
                                            content=[
                                                'Tuesday 2010-11-09',
                                            ]
                                        ),
                                        order=1,
                                        choice=XmlDate(2010, 11, 9),
                                        day_type_ref=DayTypeRef(
                                            value='',
                                            version='any',
                                            ref='hde:DT_01-MF-NotHoliday'
                                        )
                                    ),
                                    DayTypeAssignment(
                                        id='hde:DayAsgn_2010-11-10',
                                        version='any',
                                        description=MultilingualString(
                                            content=[
                                                'Wednesday 2010-11-10',
                                            ]
                                        ),
                                        order=1,
                                        choice=XmlDate(2010, 11, 10),
                                        day_type_ref=DayTypeRef(
                                            value='',
                                            version='any',
                                            ref='hde:DT_01-MF-NotHoliday'
                                        )
                                    ),
                                    DayTypeAssignment(
                                        id='hde:DayAsgn_2010-11-11',
                                        version='any',
                                        description=MultilingualString(
                                            content=[
                                                'Thusday 2010-11-11',
                                            ]
                                        ),
                                        order=1,
                                        choice=XmlDate(2010, 11, 11),
                                        day_type_ref=DayTypeRef(
                                            value='',
                                            version='any',
                                            ref='hde:DT_01-MF-NotHoliday'
                                        )
                                    ),
                                    DayTypeAssignment(
                                        id='hde:DayAsgn_2010-11-12',
                                        version='any',
                                        description=MultilingualString(
                                            content=[
                                                'MFriday 2010-11-12',
                                            ]
                                        ),
                                        order=1,
                                        choice=XmlDate(2010, 11, 12),
                                        day_type_ref=DayTypeRef(
                                            value='',
                                            version='any',
                                            ref='hde:DT_01-MF-NotHoliday'
                                        )
                                    ),
                                    DayTypeAssignment(
                                        id='hde:DayAsgn_2010-11-13',
                                        version='any',
                                        description=MultilingualString(
                                            content=[
                                                'Saturday 2010-11-13',
                                            ]
                                        ),
                                        order=1,
                                        choice=XmlDate(2010, 11, 13),
                                        day_type_ref=DayTypeRef(
                                            value='',
                                            version='any',
                                            ref='hde:DT_03-WE-NotHoliday'
                                        )
                                    ),
                                    DayTypeAssignment(
                                        id='hde:DayAsgn_2010-11-14',
                                        version='any',
                                        description=MultilingualString(
                                            content=[
                                                'Sunday 2010-11-14',
                                            ]
                                        ),
                                        order=1,
                                        choice=XmlDate(2010, 11, 14),
                                        day_type_ref=DayTypeRef(
                                            value='',
                                            version='any',
                                            ref='hde:DT_03-WE-NotHoliday'
                                        )
                                    ),
                                    DayTypeAssignment(
                                        id='hde:DayAsgn_2010-12-24',
                                        version='any',
                                        description=MultilingualString(
                                            content=[
                                                'Sunday 2010-12-24',
                                            ]
                                        ),
                                        order=1,
                                        choice=XmlDate(2010, 12, 31),
                                        day_type_ref=DayTypeRef(
                                            value='',
                                            version='any',
                                            ref='hde:DT_ChristmasEve'
                                        )
                                    ),
                                    DayTypeAssignment(
                                        id='hde:DayAsgn_2010-12-25',
                                        version='any',
                                        description=MultilingualString(
                                            content=[
                                                'Saturday 2010-12-25 Christams Day',
                                            ]
                                        ),
                                        order=1,
                                        choice=XmlDate(2010, 12, 25),
                                        day_type_ref=DayTypeRef(
                                            value='',
                                            version='any',
                                            ref='hde:DT_ChristmasDay'
                                        )
                                    ),
                                    DayTypeAssignment(
                                        id='hde:DayAsgn_2010-12-27',
                                        version='any',
                                        description=MultilingualString(
                                            content=[
                                                'Monday 2010-12-27 (Christjmas Day displacement holiday)',
                                            ]
                                        ),
                                        order=1,
                                        choice=XmlDate(2010, 12, 27),
                                        day_type_ref=DayTypeRef(
                                            value='',
                                            version='any',
                                            ref='hde:DT_ChristmasDayDisplacement'
                                        )
                                    ),
                                    DayTypeAssignment(
                                        id='hde:DayAsgn_2010-12-31',
                                        version='any',
                                        description=MultilingualString(
                                            content=[
                                                'Friday 2010-12-31  New Years eve',
                                            ]
                                        ),
                                        order=1,
                                        choice=XmlDate(2010, 12, 31),
                                        day_type_ref=DayTypeRef(
                                            value='',
                                            version='any',
                                            ref='hde:DT_NewYearsEve'
                                        )
                                    ),
                                    DayTypeAssignment(
                                        id='hde:DayAsgn_2011-01-01',
                                        version='any',
                                        description=MultilingualString(
                                            content=[
                                                'Saturday  2011-01-01 New Years day',
                                            ]
                                        ),
                                        order=1,
                                        choice=XmlDate(2011, 1, 1),
                                        day_type_ref=DayTypeRef(
                                            value='',
                                            version='any',
                                            ref='hde:DT_NewYearsDay'
                                        )
                                    ),
                                    DayTypeAssignment(
                                        id='hde:DayAsgn_2011-01-03',
                                        version='any',
                                        description=MultilingualString(
                                            content=[
                                                'Satuurday  2011-01-03 New Years day displacement',
                                            ]
                                        ),
                                        order=1,
                                        choice=XmlDate(2011, 1, 3),
                                        day_type_ref=DayTypeRef(
                                            value='',
                                            version='any',
                                            ref='hde:DT_NewYearsDayDisplacement'
                                        )
                                    ),
                                    DayTypeAssignment(
                                        id='hde:DayAsgn_>2011-04-22',
                                        version='any',
                                        description=MultilingualString(
                                            content=[
                                                'Friday 2011-04-22 Good Friday',
                                            ]
                                        ),
                                        order=1,
                                        choice=XmlDate(2011, 4, 22),
                                        day_type_ref=DayTypeRef(
                                            value='',
                                            version='any',
                                            ref='hde:DT_GoodFriday'
                                        )
                                    ),
                                    DayTypeAssignment(
                                        id='hde:DayAsgn_>2011-04-24',
                                        version='any',
                                        description=MultilingualString(
                                            content=[
                                                'Sunday 2011-04-24 Easter Sunday',
                                            ]
                                        ),
                                        order=1,
                                        choice=XmlDate(2011, 4, 24),
                                        day_type_ref=DayTypeRef(
                                            value='',
                                            version='any',
                                            ref='hde:DT_EasterSunday'
                                        )
                                    ),
                                    DayTypeAssignment(
                                        id='hde:DayAsgn_>2011-04-25',
                                        version='any',
                                        description=MultilingualString(
                                            content=[
                                                'Monday 2011-04-25 Easter Monday',
                                            ]
                                        ),
                                        order=1,
                                        choice=XmlDate(2011, 4, 25),
                                        day_type_ref=DayTypeRef(
                                            value='',
                                            version='any',
                                            ref='hde:DT_EasterMonday'
                                        )
                                    ),
                                    DayTypeAssignment(
                                        id='hde:DayAsgn_2011-04-29',
                                        version='any',
                                        description=MultilingualString(
                                            content=[
                                                'Friday2011-04-29',
                                            ]
                                        ),
                                        order=1,
                                        choice=XmlDate(2011, 4, 29),
                                        day_type_ref=DayTypeRef(
                                            value='',
                                            version='any',
                                            ref='hde:DT_01-MF-NotHoliday'
                                        )
                                    ),
                                    DayTypeAssignment(
                                        id='hde:DayAsgn_2011-04-30',
                                        version='any',
                                        description=MultilingualString(
                                            content=[
                                                'Saturday 2011-04-30',
                                            ]
                                        ),
                                        order=1,
                                        choice=OperatingDayRef(
                                            value='',
                                            version='any',
                                            ref='hde:OD_2011-04-30'
                                        ),
                                        day_type_ref=DayTypeRef(
                                            value='',
                                            version='any',
                                            ref='hde:DT_03-WE-NotHoliday'
                                        )
                                    ),
                                ]
                            )
                        ),
                        ResourceFrame(
                            id='acs:ACS@Common_resources',
                            version='1.0',
                            codespaces=CodespacesRelStructure(
                                codespace_ref_or_codespace=[
                                    Codespace(
                                        id='acs',
                                        xmlns='acs',
                                        xmlns_url='http://autocarssuperbe.fr',
                                        description=MultilingualString(
                                            content=[
                                                'Service data ',
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            frame_defaults=VersionFrameDefaultsStructure(
                                default_codespace_ref=CodespaceRefStructure(
                                    value='',
                                    ref='acs'
                                )
                            ),
                            organisations=OrganisationsInFrameRelStructure(
                                organisation_dummy_or_transport_organisation_dummy=[
                                    Operator(
                                        id='acs:ACS',
                                        version='1.0',
                                        name=MultilingualString(
                                            content=[
                                                'Autocars superbe',
                                            ]
                                        ),
                                        locale=Locale(
                                            default_language='fr'
                                        ),
                                        contact_details=ContactStructure(
                                            phone='+33-1-675-9876',
                                            url='http://autocarssuperbe.fr'
                                        )
                                    ),
                                ]
                            )
                        ),
                    ]
                )
            ),
        ]
    )
)
