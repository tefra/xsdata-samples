from netex.models.all_public_transport_modes_enumeration import AllPublicTransportModesEnumeration
from netex.models.authority import Authority
from netex.models.codespace import Codespace
from netex.models.codespace_ref_structure import CodespaceRefStructure
from netex.models.codespaces_rel_structure import CodespacesRelStructure
from netex.models.contact_structure import ContactStructure
from netex.models.data_objects_rel_structure import DataObjectsRelStructure
from netex.models.day_of_week_enumeration import DayOfWeekEnumeration
from netex.models.day_type_ref import DayTypeRef
from netex.models.day_type_refs_rel_structure import DayTypeRefsRelStructure
from netex.models.destination_display import DestinationDisplay
from netex.models.destination_display_ref import DestinationDisplayRef
from netex.models.destination_displays_in_frame_rel_structure import DestinationDisplaysInFrameRelStructure
from netex.models.direction import Direction
from netex.models.direction_ref import DirectionRef
from netex.models.direction_type import DirectionType
from netex.models.direction_type_enumeration import DirectionTypeEnumeration
from netex.models.directions_in_frame_rel_structure import DirectionsInFrameRelStructure
from netex.models.entity_in_version_structure import DayType
from netex.models.entity_in_version_structure import DayTypesRelStructure
from netex.models.entity_in_version_structure import TimebandVersionedChildStructure
from netex.models.entity_in_version_structure import TimebandsRelStructure
from netex.models.entity_in_version_structure import ValidBetween
from netex.models.entity_in_version_structure import ValidityConditionsRelStructure
from netex.models.frequency_groups_rel_structure import FrequencyGroupsRelStructure
from netex.models.general_version_frame_structure import CompositeFrame
from netex.models.general_version_frame_structure import FramesRelStructure
from netex.models.info_link import InfoLink
from netex.models.info_links_rel_structure import InfoLinksRelStructure
from netex.models.journey_frequency_group_version_structure import JourneyFrequencyGroupVersionStructure
from netex.models.journey_pattern_ref import JourneyPatternRef
from netex.models.journey_patterns_in_frame_rel_structure import JourneyPatternsInFrameRelStructure
from netex.models.journeys_in_frame_rel_structure import JourneysInFrameRelStructure
from netex.models.line import Line
from netex.models.line_ref import LineRef
from netex.models.lines_in_frame_rel_structure import LinesInFrameRelStructure
from netex.models.locale_structure import LocaleStructure
from netex.models.multilingual_string import MultilingualString
from netex.models.network import Network
from netex.models.notice import Notice
from netex.models.notice_assignment import NoticeAssignment
from netex.models.notice_assignments_in_frame_rel_structure import NoticeAssignmentsInFrameRelStructure
from netex.models.notice_ref import NoticeRef
from netex.models.notices_in_frame_rel_structure import NoticesInFrameRelStructure
from netex.models.operator import Operator
from netex.models.operator_ref import OperatorRef
from netex.models.organisation_type_enumeration import OrganisationTypeEnumeration
from netex.models.organisations_in_frame_rel_structure import OrganisationsInFrameRelStructure
from netex.models.participant_ref import ParticipantRef
from netex.models.passenger_stop_assignment import PassengerStopAssignment
from netex.models.point_on_route import PointOnRoute
from netex.models.point_projection import PointProjection
from netex.models.point_ref_structure import PointRefStructure
from netex.models.points_in_journey_pattern_rel_structure import PointsInJourneyPatternRelStructure
from netex.models.points_on_route_rel_structure import PointsOnRouteRelStructure
from netex.models.presentation_structure import PresentationStructure
from netex.models.projections_rel_structure import ProjectionsRelStructure
from netex.models.properties_of_day_rel_structure import PropertiesOfDayRelStructure
from netex.models.property_of_day import PropertyOfDay
from netex.models.public_code_structure import PublicCodeStructure
from netex.models.publication_delivery import PublicationDelivery
from netex.models.quay import Quay
from netex.models.quay_ref import QuayRef
from netex.models.quays_rel_structure import QuaysRelStructure
from netex.models.resource_frame import ResourceFrame
from netex.models.rhythmical_journey_group import RhythmicalJourneyGroup
from netex.models.route import Route
from netex.models.route_point import RoutePoint
from netex.models.route_point_ref import RoutePointRef
from netex.models.route_points_in_frame_rel_structure import RoutePointsInFrameRelStructure
from netex.models.route_ref import RouteRef
from netex.models.route_refs_rel_structure import RouteRefsRelStructure
from netex.models.routes_in_frame_rel_structure import RoutesInFrameRelStructure
from netex.models.scheduled_stop_point import ScheduledStopPoint
from netex.models.scheduled_stop_point_ref import ScheduledStopPointRef
from netex.models.scheduled_stop_points_in_frame_rel_structure import ScheduledStopPointsInFrameRelStructure
from netex.models.sections_in_sequence_rel_structure import JourneyPattern
from netex.models.service_calendar import ServiceCalendar
from netex.models.service_calendar_frame import ServiceCalendarFrame
from netex.models.service_frame import ServiceFrame
from netex.models.site_frame import SiteFrame
from netex.models.stop_assignments_in_frame_rel_structure import StopAssignmentsInFrameRelStructure
from netex.models.stop_place import StopPlace
from netex.models.stop_place_ref import StopPlaceRef
from netex.models.stop_places_in_frame_rel_structure import StopPlacesInFrameRelStructure
from netex.models.stop_point_in_journey_pattern import StopPointInJourneyPattern
from netex.models.stop_point_in_journey_pattern_ref import StopPointInJourneyPatternRef
from netex.models.template_service_journey import TemplateServiceJourney
from netex.models.timeband_ref import TimebandRef
from netex.models.timeband_refs_rel_structure import TimebandRefsRelStructure
from netex.models.timetable_frame import TimetableFrame
from netex.models.timetabled_passing_time import TimetabledPassingTime
from netex.models.timetabled_passing_times_rel_structure import TimetabledPassingTimesRelStructure
from netex.models.type_of_info_link_enumeration import TypeOfInfoLinkEnumeration
from netex.models.version_frame_defaults_structure import VersionFrameDefaultsStructure
from netex.models.version_of_object_ref_structure import VersionOfObjectRefStructure
from xsdata.models.datatype import XmlDateTime
from xsdata.models.datatype import XmlTime


obj = PublicationDelivery(
    publication_timestamp=XmlDateTime(2016, 5, 20, 15, 3, 3, 0, 0),
    participant_ref=ParticipantRef(
        value='RUT'
    ),
    description=MultilingualString(
        content=[
            'Ruter linje 61A: Tveita Solfjellet',
        ]
    ),
    data_objects=DataObjectsRelStructure(
        choice=[
            CompositeFrame(
                id='RUT:Norway:CompositeFrame:0061',
                validity_conditions_or_valid_between=[
                    ValidBetween(

                    ),
                ],
                created=XmlDateTime(2015, 12, 13, 0, 0, 0, 0, 0),
                version='any',
                codespaces=CodespacesRelStructure(
                    codespace_ref_or_codespace=[
                        Codespace(
                            id='ruter',
                            xmlns='RUT',
                            xmlns_url='http://www.ruter.no/'
                        ),
                        Codespace(
                            id='nsr',
                            xmlns='NSR',
                            xmlns_url='http://www.rutebanken.no/nasjonltstoppestedregister'
                        ),
                    ]
                ),
                frame_defaults=VersionFrameDefaultsStructure(
                    default_codespace_ref=CodespaceRefStructure(
                        value='',
                        ref='ruter'
                    ),
                    default_locale=LocaleStructure(
                        time_zone='CET',
                        summer_time_zone='CEST',
                        default_language='no'
                    )
                ),
                frames=FramesRelStructure(
                    common_frame=[
                        ResourceFrame(
                            id='RUT:ResourceFrame:RF1',
                            version='any',
                            organisations=OrganisationsInFrameRelStructure(
                                organisation_dummy_or_transport_organisation_dummy=[
                                    Authority(
                                        id='RUT:Company:0',
                                        version='any',
                                        company_number='991609407',
                                        name=MultilingualString(
                                            content=[
                                                'Ruter#',
                                            ]
                                        ),
                                        legal_name=MultilingualString(
                                            content=[
                                                'RUTER AS',
                                            ]
                                        ),
                                        organisation_type=[
                                            OrganisationTypeEnumeration.AUTHORITY,
                                        ]
                                    ),
                                    Operator(
                                        id='RUT:Company:1',
                                        version='any',
                                        company_number='985615616',
                                        name=MultilingualString(
                                            content=[
                                                'Unibuss',
                                            ]
                                        ),
                                        legal_name=MultilingualString(
                                            content=[
                                                'UNIBUSS AS',
                                            ]
                                        ),
                                        contact_details=ContactStructure(
                                            phone='0047 177',
                                            url='http://www.ruter.no',
                                            further_details=MultilingualString(
                                                content=[
                                                    'Kontaktskjema på websider',
                                                ]
                                            )
                                        )
                                    ),
                                ]
                            )
                        ),
                        SiteFrame(
                            id='RUT:SiteFrame:SF01',
                            version='any',
                            stop_places=StopPlacesInFrameRelStructure(
                                stop_place=[
                                    StopPlace(
                                        id='NSR:StopPlace:03011537',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Larsbråten',
                                            ]
                                        ),
                                        quays=QuaysRelStructure(
                                            taxi_stand_ref_or_quay_ref_or_quay=[
                                                Quay(
                                                    id='NSR:Quay:0301153701',
                                                    version='any'
                                                ),
                                            ]
                                        )
                                    ),
                                    StopPlace(
                                        id='NSR:StopPlace:03011525',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Tveita bedriftsområde',
                                            ]
                                        ),
                                        quays=QuaysRelStructure(
                                            taxi_stand_ref_or_quay_ref_or_quay=[
                                                Quay(
                                                    id='NSR:Quay:0301152501',
                                                    version='any'
                                                ),
                                                Quay(
                                                    id='NSR:Quay:0301152502',
                                                    version='any'
                                                ),
                                            ]
                                        )
                                    ),
                                    StopPlace(
                                        id='NSR:StopPlace:03011536',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Solfjellet',
                                            ]
                                        ),
                                        quays=QuaysRelStructure(
                                            taxi_stand_ref_or_quay_ref_or_quay=[
                                                Quay(
                                                    id='NSR:Quay:0301153601',
                                                    version='any'
                                                ),
                                            ]
                                        )
                                    ),
                                    StopPlace(
                                        id='NSR:StopPlace:03011522',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Tveita',
                                            ]
                                        ),
                                        quays=QuaysRelStructure(
                                            taxi_stand_ref_or_quay_ref_or_quay=[
                                                Quay(
                                                    id='NSR:Quay:0301152202',
                                                    version='any'
                                                ),
                                            ]
                                        )
                                    ),
                                    StopPlace(
                                        id='NSR:StopPlace:03011521',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Tveita T',
                                            ]
                                        ),
                                        quays=QuaysRelStructure(
                                            taxi_stand_ref_or_quay_ref_or_quay=[
                                                Quay(
                                                    id='NSR:Quay:0301152101',
                                                    version='any'
                                                ),
                                                Quay(
                                                    id='NSR:Quay:0301152102',
                                                    version='any'
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            )
                        ),
                        ServiceFrame(
                            id='RUT:ServiceFrame:0061',
                            version='any',
                            network=Network(
                                id='RUT:GroupOfLine:RuterBuss',
                                changed=XmlDateTime(2015, 12, 13, 0, 0, 0, 0, 0),
                                version='any',
                                name=MultilingualString(
                                    content=[
                                        'Ruter#',
                                    ]
                                )
                            ),
                            directions=DirectionsInFrameRelStructure(
                                direction=[
                                    Direction(
                                        id='RUT:Route:0061101:Direction',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Rundtur',
                                            ]
                                        ),
                                        direction_type=DirectionType(
                                            value=DirectionTypeEnumeration.CLOCKWISE
                                        )
                                    ),
                                ]
                            ),
                            route_points=RoutePointsInFrameRelStructure(
                                route_point=[
                                    RoutePoint(
                                        id='RUT:RoutePoint:0061101A0A0061101001',
                                        version='any',
                                        projections=ProjectionsRelStructure(
                                            projection_ref_or_projection=[
                                                PointProjection(
                                                    id='RUT:PointProjection:0061101A0A0061101001',
                                                    version='any',
                                                    project_to_point_ref=PointRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='RUT:ScheduledStopPoint:0061101001'
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    RoutePoint(
                                        id='RUT:RoutePoint:0061101A2A0061101003',
                                        version='any',
                                        projections=ProjectionsRelStructure(
                                            projection_ref_or_projection=[
                                                PointProjection(
                                                    id='RUT:PointProjection:0061101A2A0061101003',
                                                    version='any',
                                                    project_to_point_ref=PointRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='RUT:ScheduledStopPoint:0061101003'
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    RoutePoint(
                                        id='RUT:RoutePoint:0061101A3A0061101004',
                                        version='any',
                                        projections=ProjectionsRelStructure(
                                            projection_ref_or_projection=[
                                                PointProjection(
                                                    id='RUT:PointProjection:0061101A3A0061101004',
                                                    version='any',
                                                    project_to_point_ref=PointRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='RUT:ScheduledStopPoint:0061101004'
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    RoutePoint(
                                        id='RUT:RoutePoint:0061101A6A0061101007',
                                        version='any',
                                        projections=ProjectionsRelStructure(
                                            projection_ref_or_projection=[
                                                PointProjection(
                                                    id='RUT:PointProjection:0061101A6A0061101007',
                                                    version='any',
                                                    project_to_point_ref=PointRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='RUT:ScheduledStopPoint:0061101007'
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            routes=RoutesInFrameRelStructure(
                                route_dummy=[
                                    Route(
                                        id='RUT:Route:0061101',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Tveita - Solfjellet - Larsbråten - Tveita',
                                            ]
                                        ),
                                        line_ref=LineRef(
                                            value='',
                                            ref='RUT:Line:0061'
                                        ),
                                        direction_ref=DirectionRef(
                                            value='',
                                            version='any',
                                            ref='RUT:Route:0061101:Direction'
                                        ),
                                        points_in_sequence=PointsOnRouteRelStructure(
                                            point_on_route=[
                                                PointOnRoute(
                                                    id='RUT:PointOnRoute:0061101001-0',
                                                    version='any',
                                                    order=1,
                                                    choice_1=RoutePointRef(
                                                        value='',
                                                        version='any',
                                                        ref='RUT:RoutePoint:0061101A0A0061101001'
                                                    )
                                                ),
                                                PointOnRoute(
                                                    id='RUT:PointOnRoute:0061101003-2',
                                                    version='any',
                                                    order=2,
                                                    choice_1=RoutePointRef(
                                                        value='',
                                                        version='any',
                                                        ref='RUT:RoutePoint:0061101A2A0061101003'
                                                    )
                                                ),
                                                PointOnRoute(
                                                    id='RUT:PointOnRoute:0061101004-3',
                                                    version='any',
                                                    order=3,
                                                    choice_1=RoutePointRef(
                                                        value='',
                                                        version='any',
                                                        ref='RUT:RoutePoint:0061101A3A0061101004'
                                                    )
                                                ),
                                                PointOnRoute(
                                                    id='RUT:PointOnRoute:0061101007-6',
                                                    version='any',
                                                    order=4,
                                                    choice_1=RoutePointRef(
                                                        value='',
                                                        version='any',
                                                        ref='RUT:RoutePoint:0061101A6A0061101007'
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            lines=LinesInFrameRelStructure(
                                line_dummy=[
                                    Line(
                                        id='RUT:Line:0061',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Tveita T',
                                            ]
                                        ),
                                        transport_mode=AllPublicTransportModesEnumeration.BUS,
                                        public_code=PublicCodeStructure(
                                            value='61A'
                                        ),
                                        operator_ref=OperatorRef(
                                            value='',
                                            ref='RUT:Company:1'
                                        ),
                                        routes=RouteRefsRelStructure(
                                            route_ref=[
                                                RouteRef(
                                                    value='',
                                                    version='any',
                                                    ref='RUT:Route:0061101'
                                                ),
                                            ]
                                        ),
                                        presentation=PresentationStructure(
                                            info_links=InfoLinksRelStructure(
                                                info_link=[
                                                    InfoLink(
                                                        value='http://test.com',
                                                        type_of_info_link=[
                                                            TypeOfInfoLinkEnumeration.RESOURCE,
                                                        ]
                                                    ),
                                                    InfoLink(
                                                        value='http://test.com',
                                                        type_of_info_link=[
                                                            TypeOfInfoLinkEnumeration.INFO,
                                                        ]
                                                    ),
                                                ]
                                            )
                                        )
                                    ),
                                ]
                            ),
                            destination_displays=DestinationDisplaysInFrameRelStructure(
                                destination_display=[
                                    DestinationDisplay(
                                        id='RUT:DestinationDisplay:DST_Solfjellet',
                                        version='any',
                                        front_text=MultilingualString(
                                            content=[
                                                'Solfjellet',
                                            ]
                                        )
                                    ),
                                    DestinationDisplay(
                                        id='RUT:DestinationDisplay:DST_TveitaT',
                                        version='any',
                                        front_text=MultilingualString(
                                            content=[
                                                'Tveita T',
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            scheduled_stop_points=ScheduledStopPointsInFrameRelStructure(
                                scheduled_stop_point=[
                                    ScheduledStopPoint(
                                        id='RUT:ScheduledStopPoint:0061101001',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Tveita T',
                                            ]
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='RUT:ScheduledStopPoint:0061101002',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Tveita bedriftsområde',
                                            ]
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='RUT:ScheduledStopPoint:0061101003',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Solfjellet',
                                            ]
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='RUT:ScheduledStopPoint:0061101004',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Larsbråten',
                                            ]
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='RUT:ScheduledStopPoint:0061101005',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Tveita bedriftsområde',
                                            ]
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='RUT:ScheduledStopPoint:0061101006',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Tveita',
                                            ]
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='RUT:ScheduledStopPoint:0061101007',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Tveita T',
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            stop_assignments=StopAssignmentsInFrameRelStructure(
                                stop_assignment_or_passenger_boarding_position_assignment_dummy=[
                                    PassengerStopAssignment(
                                        id='RUT:PassengerStopAssignment:0061101001',
                                        version='any',
                                        order=1,
                                        fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point=ScheduledStopPointRef(
                                            value='',
                                            version='any',
                                            ref='RUT:ScheduledStopPoint:0061101001'
                                        ),
                                        taxi_rank_ref_or_stop_place_ref_or_stop_place=StopPlaceRef(
                                            value='',
                                            version='any',
                                            ref='NSR:StopPlace:03011521'
                                        ),
                                        taxi_stand_ref_or_quay_ref_or_quay=QuayRef(
                                            value='',
                                            version='any',
                                            ref='NSR:Quay:0301152101'
                                        )
                                    ),
                                    PassengerStopAssignment(
                                        id='RUT:PassengerStopAssignment:0061101002',
                                        version='any',
                                        order=2,
                                        fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point=ScheduledStopPointRef(
                                            value='',
                                            version='any',
                                            ref='RUT:ScheduledStopPoint:0061101002'
                                        ),
                                        taxi_rank_ref_or_stop_place_ref_or_stop_place=StopPlaceRef(
                                            value='',
                                            version='any',
                                            ref='NSR:StopPlace:03011525'
                                        ),
                                        taxi_stand_ref_or_quay_ref_or_quay=QuayRef(
                                            value='',
                                            version='any',
                                            ref='NSR:Quay:0301152501'
                                        )
                                    ),
                                    PassengerStopAssignment(
                                        id='RUT:PassengerStopAssignment:0061101003',
                                        version='any',
                                        order=3,
                                        fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point=ScheduledStopPointRef(
                                            value='',
                                            version='any',
                                            ref='RUT:ScheduledStopPoint:0061101003'
                                        ),
                                        taxi_rank_ref_or_stop_place_ref_or_stop_place=StopPlaceRef(
                                            value='',
                                            version='any',
                                            ref='NSR:StopPlace:03011536'
                                        ),
                                        taxi_stand_ref_or_quay_ref_or_quay=QuayRef(
                                            value='',
                                            version='any',
                                            ref='NSR:Quay:0301153601'
                                        )
                                    ),
                                    PassengerStopAssignment(
                                        id='RUT:PassengerStopAssignment:0061101004',
                                        version='any',
                                        order=4,
                                        fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point=ScheduledStopPointRef(
                                            value='',
                                            version='any',
                                            ref='RUT:ScheduledStopPoint:0061101004'
                                        ),
                                        taxi_rank_ref_or_stop_place_ref_or_stop_place=StopPlaceRef(
                                            value='',
                                            version='any',
                                            ref='NSR:StopPlace:03011537'
                                        ),
                                        taxi_stand_ref_or_quay_ref_or_quay=QuayRef(
                                            value='',
                                            version='any',
                                            ref='NSR:Quay:0301153701'
                                        )
                                    ),
                                    PassengerStopAssignment(
                                        id='RUT:PassengerStopAssignment:0061101005',
                                        version='any',
                                        order=5,
                                        fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point=ScheduledStopPointRef(
                                            value='',
                                            version='any',
                                            ref='RUT:ScheduledStopPoint:0061101005'
                                        ),
                                        taxi_rank_ref_or_stop_place_ref_or_stop_place=StopPlaceRef(
                                            value='',
                                            version='any',
                                            ref='NSR:StopPlace:03011525'
                                        ),
                                        taxi_stand_ref_or_quay_ref_or_quay=QuayRef(
                                            value='',
                                            version='any',
                                            ref='NSR:Quay:0301152502'
                                        )
                                    ),
                                    PassengerStopAssignment(
                                        id='RUT:PassengerStopAssignment:0061101006',
                                        version='any',
                                        order=6,
                                        fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point=ScheduledStopPointRef(
                                            value='',
                                            version='any',
                                            ref='RUT:ScheduledStopPoint:0061101006'
                                        ),
                                        taxi_rank_ref_or_stop_place_ref_or_stop_place=StopPlaceRef(
                                            value='',
                                            version='any',
                                            ref='NSR:StopPlace:03011522'
                                        ),
                                        taxi_stand_ref_or_quay_ref_or_quay=QuayRef(
                                            value='',
                                            version='any',
                                            ref='NSR:Quay:0301152202'
                                        )
                                    ),
                                    PassengerStopAssignment(
                                        id='RUT:PassengerStopAssignment:0061101007',
                                        version='any',
                                        order=7,
                                        fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point=ScheduledStopPointRef(
                                            value='',
                                            version='any',
                                            ref='RUT:ScheduledStopPoint:0061101007'
                                        ),
                                        taxi_rank_ref_or_stop_place_ref_or_stop_place=StopPlaceRef(
                                            value='',
                                            version='any',
                                            ref='NSR:StopPlace:03011521'
                                        ),
                                        taxi_stand_ref_or_quay_ref_or_quay=QuayRef(
                                            value='',
                                            version='any',
                                            ref='NSR:Quay:0301152102'
                                        )
                                    ),
                                ]
                            ),
                            journey_patterns=JourneyPatternsInFrameRelStructure(
                                journey_pattern_dummy=[
                                    JourneyPattern(
                                        id='RUT:JourneyPattern:0061101',
                                        version='any',
                                        route_ref_or_route_view=RouteRef(
                                            value='',
                                            version='any',
                                            ref='RUT:Route:0061101'
                                        ),
                                        points_in_sequence=PointsInJourneyPatternRelStructure(
                                            point_in_journey_pattern_or_stop_point_in_journey_pattern_or_timing_point_in_journey_pattern=[
                                                StopPointInJourneyPattern(
                                                    id='RUT:StopPointInJourneyPattern:0061101001',
                                                    version='any',
                                                    order=1,
                                                    scheduled_stop_point_ref=ScheduledStopPointRef(
                                                        value='',
                                                        version='any',
                                                        ref='RUT:ScheduledStopPoint:0061101001'
                                                    ),
                                                    for_alighting=False,
                                                    destination_display_ref_or_destination_display_view=DestinationDisplayRef(
                                                        value='',
                                                        ref='RUT:DestinationDisplay:DST_Solfjellet'
                                                    )
                                                ),
                                                StopPointInJourneyPattern(
                                                    id='RUT:StopPointInJourneyPattern:0061101002',
                                                    version='any',
                                                    order=2,
                                                    scheduled_stop_point_ref=ScheduledStopPointRef(
                                                        value='',
                                                        version='any',
                                                        ref='RUT:ScheduledStopPoint:0061101002'
                                                    )
                                                ),
                                                StopPointInJourneyPattern(
                                                    id='RUT:StopPointInJourneyPattern:0061101003',
                                                    version='any',
                                                    order=3,
                                                    scheduled_stop_point_ref=ScheduledStopPointRef(
                                                        value='',
                                                        version='any',
                                                        ref='RUT:ScheduledStopPoint:0061101003'
                                                    ),
                                                    destination_display_ref_or_destination_display_view=DestinationDisplayRef(
                                                        value='',
                                                        ref='RUT:DestinationDisplay:DST_TveitaT'
                                                    )
                                                ),
                                                StopPointInJourneyPattern(
                                                    id='RUT:StopPointInJourneyPattern:0061101004',
                                                    version='any',
                                                    order=4,
                                                    scheduled_stop_point_ref=ScheduledStopPointRef(
                                                        value='',
                                                        version='any',
                                                        ref='RUT:ScheduledStopPoint:0061101004'
                                                    )
                                                ),
                                                StopPointInJourneyPattern(
                                                    id='RUT:StopPointInJourneyPattern:0061101005',
                                                    version='any',
                                                    order=5,
                                                    scheduled_stop_point_ref=ScheduledStopPointRef(
                                                        value='',
                                                        version='any',
                                                        ref='RUT:ScheduledStopPoint:0061101005'
                                                    )
                                                ),
                                                StopPointInJourneyPattern(
                                                    id='RUT:StopPointInJourneyPattern:0061101006',
                                                    version='any',
                                                    order=6,
                                                    scheduled_stop_point_ref=ScheduledStopPointRef(
                                                        value='',
                                                        version='any',
                                                        ref='RUT:ScheduledStopPoint:0061101006'
                                                    )
                                                ),
                                                StopPointInJourneyPattern(
                                                    id='RUT:StopPointInJourneyPattern:0061101007',
                                                    version='any',
                                                    order=7,
                                                    scheduled_stop_point_ref=ScheduledStopPointRef(
                                                        value='',
                                                        version='any',
                                                        ref='RUT:ScheduledStopPoint:0061101007'
                                                    ),
                                                    for_boarding=False
                                                ),
                                                StopPointInJourneyPattern(
                                                    id='RUT:StopPointInJourneyPattern:0061101008',
                                                    version='any',
                                                    order=8,
                                                    scheduled_stop_point_ref=ScheduledStopPointRef(
                                                        value='',
                                                        version='any',
                                                        ref='RUT:ScheduledStopPoint:0061101007'
                                                    ),
                                                    for_boarding=False
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            notices=NoticesInFrameRelStructure(
                                notice=[
                                    Notice(
                                        id='RUT:Notice:1',
                                        version='any',
                                        text=MultilingualString(
                                            content=[
                                                'I boligveiene kan buss 61A også stoppe utenom de faste holdeplassene. Husk å gi stoppsignal!',
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            notice_assignments=NoticeAssignmentsInFrameRelStructure(
                                notice_assignment_dummy=[
                                    NoticeAssignment(
                                        id='RUT:NoticeAssignment:1',
                                        version='any',
                                        order=1,
                                        notice_ref_or_group_of_notices_ref_or_notice=NoticeRef(
                                            value='',
                                            ref='RUT:Notice:1'
                                        ),
                                        noticed_object_ref=VersionOfObjectRefStructure(
                                            value='',
                                            ref='RUT:Route:0061101'
                                        )
                                    ),
                                ]
                            )
                        ),
                        ServiceCalendarFrame(
                            id='RUT:ServiceCalendarFrame:SCF01',
                            version='any',
                            service_calendar=ServiceCalendar(
                                id='RUT:ServiceCalendar:1',
                                version='any',
                                name=MultilingualString(
                                    content=[
                                        'Ukedager inkludert lørdag, hver hele time kvart over',
                                    ]
                                ),
                                day_types=DayTypesRelStructure(
                                    day_type_ref_or_day_type_dummy=[
                                        DayType(
                                            id='RUT:DayType:MonSat',
                                            version='any',
                                            name=MultilingualString(
                                                content=[
                                                    'Ukedager og lørdager',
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
                                                            DayOfWeekEnumeration.SATURDAY,
                                                        ]
                                                    ),
                                                ]
                                            )
                                        ),
                                    ]
                                ),
                                timebands=TimebandsRelStructure(
                                    timeband_ref_or_timeband=[
                                        TimebandVersionedChildStructure(
                                            id='RUT:Timeband:TM15',
                                            version='any',
                                            start_time_or_start_event=XmlTime(0, 15, 0, 0),
                                            choice=[
                                                XmlTime(0, 15, 0, 0),
                                            ]
                                        ),
                                    ]
                                )
                            )
                        ),
                        TimetableFrame(
                            id='RUT:TimetableFrame:TF02',
                            validity_conditions_or_valid_between=[
                                ValidityConditionsRelStructure(
                                    choice=[
                                        ValidBetween(
                                            from_date=XmlDateTime(2016, 1, 10, 0, 0, 0),
                                            to_date=XmlDateTime(2016, 12, 20, 0, 0, 0)
                                        ),
                                    ]
                                ),
                            ],
                            version='any',
                            vehicle_journeys=JourneysInFrameRelStructure(
                                choice=[
                                    TemplateServiceJourney(
                                        id='RUT:TemplateServiceJourney:0061',
                                        version='any',
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    version='any',
                                                    ref='RUT:DayType:MonSat'
                                                ),
                                            ]
                                        ),
                                        journey_pattern_ref=JourneyPatternRef(
                                            value='',
                                            version='any',
                                            ref='RUT:JourneyPattern:0061101'
                                        ),
                                        choice=LineRef(
                                            value='',
                                            version='any',
                                            ref='RUT:Line:0061'
                                        ),
                                        passing_times=TimetabledPassingTimesRelStructure(
                                            timetabled_passing_time=[
                                                TimetabledPassingTime(
                                                    id='RUT:TemplateServiceJourney:0061_0061101001',
                                                    version='any',
                                                    point_in_journey_pattern_ref=StopPointInJourneyPatternRef(
                                                        value='',
                                                        version='any',
                                                        ref='RUT:StopPointInJourneyPattern:0061101001'
                                                    ),
                                                    departure_time=XmlTime(0, 15, 0, 0)
                                                ),
                                                TimetabledPassingTime(
                                                    id='RUT:TemplateServiceJourney:0061_0061101002',
                                                    version='any',
                                                    point_in_journey_pattern_ref=StopPointInJourneyPatternRef(
                                                        value='',
                                                        ref='RUT:StopPointInJourneyPattern:0061101002'
                                                    ),
                                                    departure_time=XmlTime(0, 17, 0, 0)
                                                ),
                                                TimetabledPassingTime(
                                                    id='RUT:TemplateServiceJourney:0061_0061101003',
                                                    version='any',
                                                    point_in_journey_pattern_ref=StopPointInJourneyPatternRef(
                                                        value='',
                                                        ref='RUT:StopPointInJourneyPattern:0061101003'
                                                    ),
                                                    departure_time=XmlTime(0, 21, 0, 0)
                                                ),
                                                TimetabledPassingTime(
                                                    id='RUT:TemplateServiceJourney:0061_0061101004',
                                                    version='any',
                                                    point_in_journey_pattern_ref=StopPointInJourneyPatternRef(
                                                        value='',
                                                        ref='RUT:StopPointInJourneyPattern:0061101004'
                                                    ),
                                                    departure_time=XmlTime(0, 24, 0, 0)
                                                ),
                                                TimetabledPassingTime(
                                                    id='RUT:TemplateServiceJourney:0061_0061101005',
                                                    version='any',
                                                    point_in_journey_pattern_ref=StopPointInJourneyPatternRef(
                                                        value='',
                                                        ref='RUT:StopPointInJourneyPattern:0061101005'
                                                    ),
                                                    departure_time=XmlTime(0, 27, 0, 0)
                                                ),
                                                TimetabledPassingTime(
                                                    id='RUT:TemplateServiceJourney:0061_0061101006',
                                                    version='any',
                                                    point_in_journey_pattern_ref=StopPointInJourneyPatternRef(
                                                        value='',
                                                        ref='RUT:StopPointInJourneyPattern:0061101006'
                                                    ),
                                                    departure_time=XmlTime(0, 28, 0, 0)
                                                ),
                                                TimetabledPassingTime(
                                                    id='RUT:TemplateServiceJourney:0061_0061101007',
                                                    version='any',
                                                    point_in_journey_pattern_ref=StopPointInJourneyPatternRef(
                                                        value='',
                                                        ref='RUT:StopPointInJourneyPattern:0061101007'
                                                    ),
                                                    arrival_time=XmlTime(0, 31, 0, 0)
                                                ),
                                            ]
                                        ),
                                        frequency_groups=FrequencyGroupsRelStructure(
                                            choice=[
                                                RhythmicalJourneyGroup(
                                                    id='RUT:RhythmicalJourneyGroup:1',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Every hour, 15 minutes past the hour',
                                                        ]
                                                    ),
                                                    choice=[
                                                        JourneyFrequencyGroupVersionStructure.FirstDepartureTime(
                                                            value=XmlTime(9, 15, 0, 0)
                                                        ),
                                                        JourneyFrequencyGroupVersionStructure.LastDepartureTime(
                                                            value=XmlTime(14, 15, 0, 0)
                                                        ),
                                                    ],
                                                    timebands=TimebandRefsRelStructure(
                                                        timeband_ref=[
                                                            TimebandRef(
                                                                value='',
                                                                version='any',
                                                                ref='RUT:Timeband:TM15'
                                                            ),
                                                        ]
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
            ),
        ]
    ),
    version='1.04:NO-NeTEx-networktimetable:1.0'
)
