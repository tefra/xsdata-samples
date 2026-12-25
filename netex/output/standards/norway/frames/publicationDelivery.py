from netex.models.authority import Authority
from netex.models.codespace import Codespace
from netex.models.codespace_ref_structure import CodespaceRefStructure
from netex.models.codespaces_rel_structure import CodespacesRelStructure
from netex.models.contact_structure import ContactStructure
from netex.models.data_objects_rel_structure import DataObjectsRelStructure
from netex.models.day_type_ref import DayTypeRef
from netex.models.day_type_refs_rel_structure import DayTypeRefsRelStructure
from netex.models.day_types_in_frame_rel_structure import DayTypesInFrameRelStructure
from netex.models.destination_display import DestinationDisplay
from netex.models.destination_displays_in_frame_rel_structure import DestinationDisplaysInFrameRelStructure
from netex.models.direction_type import DirectionType
from netex.models.entity_in_version_structure import AvailabilityCondition
from netex.models.entity_in_version_structure import DayType
from netex.models.entity_in_version_structure import ValidityConditionsRelStructure
from netex.models.general_version_frame_structure import CompositeFrame
from netex.models.general_version_frame_structure import FramesRelStructure
from netex.models.journey_pattern_ref import JourneyPatternRef
from netex.models.journey_patterns_in_frame_rel_structure import JourneyPatternsInFrameRelStructure
from netex.models.journeys_in_frame_rel_structure import JourneysInFrameRelStructure
from netex.models.line import Line
from netex.models.line_ref import LineRef
from netex.models.lines_in_frame_rel_structure import LinesInFrameRelStructure
from netex.models.locale_structure import LocaleStructure
from netex.models.multilingual_string import MultilingualString
from netex.models.network import Network
from netex.models.operator_ref import OperatorRef
from netex.models.organisation_type_enumeration import OrganisationTypeEnumeration
from netex.models.organisations_in_frame_rel_structure import OrganisationsInFrameRelStructure
from netex.models.participant_ref import ParticipantRef
from netex.models.passenger_stop_assignment import PassengerStopAssignment
from netex.models.point_on_route import PointOnRoute
from netex.models.point_projection import PointProjection
from netex.models.points_on_route_rel_structure import PointsOnRouteRelStructure
from netex.models.projections_rel_structure import ProjectionsRelStructure
from netex.models.public_code_structure import PublicCodeStructure
from netex.models.publication_delivery import PublicationDelivery
from netex.models.quay import Quay
from netex.models.quay_ref import QuayRef
from netex.models.quays_rel_structure import QuaysRelStructure
from netex.models.resource_frame import ResourceFrame
from netex.models.route import Route
from netex.models.route_point import RoutePoint
from netex.models.route_point_ref import RoutePointRef
from netex.models.route_points_in_frame_rel_structure import RoutePointsInFrameRelStructure
from netex.models.routes_in_frame_rel_structure import RoutesInFrameRelStructure
from netex.models.scheduled_stop_point import ScheduledStopPoint
from netex.models.scheduled_stop_point_ref import ScheduledStopPointRef
from netex.models.scheduled_stop_points_in_frame_rel_structure import ScheduledStopPointsInFrameRelStructure
from netex.models.sections_in_sequence_rel_structure import JourneyPattern
from netex.models.service_calendar import ServiceCalendar
from netex.models.service_calendar_frame import ServiceCalendarFrame
from netex.models.service_frame import ServiceFrame
from netex.models.service_journey import ServiceJourney
from netex.models.site_frame import SiteFrame
from netex.models.stop_assignments_in_frame_rel_structure import StopAssignmentsInFrameRelStructure
from netex.models.stop_place import StopPlace
from netex.models.stop_place_ref import StopPlaceRef
from netex.models.stop_places_in_frame_rel_structure import StopPlacesInFrameRelStructure
from netex.models.timetable_frame import TimetableFrame
from netex.models.version_frame_defaults_structure import VersionFrameDefaultsStructure
from xsdata.models.datatype import XmlDateTime


obj = PublicationDelivery(
    publication_timestamp=XmlDateTime(2016, 5, 30, 12, 0, 0, 0, 0),
    participant_ref=ParticipantRef(
        value='RUT'
    ),
    description=MultilingualString(
        content=[
            'Generell PublicationDelivery',
        ]
    ),
    data_objects=DataObjectsRelStructure(
        choice=[
            CompositeFrame(
                id='NSR:CompositeFrame:NUMBER',
                validity_conditions_or_valid_between=[
                    ValidityConditionsRelStructure(
                        choice=[
                            AvailabilityCondition(
                                id='NSR:AvailabilityCondition:NUMBER',
                                version='any'
                            ),
                        ]
                    ),
                ],
                created=XmlDateTime(2016, 5, 30, 12, 0, 0, 0, 0),
                version='any',
                codespaces=CodespacesRelStructure(
                    codespace_ref_or_codespace=[
                        Codespace(
                            id='nsr_data',
                            xmlns='NSR',
                            xmlns_url='http://www.rutebanken.no/nasjonltstoppestedsregister'
                        ),
                    ]
                ),
                frames=FramesRelStructure(
                    common_frame=[
                        ResourceFrame(
                            id='NSR:ResourceFrame:NUMBER',
                            version='any',
                            frame_defaults=VersionFrameDefaultsStructure(
                                default_codespace_ref=CodespaceRefStructure(
                                    value='',
                                    ref='nsr_data'
                                ),
                                default_locale=LocaleStructure(
                                    time_zone='CET',
                                    summer_time_zone='CEST',
                                    default_language='no'
                                ),
                                default_location_system='EPSG:4326'
                            ),
                            organisations=OrganisationsInFrameRelStructure(
                                organisation_dummy_or_transport_organisation_dummy=[
                                    Authority(
                                        id='NSR:Authority',
                                        version='any',
                                        company_number='NUMBER',
                                        name=MultilingualString(
                                            content=[
                                                'Nasjonalt stoppestedsregister',
                                            ]
                                        ),
                                        legal_name=MultilingualString(
                                            content=[
                                                'RUTEBANKEN AS',
                                            ]
                                        ),
                                        contact_details=ContactStructure(
                                            url='http://www.nasjonalreiseplanlegger.com/'
                                        ),
                                        organisation_type=[
                                            OrganisationTypeEnumeration.AUTHORITY,
                                        ]
                                    ),
                                ]
                            )
                        ),
                        SiteFrame(
                            id='NSR:SiteFrame',
                            version='any',
                            stop_places=StopPlacesInFrameRelStructure(
                                stop_place=[
                                    StopPlace(
                                        id='NSR:StopPlace:NUMBER',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Navn',
                                            ]
                                        ),
                                        quays=QuaysRelStructure(
                                            taxi_stand_ref_or_quay_ref_or_quay=[
                                                Quay(
                                                    id='NSR:Quay:NUMBER',
                                                    version='any'
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            )
                        ),
                        ServiceFrame(
                            id='NSR:ServiceFrame',
                            version='any',
                            network=Network(
                                id='NSR:Network:NUMBER',
                                version='any'
                            ),
                            route_points=RoutePointsInFrameRelStructure(
                                route_point=[
                                    RoutePoint(
                                        id='NSR:RoutePoint:NUMBER',
                                        version='any',
                                        projections=ProjectionsRelStructure(
                                            projection_ref_or_projection=[
                                                PointProjection(
                                                    id='NSR:PointProjection:NUMBER',
                                                    version='any'
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            routes=RoutesInFrameRelStructure(
                                route_dummy=[
                                    Route(
                                        id='NSR:Route:NUMBER',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'NAME',
                                            ]
                                        ),
                                        line_ref=LineRef(
                                            value='',
                                            ref='NSR:Line:NUMBER'
                                        ),
                                        direction_type=DirectionType(

                                        ),
                                        points_in_sequence=PointsOnRouteRelStructure(
                                            point_on_route=[
                                                PointOnRoute(
                                                    id='NSR:PointOnRoute:NUMBER-1',
                                                    version='any',
                                                    order=1,
                                                    choice_1=RoutePointRef(
                                                        value='',
                                                        version='any',
                                                        ref='NSR:RoutePoint:NUMBER'
                                                    )
                                                ),
                                                PointOnRoute(
                                                    id='NSR:PointOnRoute:NUMBER-2',
                                                    version='any',
                                                    order=2,
                                                    choice_1=RoutePointRef(
                                                        value='',
                                                        version='any',
                                                        ref='NSR:RoutePoint:NUMBER'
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
                                        id='NSR:Line:NUMBER',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'LINJENAVN',
                                            ]
                                        ),
                                        public_code=PublicCodeStructure(
                                            value='LINJENUMMER/KODE'
                                        ),
                                        operator_ref=OperatorRef(
                                            value='',
                                            ref='NSR:Authority'
                                        )
                                    ),
                                ]
                            ),
                            destination_displays=DestinationDisplaysInFrameRelStructure(
                                destination_display=[
                                    DestinationDisplay(
                                        id='NSR:DestinationDisplay:NAME',
                                        version='any'
                                    ),
                                ]
                            ),
                            scheduled_stop_points=ScheduledStopPointsInFrameRelStructure(
                                scheduled_stop_point=[
                                    ScheduledStopPoint(
                                        id='NSR:ScheduledStopPoint:NUMBER',
                                        version='any'
                                    ),
                                ]
                            ),
                            stop_assignments=StopAssignmentsInFrameRelStructure(
                                stop_assignment_or_passenger_boarding_position_assignment_dummy=[
                                    PassengerStopAssignment(
                                        id='NSR:PassengerStopAssignment:NUMBER',
                                        version='any',
                                        order=1,
                                        fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point=ScheduledStopPointRef(
                                            value='',
                                            version='any',
                                            ref='NSR:ScheduledStopPoint:NUMBER'
                                        ),
                                        taxi_rank_ref_or_stop_place_ref_or_stop_place=StopPlaceRef(
                                            value='',
                                            version='any',
                                            ref='NSR:StopPlace:NUMBER'
                                        ),
                                        taxi_stand_ref_or_quay_ref_or_quay=QuayRef(
                                            value='',
                                            version='any',
                                            ref='NSR:Quay:NUMBER'
                                        )
                                    ),
                                ]
                            ),
                            journey_patterns=JourneyPatternsInFrameRelStructure(
                                journey_pattern_dummy=[
                                    JourneyPattern(
                                        id='NRH:JourneyPattern:NUMBER',
                                        version='any'
                                    ),
                                ]
                            )
                        ),
                        ServiceCalendarFrame(
                            id='NRH:ServiceCalendarFrame',
                            version='any',
                            service_calendar=ServiceCalendar(
                                id='RUT:ServiceCalendar:NUMBER',
                                version='any'
                            ),
                            day_types=DayTypesInFrameRelStructure(
                                day_type_dummy=[
                                    DayType(
                                        id='NSR:DayType:NAME',
                                        version='any'
                                    ),
                                ]
                            )
                        ),
                        TimetableFrame(
                            id='NSR:TimetableFrame:NUMBER',
                            version='any',
                            vehicle_journeys=JourneysInFrameRelStructure(
                                choice=[
                                    ServiceJourney(
                                        id='NRH:ServiceJourney:NUMBER',
                                        version='any',
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='NRH:JourneyPattern:NUMBER'
                                                ),
                                            ]
                                        ),
                                        journey_pattern_ref=JourneyPatternRef(
                                            value='',
                                            ref='NRH:JourneyPattern:NUMBER'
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
