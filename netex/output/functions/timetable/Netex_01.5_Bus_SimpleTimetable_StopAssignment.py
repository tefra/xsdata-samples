from decimal import Decimal
from netex.models.all_public_transport_modes_enumeration import AllPublicTransportModesEnumeration
from netex.models.arrival_structure import ArrivalStructure
from netex.models.call import Call
from netex.models.calls_rel_structure import CallsRelStructure
from netex.models.codespace import Codespace
from netex.models.codespace_ref_structure import CodespaceRefStructure
from netex.models.codespaces_rel_structure import CodespacesRelStructure
from netex.models.compass_bearing8_enumeration import CompassBearing8Enumeration
from netex.models.covered_enumeration import CoveredEnumeration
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
from netex.models.entity_in_version_structure import DayTypesRelStructure
from netex.models.entity_in_version_structure import ValidityConditionsRelStructure
from netex.models.general_version_frame_structure import CompositeFrame
from netex.models.general_version_frame_structure import FramesRelStructure
from netex.models.holiday_type_enumeration import HolidayTypeEnumeration
from netex.models.journey_pattern_refs_rel_structure import JourneyPatternRefsRelStructure
from netex.models.journey_pattern_run_time import JourneyPatternRunTime
from netex.models.journey_pattern_run_times_rel_structure import JourneyPatternRunTimesRelStructure
from netex.models.journey_pattern_view import JourneyPatternView
from netex.models.journey_patterns_in_frame_rel_structure import JourneyPatternsInFrameRelStructure
from netex.models.journeys_in_frame_rel_structure import JourneysInFrameRelStructure
from netex.models.line import Line
from netex.models.line_ref import LineRef
from netex.models.lines_in_frame_rel_structure import LinesInFrameRelStructure
from netex.models.location_structure_2 import LocationStructure2
from netex.models.modification_enumeration import ModificationEnumeration
from netex.models.multilingual_string import MultilingualString
from netex.models.network_frame_topic_structure import NetworkFrameTopicStructure
from netex.models.notice import Notice
from netex.models.notice_assignment_view import NoticeAssignmentView
from netex.models.notice_assignments_rel_structure import NoticeAssignmentsRelStructure
from netex.models.notice_ref import NoticeRef
from netex.models.notices_in_frame_rel_structure import NoticesInFrameRelStructure
from netex.models.participant_ref import ParticipantRef
from netex.models.passenger_stop_assignment import PassengerStopAssignment
from netex.models.passenger_stop_assignment_ref import PassengerStopAssignmentRef
from netex.models.points_in_journey_pattern_rel_structure import PointsInJourneyPatternRelStructure
from netex.models.pos import Pos
from netex.models.properties_of_day_rel_structure import PropertiesOfDayRelStructure
from netex.models.property_of_day import PropertyOfDay
from netex.models.public_code_structure import PublicCodeStructure
from netex.models.publication_delivery import PublicationDelivery
from netex.models.publication_request_structure import PublicationRequestStructure
from netex.models.quay import Quay
from netex.models.quay_assignment_view import QuayAssignmentView
from netex.models.quay_ref import QuayRef
from netex.models.quay_ref_structure import QuayRefStructure
from netex.models.quay_type_enumeration import QuayTypeEnumeration
from netex.models.quays_rel_structure import QuaysRelStructure
from netex.models.responsibility_set_ref_structure import ResponsibilitySetRefStructure
from netex.models.road_address import RoadAddress
from netex.models.route import Route
from netex.models.route_ref import RouteRef
from netex.models.routes_in_frame_rel_structure import RoutesInFrameRelStructure
from netex.models.scheduled_stop_point import ScheduledStopPoint
from netex.models.scheduled_stop_point_ref import ScheduledStopPointRef
from netex.models.scheduled_stop_point_ref_structure import ScheduledStopPointRefStructure
from netex.models.scheduled_stop_points_in_frame_rel_structure import ScheduledStopPointsInFrameRelStructure
from netex.models.service_calendar import ServiceCalendar
from netex.models.service_calendar_frame import ServiceCalendarFrame
from netex.models.service_frame import ServiceFrame
from netex.models.service_journey import ServiceJourney
from netex.models.service_journey_pattern import ServiceJourneyPattern
from netex.models.service_journey_pattern_ref import ServiceJourneyPatternRef
from netex.models.service_link import ServiceLink
from netex.models.service_link_in_journey_pattern import ServiceLinkInJourneyPattern
from netex.models.service_link_ref import ServiceLinkRef
from netex.models.service_links_in_frame_rel_structure import ServiceLinksInFrameRelStructure
from netex.models.service_links_in_journey_pattern_rel_structure import ServiceLinksInJourneyPatternRelStructure
from netex.models.service_pattern import ServicePattern
from netex.models.service_pattern_ref import ServicePatternRef
from netex.models.service_patterns_in_frame_rel_structure import ServicePatternsInFrameRelStructure
from netex.models.simple_point_version_structure import SimplePointVersionStructure
from netex.models.site_frame import SiteFrame
from netex.models.stop_assignments_in_frame_rel_structure import StopAssignmentsInFrameRelStructure
from netex.models.stop_place import StopPlace
from netex.models.stop_place_ref import StopPlaceRef
from netex.models.stop_places_in_frame_rel_structure import StopPlacesInFrameRelStructure
from netex.models.stop_point_in_journey_pattern import StopPointInJourneyPattern
from netex.models.stop_points_in_journey_pattern_rel_structure import StopPointsInJourneyPatternRelStructure
from netex.models.stop_type_enumeration import StopTypeEnumeration
from netex.models.time_demand_type import TimeDemandType
from netex.models.time_demand_type_ref import TimeDemandTypeRef
from netex.models.time_demand_type_ref_structure import TimeDemandTypeRefStructure
from netex.models.time_demand_types_in_frame_rel_structure import TimeDemandTypesInFrameRelStructure
from netex.models.timetable_frame import TimetableFrame
from netex.models.timetable_frame_ref import TimetableFrameRef
from netex.models.timing_link_ref import TimingLinkRef
from netex.models.timing_point_status_enumeration import TimingPointStatusEnumeration
from netex.models.topic_temporal_scope_group_selection_validity_conditions import TopicTemporalScopeGroupSelectionValidityConditions
from netex.models.version_frame_defaults_structure import VersionFrameDefaultsStructure
from xsdata.models.datatype import XmlDate
from xsdata.models.datatype import XmlDateTime
from xsdata.models.datatype import XmlDuration
from xsdata.models.datatype import XmlTime


obj = PublicationDelivery(
    publication_timestamp=XmlDateTime(2010, 12, 17, 9, 30, 47, 0, 0),
    participant_ref=ParticipantRef(
        value='SYS001'
    ),
    publication_request=PublicationRequestStructure(
        request_timestamp=XmlDateTime(2010, 12, 17, 9, 30, 47, 0, 0),
        participant_ref=ParticipantRef(
            value='SYS002'
        ),
        topics=PublicationRequestStructure.Topics(
            network_frame_topic=[
                NetworkFrameTopicStructure(
                    choice=TopicTemporalScopeGroupSelectionValidityConditions(
                        validity_condition_dummy=[
                            AvailabilityCondition(
                                id='hde:CAL_02',
                                version='any',
                                from_date=XmlDateTime(2010, 11, 1, 0, 0, 0, 0, 0)
                            ),
                        ]
                    ),
                    choice_1=[
                        TimetableFrameRef(
                            value='REQUEST',
                            ref='hde:TimetableFrameTIM_23_O'
                        ),
                    ]
                ),
            ]
        )
    ),
    publication_refresh_interval=XmlDuration("P1M"),
    description=MultilingualString(
        content=[
            'Example  of simple timetable frame with two journeys and service calendar',
        ]
    ),
    data_objects=DataObjectsRelStructure(
        choice=[
            CompositeFrame(
                id='hde:CAL_02',
                version='1',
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
                        Codespace(
                            id='dth',
                            xmlns='dth',
                            xmlns_url='http://www.dothebyshall.edu/timetable',
                            description=MultilingualString(
                                content=[
                                    'Timetable     data',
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
                            id='mybus:svf_12',
                            version='1',
                            name=MultilingualString(
                                content=[
                                    'Stops for Winter timetable for route 24 ',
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
                                                'Line 24 Alpha to Charley Green',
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
                                                'Line 24 Alpha to Charley Green',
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
                                        )
                                    ),
                                ]
                            ),
                            destination_displays=DestinationDisplaysInFrameRelStructure(
                                destination_display=[
                                    DestinationDisplay(
                                        id='mybus:DST_Charley',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Charley Green',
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
                                            value='EANDC'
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
                                                'Bravo Arch',
                                            ]
                                        ),
                                        location=LocationStructure2(
                                            longitude=Decimal('53.2000'),
                                            latitude=Decimal('0.2000')
                                        ),
                                        timing_point_status=TimingPointStatusEnumeration.TIMING_POINT,
                                        short_name=MultilingualString(
                                            content=[
                                                'Bravo Arch',
                                            ]
                                        ),
                                        public_code=PublicCodeStructure(
                                            value='BRAVO'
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
                                                'Charley Green',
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
                                                'Alpha & Castle to Bravo Arch',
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
                                                'Bravo Arch to Charley Green',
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
                                                    for_alighting=False
                                                ),
                                                StopPointInJourneyPattern(
                                                    id='hde:spijp_24o_02',
                                                    version='any',
                                                    order=2,
                                                    scheduled_stop_point_ref=ScheduledStopPointRef(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:SSP_002'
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
                                                    for_boarding=False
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
                            stop_assignments=StopAssignmentsInFrameRelStructure(
                                stop_assignment_or_passenger_boarding_position_assignment_dummy=[
                                    PassengerStopAssignment(
                                        id='hde:psa_SSP_001_to_SP57001A_Q4',
                                        version='any',
                                        description=MultilingualString(
                                            lang='en',
                                            content=[
                                                'Assigns   Alpha to physical stop -   quay  4',
                                            ]
                                        ),
                                        order=1,
                                        boarding_use=True,
                                        alighting_use=True,
                                        fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point=ScheduledStopPointRef(
                                            value='',
                                            version='any',
                                            ref='mybus:SSP_001'
                                        ),
                                        taxi_rank_ref_or_stop_place_ref_or_stop_place=StopPlaceRef(
                                            value='',
                                            version='any',
                                            ref='mybus:SP57001A'
                                        ),
                                        taxi_stand_ref_or_quay_ref_or_quay=QuayRef(
                                            value='',
                                            version='any',
                                            ref='mybus:Q_SP57001A_4'
                                        )
                                    ),
                                    PassengerStopAssignment(
                                        id='hde:psa_SSP_002_to_SP57002B_Q1a',
                                        version='any',
                                        description=MultilingualString(
                                            lang='en',
                                            content=[
                                                'Assigns Arrivals  at Bravo to Eastbound Quay',
                                            ]
                                        ),
                                        order=1,
                                        boarding_use=False,
                                        alighting_use=True,
                                        fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point=ScheduledStopPointRef(
                                            value='',
                                            version='any',
                                            ref='mybus:SSP_002'
                                        ),
                                        taxi_rank_ref_or_stop_place_ref_or_stop_place=StopPlaceRef(
                                            value='',
                                            version='any',
                                            ref='mybus:SP57002B'
                                        ),
                                        taxi_stand_ref_or_quay_ref_or_quay=QuayRef(
                                            value='',
                                            version='any',
                                            ref='mybus:Q_SP57002B_1a'
                                        )
                                    ),
                                    PassengerStopAssignment(
                                        id='hde:psa_SSP_002_to_SP57002B_Q1b',
                                        version='any',
                                        description=MultilingualString(
                                            lang='en',
                                            content=[
                                                'Assigns Departures at Bravo to Eastbound Quay',
                                            ]
                                        ),
                                        order=2,
                                        boarding_use=True,
                                        alighting_use=False,
                                        fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point=ScheduledStopPointRef(
                                            value='',
                                            version='any',
                                            ref='mybus:SSP_002'
                                        ),
                                        taxi_rank_ref_or_stop_place_ref_or_stop_place=StopPlaceRef(
                                            value='',
                                            version='any',
                                            ref='mybus:SP57002B'
                                        ),
                                        taxi_stand_ref_or_quay_ref_or_quay=QuayRef(
                                            value='',
                                            version='any',
                                            ref='mybus:Q_SP57002B_1b'
                                        )
                                    ),
                                    PassengerStopAssignment(
                                        id='hde:psa_SSP_077_to_SP57003C',
                                        version='any',
                                        description=MultilingualString(
                                            lang='en',
                                            content=[
                                                'Assigns   to  Charley - no quay specified ',
                                            ]
                                        ),
                                        order=1,
                                        boarding_use=True,
                                        alighting_use=True,
                                        fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point=ScheduledStopPointRef(
                                            value='',
                                            version='any',
                                            ref='mybus:SSP_077'
                                        ),
                                        taxi_rank_ref_or_stop_place_ref_or_stop_place=StopPlaceRef(
                                            value='',
                                            version='any',
                                            ref='mybus:SP57003C'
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
                                                'Alpha to Charley  ',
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
                                                        ref='mybus:td_01'
                                                    ),
                                                    timing_link_ref=TimingLinkRef(
                                                        value='',
                                                        ref='none'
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
                                                StopPointInJourneyPattern(
                                                    id='hde:pijp_24o_02',
                                                    version='any',
                                                    order=5,
                                                    scheduled_stop_point_ref=ScheduledStopPointRef(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:SSP_002'
                                                    )
                                                ),
                                                StopPointInJourneyPattern(
                                                    id='hde:pijp_24o_03',
                                                    version='any',
                                                    order=10,
                                                    scheduled_stop_point_ref=ScheduledStopPointRef(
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
                            time_demand_types=TimeDemandTypesInFrameRelStructure(
                                time_demand_type=[
                                    TimeDemandType(
                                        id='mybus:td_01',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Normal Day',
                                            ]
                                        )
                                    ),
                                ]
                            )
                        ),
                        TimetableFrame(
                            id='hde:TIM_23_O',
                            validity_conditions_or_valid_between=[
                                ValidityConditionsRelStructure(
                                    choice=[
                                        AvailabilityCondition(
                                            id='hde:Cnd001',
                                            version='any',
                                            description=MultilingualString(
                                                content=[
                                                    'Sept  to March',
                                                ]
                                            ),
                                            from_date=XmlDateTime(2010, 11, 1, 0, 0, 0, 0, 0),
                                            to_date=XmlDateTime(2011, 3, 31, 0, 0, 0, 0, 0),
                                            day_types=DayTypesRelStructure(
                                                day_type_ref_or_day_type_dummy=[
                                                    DayTypeRef(
                                                        value='',
                                                        version='any',
                                                        ref='hde:DT_01-MF-NH'
                                                    ),
                                                    DayTypeRef(
                                                        value='',
                                                        version='any',
                                                        ref='hde:DT_03-WE-NH'
                                                    ),
                                                ]
                                            )
                                        ),
                                    ]
                                ),
                            ],
                            version='1',
                            name=MultilingualString(
                                content=[
                                    'Winter timetable for route 23 outbound',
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
                                        departure_time=XmlTime(14, 20, 0, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    version='any',
                                                    ref='hde:DT_01-MF-NH'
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
                                            ref='mybus:td_01'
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
                                                    arrival=ArrivalStructure(
                                                        for_alighting=False,
                                                        choice=QuayAssignmentView(
                                                            vehicle_journey_stop_assignment_ref_or_passenger_stop_assignment_ref=PassengerStopAssignmentRef(
                                                                value='',
                                                                version='any',
                                                                ref='hde:psa_SSP_001_to_SP57001A_Q4',
                                                                order=1
                                                            ),
                                                            stop_place_ref=StopPlaceRef(
                                                                value='',
                                                                version='any',
                                                                ref='mybus:SP57001A'
                                                            ),
                                                            quay_ref=QuayRefStructure(
                                                                value='',
                                                                version='any',
                                                                ref='mybus:Q_SP57001A_4'
                                                            ),
                                                            quay_name=MultilingualString(
                                                                content=[
                                                                    'Alpha Platform 4',
                                                                ]
                                                            ),
                                                            label='Quay 4'
                                                        )
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(14, 20, 0, 0, 0)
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
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(14, 30, 0, 0, 0),
                                                        choice=QuayAssignmentView(
                                                            vehicle_journey_stop_assignment_ref_or_passenger_stop_assignment_ref=PassengerStopAssignmentRef(
                                                                value='',
                                                                version='any',
                                                                ref='hde:psa_SSP_002_to_SP57002B_Q1a',
                                                                order=1
                                                            ),
                                                            stop_place_ref=StopPlaceRef(
                                                                value='',
                                                                version='any',
                                                                ref='mybus:SP57002B'
                                                            ),
                                                            quay_ref=QuayRefStructure(
                                                                value='',
                                                                version='any',
                                                                ref='mybus:Q_SP57002B_1a'
                                                            ),
                                                            label='Bravo 1A'
                                                        )
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(14, 32, 0, 0, 0),
                                                        wait_time=XmlDuration("PT2M"),
                                                        choice=QuayAssignmentView(
                                                            vehicle_journey_stop_assignment_ref_or_passenger_stop_assignment_ref=PassengerStopAssignmentRef(
                                                                value='',
                                                                version='any',
                                                                ref='hde:psa_SSP_002_to_SP57002B_Q1b',
                                                                order=2
                                                            ),
                                                            stop_place_ref=StopPlaceRef(
                                                                value='',
                                                                version='any',
                                                                ref='mybus:SP57002B'
                                                            ),
                                                            quay_ref=QuayRefStructure(
                                                                value='',
                                                                version='any',
                                                                ref='mybus:Q_SP57002B_1b'
                                                            ),
                                                            label='Bravo 1B'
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
                                                        for_boarding=False,
                                                        choice=QuayAssignmentView(
                                                            vehicle_journey_stop_assignment_ref_or_passenger_stop_assignment_ref=PassengerStopAssignmentRef(
                                                                value='',
                                                                version='any',
                                                                ref='hde:psa_SSP_077_to_SP57003C',
                                                                order=1
                                                            ),
                                                            stop_place_ref=StopPlaceRef(
                                                                value='',
                                                                version='any',
                                                                ref='mybus:SP57003C'
                                                            ),
                                                            label='C1'
                                                        )
                                                    ),
                                                    order=3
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
                                                    ref='hde:DT_01-MF-NH'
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
                                            ref='mybus:td_01'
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
                                                    arrival=ArrivalStructure(
                                                        for_alighting=False
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(15, 20, 0, 0, 0),
                                                        choice=PassengerStopAssignmentRef(
                                                            value='',
                                                            version='any',
                                                            ref='hde:psa_SSP_001_to_SP57001A_Q4',
                                                            order=1
                                                        )
                                                    ),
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
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(15, 30, 0, 0, 0),
                                                        choice=PassengerStopAssignmentRef(
                                                            value='',
                                                            version='any',
                                                            ref='hde:psa_SSP_002_to_SP57002B_Q1a',
                                                            order=1
                                                        ),
                                                        notice_assignments=NoticeAssignmentsRelStructure(
                                                            sales_notice_assignment_or_notice_assignment_or_notice_assignment_view=[
                                                                NoticeAssignmentView(
                                                                    id='hde:sj_24o_02_002_01',
                                                                    notice_ref=NoticeRef(
                                                                        value='',
                                                                        version='any',
                                                                        ref='hde:sj_24o_02'
                                                                    ),
                                                                    text=MultilingualString(
                                                                        content=[
                                                                            'Can connect to LINE 4',
                                                                        ]
                                                                    ),
                                                                    order=1
                                                                ),
                                                            ]
                                                        )
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(15, 32, 0, 0, 0),
                                                        wait_time=XmlDuration("PT2M"),
                                                        choice=PassengerStopAssignmentRef(
                                                            value='',
                                                            version='any',
                                                            ref='hde:psa_SSP_002_to_SP57002B_Q1b',
                                                            order=2
                                                        )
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
                                                        time=XmlTime(16, 10, 0, 0, 0),
                                                        choice=PassengerStopAssignmentRef(
                                                            value='',
                                                            version='any',
                                                            ref='hde:psa_SSP_077_to_SP57003C',
                                                            order=1
                                                        )
                                                    ),
                                                    departure=DepartureStructure(
                                                        for_boarding=False
                                                    ),
                                                    order=3
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            notices=NoticesInFrameRelStructure(
                                notice=[
                                    Notice(
                                        id='hde:sj_24o_02',
                                        version='any',
                                        text=MultilingualString(
                                            content=[
                                                'foot note text',
                                            ]
                                        ),
                                        can_be_advertised=True,
                                        variants=DeliveryVariantsRelStructure(
                                            delivery_variant=[
                                                DeliveryVariant(
                                                    id='hde:sj_24o_02_01',
                                                    version='any',
                                                    delivery_variant_media_type=DeliveryVariantTypeEnumeration.TEXT_TO_SPEECH,
                                                    variant_text=MultilingualString(
                                                        content=[
                                                            'mobile foot note text',
                                                        ]
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            )
                        ),
                        SiteFrame(
                            id='mybus:infraf002',
                            created=XmlDateTime(2010, 5, 17, 9, 30, 47, 0, 0),
                            changed=XmlDateTime(2010, 5, 22, 10, 30, 51, 0, 0),
                            modification=ModificationEnumeration.REVISE,
                            version='024',
                            derived_from_version_ref_attribute='0023',
                            frame_defaults=VersionFrameDefaultsStructure(
                                default_responsibility_set_ref=ResponsibilitySetRefStructure(
                                    value='EXTERNAL',
                                    ref='mybus:RS_10'
                                )
                            ),
                            stop_places=StopPlacesInFrameRelStructure(
                                stop_place=[
                                    StopPlace(
                                        id='mybus:SP57001A',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Alpha and Castle',
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            content=[
                                                'Alpha ',
                                            ]
                                        ),
                                        centroid=SimplePointVersionStructure(
                                            location=LocationStructure2(
                                                pos=Pos(
                                                    value=[
                                                        524811.0,
                                                        170666.0,
                                                    ],
                                                    srs_name='UKOS'
                                                )
                                            )
                                        ),
                                        transport_mode=AllPublicTransportModesEnumeration.BUS,
                                        stop_place_type=StopTypeEnumeration.ONSTREET_BUS,
                                        quays=QuaysRelStructure(
                                            taxi_stand_ref_or_quay_ref_or_quay=[
                                                Quay(
                                                    id='mybus:Q_SP57001A_4',
                                                    created=XmlDateTime(2010, 4, 17, 9, 30, 47, 0, 0),
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Alpha Quay 4  ',
                                                        ]
                                                    ),
                                                    description=MultilingualString(
                                                        content=[
                                                            'Stop A is terminus serves both directions',
                                                        ]
                                                    ),
                                                    centroid=SimplePointVersionStructure(
                                                        location=LocationStructure2(
                                                            longitude=Decimal('-0.2071397147'),
                                                            latitude=Decimal('51.4217482061')
                                                        )
                                                    ),
                                                    covered=CoveredEnumeration.INDOORS,
                                                    label=MultilingualString(
                                                        content=[
                                                            'Quay 4',
                                                        ]
                                                    ),
                                                    public_code=PublicCodeStructure(
                                                        value='1-3454 '
                                                    ),
                                                    compass_octant=CompassBearing8Enumeration.S,
                                                    quay_type=QuayTypeEnumeration.BUS_STOP
                                                ),
                                            ]
                                        )
                                    ),
                                    StopPlace(
                                        id='mybus:SP57002B',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Bravo Road (SW19)',
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            content=[
                                                'Bravo',
                                            ]
                                        ),
                                        centroid=SimplePointVersionStructure(
                                            location=LocationStructure2(
                                                pos=Pos(
                                                    value=[
                                                        524811.0,
                                                        170666.0,
                                                    ],
                                                    srs_name='UKOS'
                                                )
                                            )
                                        ),
                                        road_address=RoadAddress(
                                            id='mybus:RAd_SP57002B_01',
                                            version='any',
                                            road_name=MultilingualString(
                                                content=[
                                                    'Bravo Road',
                                                ]
                                            )
                                        ),
                                        stop_place_type=StopTypeEnumeration.ONSTREET_BUS,
                                        quays=QuaysRelStructure(
                                            taxi_stand_ref_or_quay_ref_or_quay=[
                                                Quay(
                                                    id='mybus:Q_SP57002B_1a',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Bravo  Eastbound  Arrivals(Quay 1)',
                                                        ]
                                                    ),
                                                    description=MultilingualString(
                                                        content=[
                                                            'Stop Ba  is paired with Stop Bb  ',
                                                        ]
                                                    ),
                                                    centroid=SimplePointVersionStructure(
                                                        location=LocationStructure2(
                                                            longitude=Decimal('-0.2071397147'),
                                                            latitude=Decimal('51.4217482061')
                                                        )
                                                    ),
                                                    covered=CoveredEnumeration.OUTDOORS,
                                                    label=MultilingualString(
                                                        content=[
                                                            'Bravo 1A',
                                                        ]
                                                    ),
                                                    public_code=PublicCodeStructure(
                                                        value='1-3456a '
                                                    ),
                                                    compass_octant=CompassBearing8Enumeration.S,
                                                    quay_type=QuayTypeEnumeration.BUS_STOP
                                                ),
                                                Quay(
                                                    id='mybus:Q_SP57002B_1b',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Bravo  Eastbound Departures (Quay 1b)',
                                                        ]
                                                    ),
                                                    description=MultilingualString(
                                                        content=[
                                                            'Stop Ba  is paired with Stop Bb  ',
                                                        ]
                                                    ),
                                                    centroid=SimplePointVersionStructure(
                                                        location=LocationStructure2(
                                                            longitude=Decimal('-0.2071397147'),
                                                            latitude=Decimal('51.4317482061')
                                                        )
                                                    ),
                                                    covered=CoveredEnumeration.OUTDOORS,
                                                    label=MultilingualString(
                                                        content=[
                                                            'Bravo 1B',
                                                        ]
                                                    ),
                                                    public_code=PublicCodeStructure(
                                                        value='1-3456b '
                                                    ),
                                                    compass_octant=CompassBearing8Enumeration.S,
                                                    quay_type=QuayTypeEnumeration.BUS_STOP
                                                ),
                                                Quay(
                                                    id='mybus:Q_SP57002B_2',
                                                    created=XmlDateTime(2010, 4, 17, 9, 30, 47, 0, 0),
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Bravo  Westbound (Quay 2)',
                                                        ]
                                                    ),
                                                    description=MultilingualString(
                                                        content=[
                                                            'Stop Ba  is paired with Stop Bb  ',
                                                        ]
                                                    ),
                                                    centroid=SimplePointVersionStructure(
                                                        location=LocationStructure2(
                                                            longitude=Decimal('-0.2071397147'),
                                                            latitude=Decimal('51.4217482061')
                                                        )
                                                    ),
                                                    covered=CoveredEnumeration.OUTDOORS,
                                                    label=MultilingualString(
                                                        content=[
                                                            'Stop Bb',
                                                        ]
                                                    ),
                                                    public_code=PublicCodeStructure(
                                                        value='1-3457 '
                                                    ),
                                                    compass_octant=CompassBearing8Enumeration.N,
                                                    quay_type=QuayTypeEnumeration.BUS_STOP
                                                ),
                                            ]
                                        )
                                    ),
                                    StopPlace(
                                        id='mybus:SP57003C',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Charley Crescent',
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            content=[
                                                'Charley C',
                                            ]
                                        ),
                                        centroid=SimplePointVersionStructure(
                                            location=LocationStructure2(
                                                pos=Pos(
                                                    value=[
                                                        524811.0,
                                                        170666.0,
                                                    ],
                                                    srs_name='UKOS'
                                                )
                                            )
                                        ),
                                        road_address=RoadAddress(
                                            id='mybus:RAd_SP57003C_01',
                                            version='any',
                                            road_name=MultilingualString(
                                                content=[
                                                    'Foo Road',
                                                ]
                                            )
                                        ),
                                        transport_mode=AllPublicTransportModesEnumeration.BUS,
                                        stop_place_type=StopTypeEnumeration.ONSTREET_BUS,
                                        quays=QuaysRelStructure(
                                            taxi_stand_ref_or_quay_ref_or_quay=[
                                                Quay(
                                                    id='mybus:Q_SP57003C_1',
                                                    created=XmlDateTime(2010, 4, 17, 9, 30, 47, 0, 0),
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Charley  Eaestbound (Quay 1)',
                                                        ]
                                                    ),
                                                    description=MultilingualString(
                                                        content=[
                                                            'StopCa  is paired with Stop Cb  ',
                                                        ]
                                                    ),
                                                    centroid=SimplePointVersionStructure(
                                                        location=LocationStructure2(
                                                            longitude=Decimal('-0.2071397147'),
                                                            latitude=Decimal('51.4217482061')
                                                        )
                                                    ),
                                                    covered=CoveredEnumeration.OUTDOORS,
                                                    label=MultilingualString(
                                                        content=[
                                                            ' Ca',
                                                        ]
                                                    ),
                                                    public_code=PublicCodeStructure(
                                                        value='1-3454 '
                                                    ),
                                                    compass_octant=CompassBearing8Enumeration.NE,
                                                    quay_type=QuayTypeEnumeration.BUS_STOP
                                                ),
                                                Quay(
                                                    id='mybus:Q_SP57003C_2',
                                                    created=XmlDateTime(2010, 4, 17, 9, 30, 47, 0, 0),
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Charley  Westbound (Quay 2)',
                                                        ]
                                                    ),
                                                    description=MultilingualString(
                                                        content=[
                                                            'Stop Cb  is paired with Stop Ca ',
                                                        ]
                                                    ),
                                                    centroid=SimplePointVersionStructure(
                                                        location=LocationStructure2(
                                                            longitude=Decimal('-0.2071397147'),
                                                            latitude=Decimal('51.4217482061')
                                                        )
                                                    ),
                                                    covered=CoveredEnumeration.OUTDOORS,
                                                    label=MultilingualString(
                                                        content=[
                                                            '  C1',
                                                        ]
                                                    ),
                                                    public_code=PublicCodeStructure(
                                                        value='1-3454 '
                                                    ),
                                                    compass_octant=CompassBearing8Enumeration.SE,
                                                    quay_type=QuayTypeEnumeration.BUS_STOP
                                                ),
                                            ]
                                        )
                                    ),
                                    StopPlace(
                                        id='mybus:SP57004D',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Delta Avenue',
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            content=[
                                                'Delta',
                                            ]
                                        ),
                                        centroid=SimplePointVersionStructure(
                                            location=LocationStructure2(
                                                pos=Pos(
                                                    value=[
                                                        524811.0,
                                                        170666.0,
                                                    ],
                                                    srs_name='UKOS'
                                                )
                                            )
                                        ),
                                        road_address=RoadAddress(
                                            id='mybus:RAd_SP57004D_01',
                                            version='any',
                                            road_name=MultilingualString(
                                                content=[
                                                    'Bar Road',
                                                ]
                                            )
                                        ),
                                        transport_mode=AllPublicTransportModesEnumeration.BUS,
                                        stop_place_type=StopTypeEnumeration.ONSTREET_BUS,
                                        quays=QuaysRelStructure(
                                            taxi_stand_ref_or_quay_ref_or_quay=[
                                                Quay(
                                                    id='mybus:Q_SP57004D_1',
                                                    created=XmlDateTime(2010, 4, 17, 9, 30, 47, 0, 0),
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Delta  Eastbound (Quay 1)',
                                                        ]
                                                    ),
                                                    centroid=SimplePointVersionStructure(
                                                        location=LocationStructure2(
                                                            longitude=Decimal('-0.2071397147'),
                                                            latitude=Decimal('51.4217482061')
                                                        )
                                                    ),
                                                    covered=CoveredEnumeration.OUTDOORS,
                                                    label=MultilingualString(
                                                        content=[
                                                            'Stop D',
                                                        ]
                                                    ),
                                                    public_code=PublicCodeStructure(
                                                        value='1-3455 '
                                                    ),
                                                    compass_octant=CompassBearing8Enumeration.W,
                                                    quay_type=QuayTypeEnumeration.BUS_STOP
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            )
                        ),
                        ServiceCalendarFrame(
                            id='hde:CAL_02',
                            version='any',
                            name=MultilingualString(
                                content=[
                                    'Service Calendar Nov 2010 ALTERNATE MORE COMPACT Coding  ',
                                ]
                            ),
                            service_calendar=ServiceCalendar(
                                id='hde:CAL_02',
                                version='any',
                                from_date=XmlDate(2010, 11, 1),
                                to_date=XmlDate(2010, 11, 14)
                            ),
                            day_types=DayTypesInFrameRelStructure(
                                day_type_dummy=[
                                    DayType(
                                        id='hde:DT_01-MF-NH',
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
                                        id='hde:DT_02-AA-NH',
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
                                        id='hde:DT_03-WE-NH',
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
                                        id='hde:DT_04-AA-NH',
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
                                        choice=XmlDate(2010, 11, 1),
                                        day_type_ref=DayTypeRef(
                                            value='',
                                            version='any',
                                            ref='hde:DT_01-MF-NH'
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
                                            ref='hde:DT_01-MF-NH'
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
                                            ref='hde:DT_01-MF-NH'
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
                                            ref='hde:DT_01-MF-NH'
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
                                            ref='hde:DT_01-MF-NH'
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
                                            ref='hde:DT_03-WE-NH'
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
                                            ref='hde:DT_03-WE-NH'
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
                                            ref='hde:DT_01-MF-NH'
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
                                            ref='hde:DT_01-MF-NH'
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
                                            ref='hde:DT_01-MF-NH'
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
                                            ref='hde:DT_01-MF-NH'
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
                                            ref='hde:DT_01-MF-NH'
                                        )
                                    ),
                                    DayTypeAssignment(
                                        id='hde:DayAsgn_2010-11-113',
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
                                            ref='hde:DT_03-WE-NH'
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
                                            ref='hde:DT_03-WE-NH'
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
