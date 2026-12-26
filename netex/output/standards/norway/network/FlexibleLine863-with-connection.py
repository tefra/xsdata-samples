from netex.models.all_modes_enumeration import AllModesEnumeration
from netex.models.all_public_transport_modes_enumeration import AllPublicTransportModesEnumeration
from netex.models.authority import Authority
from netex.models.booking_method_enumeration import BookingMethodEnumeration
from netex.models.codespace import Codespace
from netex.models.codespaces_rel_structure import CodespacesRelStructure
from netex.models.connection import Connection
from netex.models.connection_end_structure import ConnectionEndStructure
from netex.models.connection_ref_structure import ConnectionRefStructure
from netex.models.contact_structure import ContactStructure
from netex.models.contained_availability_conditions_rel_structure import ContainedAvailabilityConditionsRelStructure
from netex.models.data_objects_rel_structure import DataObjectsRelStructure
from netex.models.day_of_week_enumeration import DayOfWeekEnumeration
from netex.models.day_type_ref import DayTypeRef
from netex.models.day_type_refs_rel_structure import DayTypeRefsRelStructure
from netex.models.day_types_in_frame_rel_structure import DayTypesInFrameRelStructure
from netex.models.destination_display import DestinationDisplay
from netex.models.destination_display_ref import DestinationDisplayRef
from netex.models.destination_displays_in_frame_rel_structure import DestinationDisplaysInFrameRelStructure
from netex.models.direction import Direction
from netex.models.direction_ref import DirectionRef
from netex.models.direction_type import DirectionType
from netex.models.direction_type_enumeration import DirectionTypeEnumeration
from netex.models.directions_in_frame_rel_structure import DirectionsInFrameRelStructure
from netex.models.entity_in_version_structure import AvailabilityCondition
from netex.models.entity_in_version_structure import DayType
from netex.models.entity_in_version_structure import DayTypesRelStructure
from netex.models.entity_in_version_structure import TimebandVersionedChildStructure
from netex.models.entity_in_version_structure import TimebandsRelStructure
from netex.models.entity_in_version_structure import ValidBetween
from netex.models.entity_in_version_structure import ValidityConditionsRelStructure
from netex.models.exterior import Exterior
from netex.models.flexible_area import FlexibleArea
from netex.models.flexible_line import FlexibleLine
from netex.models.flexible_line_ref import FlexibleLineRef
from netex.models.flexible_line_type_enumeration import FlexibleLineTypeEnumeration
from netex.models.flexible_line_version_structure import FlexibleLineVersionStructure
from netex.models.flexible_stop_assignment import FlexibleStopAssignment
from netex.models.flexible_stop_place import FlexibleStopPlace
from netex.models.flexible_stop_place_ref import FlexibleStopPlaceRef
from netex.models.flexible_stop_place_version_structure import FlexibleStopPlaceVersionStructure
from netex.models.flexible_stop_places_in_frame_rel_structure import FlexibleStopPlacesInFrameRelStructure
from netex.models.general_version_frame_structure import CompositeFrame
from netex.models.general_version_frame_structure import FramesRelStructure
from netex.models.journey_interchanges_in_frame_rel_structure import JourneyInterchangesInFrameRelStructure
from netex.models.journey_pattern_ref import JourneyPatternRef
from netex.models.journey_patterns_in_frame_rel_structure import JourneyPatternsInFrameRelStructure
from netex.models.journeys_in_frame_rel_structure import JourneysInFrameRelStructure
from netex.models.linear_ring import LinearRing
from netex.models.lines_in_frame_rel_structure import LinesInFrameRelStructure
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
from netex.models.polygon import Polygon
from netex.models.pos import Pos
from netex.models.projections_rel_structure import ProjectionsRelStructure
from netex.models.properties_of_day_rel_structure import PropertiesOfDayRelStructure
from netex.models.property_of_day import PropertyOfDay
from netex.models.public_code_structure import PublicCodeStructure
from netex.models.publication_delivery import PublicationDelivery
from netex.models.purchase_when_enumeration import PurchaseWhenEnumeration
from netex.models.quay import Quay
from netex.models.quay_ref import QuayRef
from netex.models.quays_rel_structure import QuaysRelStructure
from netex.models.resource_frame import ResourceFrame
from netex.models.route import Route
from netex.models.route_point import RoutePoint
from netex.models.route_point_ref import RoutePointRef
from netex.models.route_points_in_frame_rel_structure import RoutePointsInFrameRelStructure
from netex.models.route_ref import RouteRef
from netex.models.route_ref_structure import RouteRefStructure
from netex.models.route_refs_rel_structure import RouteRefsRelStructure
from netex.models.routes_in_frame_rel_structure import RoutesInFrameRelStructure
from netex.models.scheduled_stop_point import ScheduledStopPoint
from netex.models.scheduled_stop_point_ref import ScheduledStopPointRef
from netex.models.scheduled_stop_point_ref_structure import ScheduledStopPointRefStructure
from netex.models.scheduled_stop_points_in_frame_rel_structure import ScheduledStopPointsInFrameRelStructure
from netex.models.sections_in_sequence_rel_structure import JourneyPattern
from netex.models.service_calendar_frame import ServiceCalendarFrame
from netex.models.service_frame import ServiceFrame
from netex.models.service_journey import ServiceJourney
from netex.models.service_journey_interchange import ServiceJourneyInterchange
from netex.models.service_journey_interchange_version_structure import ServiceJourneyInterchangeVersionStructure
from netex.models.site_frame import SiteFrame
from netex.models.stop_assignments_in_frame_rel_structure import StopAssignmentsInFrameRelStructure
from netex.models.stop_place import StopPlace
from netex.models.stop_place_ref import StopPlaceRef
from netex.models.stop_places_in_frame_rel_structure import StopPlacesInFrameRelStructure
from netex.models.stop_point_in_journey_pattern import StopPointInJourneyPattern
from netex.models.stop_point_in_journey_pattern_ref import StopPointInJourneyPatternRef
from netex.models.timetable_frame import TimetableFrame
from netex.models.timetabled_passing_time import TimetabledPassingTime
from netex.models.timetabled_passing_times_rel_structure import TimetabledPassingTimesRelStructure
from netex.models.transfers_in_frame_rel_structure import TransfersInFrameRelStructure
from netex.models.version_of_object_ref_structure import VersionOfObjectRefStructure
from netex.models.zone_projection import ZoneProjection
from netex.models.zone_ref_structure import ZoneRefStructure
from xsdata.models.datatype import XmlDateTime
from xsdata.models.datatype import XmlDuration
from xsdata.models.datatype import XmlTime


obj = PublicationDelivery(
    publication_timestamp=XmlDateTime(2016, 7, 7, 16, 7, 7, 0, 0),
    participant_ref=ParticipantRef(
        value='RUT'
    ),
    description=MultilingualString(
        content=[
            'Bestillingslinje 863',
        ]
    ),
    data_objects=DataObjectsRelStructure(
        choice=[
            CompositeFrame(
                id='RUT:CompositeFrame:0863',
                validity_conditions_or_valid_between=[
                    ValidBetween(
                        from_date=XmlDateTime(2013, 4, 7, 0, 0, 0)
                    ),
                ],
                created=XmlDateTime(2016, 7, 7, 16, 7, 7, 0, 0),
                version='any',
                codespaces=CodespacesRelStructure(
                    codespace_ref_or_codespace=[
                        Codespace(
                            id='ruter',
                            xmlns='RUT',
                            xmlns_url='http://www.ruter.no/'
                        ),
                        Codespace(
                            id='nhr',
                            xmlns='NHR',
                            xmlns_url='http://www.rutebanken.no/nasjonltstoppestedregister'
                        ),
                    ]
                ),
                frames=FramesRelStructure(
                    common_frame=[
                        ResourceFrame(
                            id='RUT:ResourceFrame:1',
                            version='any',
                            organisations=OrganisationsInFrameRelStructure(
                                organisation_dummy_or_transport_organisation_dummy=[
                                    Authority(
                                        id='RUT:Company:Ruter',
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
                                        id='RUT:Company:Unibuss',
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
                                        customer_service_contact_details=ContactStructure(
                                            phone='0047 177',
                                            url='http://www.ruter.no'
                                        )
                                    ),
                                    Operator(
                                        id='RUT:Company:NSB',
                                        version='any',
                                        company_number='0000000',
                                        name=MultilingualString(
                                            content=[
                                                'Norges Statsbaner',
                                            ]
                                        ),
                                        legal_name=MultilingualString(
                                            content=[
                                                'NSB AS',
                                            ]
                                        ),
                                        customer_service_contact_details=ContactStructure(
                                            phone='815 00 888',
                                            url='http://www.nsb.no'
                                        )
                                    ),
                                ]
                            )
                        ),
                        SiteFrame(
                            id='RUT:SiteFrame:1',
                            version='any',
                            stop_places=StopPlacesInFrameRelStructure(
                                stop_place=[
                                    StopPlace(
                                        id='NHR:StopPlace:ID-HANABORG_ST',
                                        version='any',
                                        name=MultilingualString(
                                            lang='NO-NB',
                                            content=[
                                                'Hanaborg stasjon',
                                            ]
                                        ),
                                        quays=QuaysRelStructure(
                                            taxi_stand_ref_or_quay_ref_or_quay=[
                                                Quay(
                                                    id='NHR:Quay:ID-HANABORG_ST-QUAY',
                                                    version='any'
                                                ),
                                            ]
                                        )
                                    ),
                                    StopPlace(
                                        id='NHR:StopPlace:ID-LORENSKOGSENTRUM',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Lørenskog sentrum',
                                            ]
                                        ),
                                        quays=QuaysRelStructure(
                                            taxi_stand_ref_or_quay_ref_or_quay=[
                                                Quay(
                                                    id='NHR:Quay:ID-LORENSKOGSENTRUM-QUAY',
                                                    version='any'
                                                ),
                                            ]
                                        )
                                    ),
                                    StopPlace(
                                        id='NHR:StopPlace:ID-TRIADEN-ENTRANCE',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Triaden',
                                            ]
                                        ),
                                        quays=QuaysRelStructure(
                                            taxi_stand_ref_or_quay_ref_or_quay=[
                                                Quay(
                                                    id='NHR:Quay:ID-TRIADEN-ENTRANCE-QUAY',
                                                    version='any'
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            flexible_stop_places=FlexibleStopPlacesInFrameRelStructure(
                                flexible_stop_place=[
                                    FlexibleStopPlace(
                                        id='NHR:FlexibleStopPlace:ID-HANABORG-NORD',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Fleksisone for linje 863',
                                            ]
                                        ),
                                        description=MultilingualString(
                                            content=[
                                                '\n\t\t\t\t\t\t\t\tBestillingslinjen kjøres i områdene nord for toglinjen i Lørenskog; \n\t\t\t\t\t\t\t\tØvre Grønlia, Hanaborglia, Fridjof Nansens vei og Steinbekkveien \n\t\t\t\t\t\t\t\tmen har ikke fast trasé.\n\t\t\t\t\t\t\t',
                                            ]
                                        ),
                                        transport_mode=AllPublicTransportModesEnumeration.BUS,
                                        areas=FlexibleStopPlaceVersionStructure.Areas(
                                            choice=[
                                                FlexibleArea(
                                                    id='NHR:FlexibleArea:ID-HANABORG-NORD-AREA',
                                                    version='any',
                                                    polygon_or_multi_surface=Polygon(
                                                        id='hanaborg',
                                                        srs_name='wgs84',
                                                        exterior=Exterior(
                                                            linear_ring=LinearRing(
                                                                pos_or_point_property_or_pos_list=[
                                                                    Pos(
                                                                        value=[
                                                                            59.938831,
                                                                            10.966611,
                                                                        ]
                                                                    ),
                                                                    Pos(
                                                                        value=[
                                                                            59.943369,
                                                                            10.952606,
                                                                        ]
                                                                    ),
                                                                    Pos(
                                                                        value=[
                                                                            59.944642,
                                                                            10.962742,
                                                                        ]
                                                                    ),
                                                                    Pos(
                                                                        value=[
                                                                            59.950631,
                                                                            10.984097,
                                                                        ]
                                                                    ),
                                                                    Pos(
                                                                        value=[
                                                                            59.945957,
                                                                            10.989036,
                                                                        ]
                                                                    ),
                                                                    Pos(
                                                                        value=[
                                                                            59.940764,
                                                                            10.981718,
                                                                        ]
                                                                    ),
                                                                ]
                                                            )
                                                        )
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            )
                        ),
                        ServiceFrame(
                            id='RUT:ServiceFrame:863',
                            version='any',
                            network=Network(
                                id='RUT:Network:RuterBestillingslinjer',
                                version='any',
                                name=MultilingualString(
                                    content=[
                                        'Ruter# bestillingslinjer',
                                    ]
                                )
                            ),
                            directions=DirectionsInFrameRelStructure(
                                direction=[
                                    Direction(
                                        id='NHR:Direction:TilLorenskog',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Til Lørenskog sentrum',
                                            ]
                                        ),
                                        direction_type=DirectionType(
                                            value=DirectionTypeEnumeration.INBOUND
                                        )
                                    ),
                                    Direction(
                                        id='NHR:Direction:FraLorenskog',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Til Hanaborg nord',
                                            ]
                                        ),
                                        direction_type=DirectionType(

                                        )
                                    ),
                                ]
                            ),
                            route_points=RoutePointsInFrameRelStructure(
                                route_point=[
                                    RoutePoint(
                                        id='RUT:RoutePoint:ID-HANABORG-NORD',
                                        version='any',
                                        projections=ProjectionsRelStructure(
                                            projection_ref_or_projection=[
                                                ZoneProjection(
                                                    id='NHR:ZoneProjection:ID-HANABORG-NORD-ZONE',
                                                    version='any',
                                                    projected_zone_ref=ZoneRefStructure(
                                                        value='',
                                                        ref='NHR:FlexibleArea:ID-HANABORG-NORD-AREA'
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    RoutePoint(
                                        id='RUT:RoutePoint:ID-HANABORG',
                                        version='any',
                                        projections=ProjectionsRelStructure(
                                            projection_ref_or_projection=[
                                                PointProjection(
                                                    id='RUT:PointProjection:ID-HANABORG',
                                                    version='any',
                                                    project_to_point_ref=PointRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='RUT:ScheduledStopPoint:ID-HANABORG_ST'
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    RoutePoint(
                                        id='RUT:RoutePoint:ID-LORENSKOGSENTRUM',
                                        version='any',
                                        projections=ProjectionsRelStructure(
                                            projection_ref_or_projection=[
                                                PointProjection(
                                                    id='RUT:PointProjection:ID-LORENSKOGSENTRUM',
                                                    version='any',
                                                    project_to_point_ref=PointRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='RUT:ScheduledStopPoint:ID-LORENSKOG'
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    RoutePoint(
                                        id='RUT:RoutePoint:ID-TRIADEN',
                                        version='any',
                                        projections=ProjectionsRelStructure(
                                            projection_ref_or_projection=[
                                                PointProjection(
                                                    id='RUT:PointProjection:ID-TRIADEN',
                                                    version='any',
                                                    project_to_point_ref=PointRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='RUT:ScheduledStopPoint:ID-TRIADEN'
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
                                        id='RUT:Route:863-TilLorenskog',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                '863 til Lørenskog sentrum',
                                            ]
                                        ),
                                        direction_ref=DirectionRef(
                                            value='',
                                            version='any',
                                            ref='NHR:Direction:TilLorenskog'
                                        ),
                                        points_in_sequence=PointsOnRouteRelStructure(
                                            point_on_route=[
                                                PointOnRoute(
                                                    id='RUT:PointOnRoute:ID-HANABORG-NORD-HENTING',
                                                    version='any',
                                                    order=1,
                                                    choice_1=RoutePointRef(
                                                        value='',
                                                        version='any',
                                                        ref='RUT:RoutePoint:ID-HANABORG-NORD'
                                                    )
                                                ),
                                                PointOnRoute(
                                                    id='RUT:PointOnRoute:ID-HANABORG-TIL',
                                                    version='any',
                                                    order=2,
                                                    choice_1=RoutePointRef(
                                                        value='',
                                                        version='any',
                                                        ref='RUT:RoutePoint:ID-HANABORG'
                                                    )
                                                ),
                                                PointOnRoute(
                                                    id='RUT:PointOnRoute:ID-LORENSKOGSENTRUM-TIL',
                                                    version='any',
                                                    order=3,
                                                    choice_1=RoutePointRef(
                                                        value='',
                                                        version='any',
                                                        ref='RUT:RoutePoint:ID-LORENSKOGSENTRUM'
                                                    )
                                                ),
                                                PointOnRoute(
                                                    id='RUT:PointOnRoute:ID-TRIADEN-TIL',
                                                    version='any',
                                                    order=4,
                                                    choice_1=RoutePointRef(
                                                        value='',
                                                        version='any',
                                                        ref='RUT:RoutePoint:ID-TRIADEN'
                                                    )
                                                ),
                                            ]
                                        ),
                                        inverse_route_ref=RouteRefStructure(
                                            value='',
                                            ref='RUT:Route:863-FraLorenskog'
                                        )
                                    ),
                                    Route(
                                        id='RUT:Route:863-FraLorenskog',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                '863 til Lørenskog sentrum',
                                            ]
                                        ),
                                        direction_ref=DirectionRef(
                                            value='',
                                            version='any',
                                            ref='NHR:Direction:FraLorenskog'
                                        ),
                                        points_in_sequence=PointsOnRouteRelStructure(
                                            point_on_route=[
                                                PointOnRoute(
                                                    id='RUT:PointOnRoute:ID-TRIADEN-FRA',
                                                    version='any',
                                                    order=1,
                                                    choice_1=RoutePointRef(
                                                        value='',
                                                        version='any',
                                                        ref='RUT:RoutePoint:ID-TRIADEN'
                                                    )
                                                ),
                                                PointOnRoute(
                                                    id='RUT:PointOnRoute:ID-LORENSKOGSENTRUM-FRA',
                                                    version='any',
                                                    order=2,
                                                    choice_1=RoutePointRef(
                                                        value='',
                                                        version='any',
                                                        ref='RUT:RoutePoint:ID-LORENSKOGSENTRUM'
                                                    )
                                                ),
                                                PointOnRoute(
                                                    id='RUT:PointOnRoute:ID-HANABORG-FRA',
                                                    version='any',
                                                    order=3,
                                                    choice_1=RoutePointRef(
                                                        value='',
                                                        version='any',
                                                        ref='RUT:RoutePoint:ID-HANABORG'
                                                    )
                                                ),
                                                PointOnRoute(
                                                    id='RUT:PointOnRoute:ID-HANABORG-NORD-LEVERING',
                                                    version='any',
                                                    order=4,
                                                    choice_1=RoutePointRef(
                                                        value='',
                                                        version='any',
                                                        ref='RUT:RoutePoint:ID-HANABORG-NORD'
                                                    )
                                                ),
                                            ]
                                        ),
                                        inverse_route_ref=RouteRefStructure(
                                            value='',
                                            ref='RUT:Route:863-TilLorenskog'
                                        )
                                    ),
                                ]
                            ),
                            lines=LinesInFrameRelStructure(
                                line_dummy=[
                                    FlexibleLine(
                                        id='RUT:FlexibleLine:863',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Bestillingslinje 863: Øvre Grønlia - Hanaborg - Lørenskog sentrum',
                                            ]
                                        ),
                                        transport_mode=AllPublicTransportModesEnumeration.BUS,
                                        public_code=PublicCodeStructure(
                                            value='863'
                                        ),
                                        operator_ref=OperatorRef(
                                            value='',
                                            ref='RUT:Company:Unibuss'
                                        ),
                                        routes=RouteRefsRelStructure(
                                            route_ref=[
                                                RouteRef(
                                                    value='',
                                                    version='any',
                                                    ref='RUT:Route:863-TilLorenskog'
                                                ),
                                                RouteRef(
                                                    value='',
                                                    version='any',
                                                    ref='RUT:Route:863-FraLorenskog'
                                                ),
                                            ]
                                        ),
                                        flexible_line_type=FlexibleLineTypeEnumeration.MIXED_FLEXIBLE_AND_FIXED,
                                        choice=[
                                            ContactStructure(
                                                phone='04144'
                                            ),
                                            FlexibleLineVersionStructure.BookingMethods(
                                                value=[
                                                    BookingMethodEnumeration.CALL_OFFICE,
                                                ]
                                            ),
                                            PurchaseWhenEnumeration.UNTIL_PREVIOUS_DAY,
                                            XmlTime(12, 0, 0, 0),
                                            MultilingualString(
                                                content=[
                                                    '\n\t\t\t\t\t\t\t\tSlik bestiller du transport med linje 863:\n\t\t\t\t\t\t\t\tBestill transport på tlf. 04144 innen kl. 12 hverdagen i forveien.\n\t\t\t\t\t\t\t\tPrisene er som på vanlig rutebuss, og Ruters kort og billetter gjelder.\n\t\t\t\t\t\t\t\tHar du tilgang til internett, kan du lese mer om bestillingslinjene på ruter.no.\n\t\t\t\t\t\t\t',
                                                ]
                                            ),
                                        ]
                                    ),
                                ]
                            ),
                            destination_displays=DestinationDisplaysInFrameRelStructure(
                                destination_display=[
                                    DestinationDisplay(
                                        id='RUT:DestinationDisplay:Triaden',
                                        version='any',
                                        front_text=MultilingualString(
                                            content=[
                                                'Triaden',
                                            ]
                                        )
                                    ),
                                    DestinationDisplay(
                                        id='RUT:DestinationDisplay:HanaborgSt',
                                        version='any',
                                        front_text=MultilingualString(
                                            content=[
                                                'Hanaborg stasjon',
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            scheduled_stop_points=ScheduledStopPointsInFrameRelStructure(
                                scheduled_stop_point=[
                                    ScheduledStopPoint(
                                        id='RUT:ScheduledStopPoint:ID-HANABORG_ST-NORD',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Fleksi-sone Hanaborg nord',
                                            ]
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='RUT:ScheduledStopPoint:ID-HANABORG_ST',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Hanaborg stasjon',
                                            ]
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='RUT:ScheduledStopPoint:ID-LORENSKOG',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Lørenskog sentrum',
                                            ]
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='RUT:ScheduledStopPoint:ID-TRIADEN',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Triaden',
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            connections=TransfersInFrameRelStructure(
                                transfer=[
                                    Connection(
                                        id='RUT:Connection:ID-HANABORG-tilLorenskog-ID-TOG-L1-A',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Overgang tog mot Oslo kl 1019',
                                            ]
                                        ),
                                        from_value=ConnectionEndStructure(
                                            transport_mode=AllModesEnumeration.BUS,
                                            scheduled_stop_point_ref_or_vehicle_meeting_point_ref=ScheduledStopPointRefStructure(
                                                value='',
                                                version='any',
                                                ref='RUT:ScheduledStopPoint:ID-HANABORG_ST'
                                            )
                                        ),
                                        to=ConnectionEndStructure(
                                            transport_mode=AllModesEnumeration.RAIL,
                                            scheduled_stop_point_ref_or_vehicle_meeting_point_ref=ScheduledStopPointRefStructure(
                                                value='',
                                                version='any',
                                                ref='RUT:ScheduledStopPoint:ID-HANABORG_ST'
                                            )
                                        )
                                    ),
                                    Connection(
                                        id='RUT:Connection:ID-HANABORG-tilLorenskog-ID-TOG-L1-B',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Overgang tog mot Lillestrøm kl 1031',
                                            ]
                                        ),
                                        from_value=ConnectionEndStructure(
                                            transport_mode=AllModesEnumeration.BUS,
                                            scheduled_stop_point_ref_or_vehicle_meeting_point_ref=ScheduledStopPointRefStructure(
                                                value='',
                                                version='any',
                                                ref='RUT:ScheduledStopPoint:ID-HANABORG_ST'
                                            )
                                        ),
                                        to=ConnectionEndStructure(
                                            transport_mode=AllModesEnumeration.RAIL,
                                            scheduled_stop_point_ref_or_vehicle_meeting_point_ref=ScheduledStopPointRefStructure(
                                                value='',
                                                version='any',
                                                ref='RUT:ScheduledStopPoint:ID-HANABORG_ST'
                                            )
                                        )
                                    ),
                                    Connection(
                                        id='RUT:Connection:ID-HANABORG-fraLorenskog-ID-TOG-L1-C',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Overgang tog fra Oslo kl 1219',
                                            ]
                                        ),
                                        from_value=ConnectionEndStructure(
                                            transport_mode=AllModesEnumeration.BUS,
                                            scheduled_stop_point_ref_or_vehicle_meeting_point_ref=ScheduledStopPointRefStructure(
                                                value='',
                                                version='any',
                                                ref='RUT:ScheduledStopPoint:ID-HANABORG_ST'
                                            )
                                        ),
                                        to=ConnectionEndStructure(
                                            transport_mode=AllModesEnumeration.RAIL,
                                            scheduled_stop_point_ref_or_vehicle_meeting_point_ref=ScheduledStopPointRefStructure(
                                                value='',
                                                version='any',
                                                ref='RUT:ScheduledStopPoint:ID-HANABORG_ST'
                                            )
                                        )
                                    ),
                                    Connection(
                                        id='RUT:Connection:ID-HANABORG-fraLorenskog-ID-TOG-L1-D',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Overgang tog fra Lillestrøm kl 1231',
                                            ]
                                        ),
                                        from_value=ConnectionEndStructure(
                                            transport_mode=AllModesEnumeration.BUS,
                                            scheduled_stop_point_ref_or_vehicle_meeting_point_ref=ScheduledStopPointRefStructure(
                                                value='',
                                                version='any',
                                                ref='RUT:ScheduledStopPoint:ID-HANABORG_ST'
                                            )
                                        ),
                                        to=ConnectionEndStructure(
                                            transport_mode=AllModesEnumeration.RAIL,
                                            scheduled_stop_point_ref_or_vehicle_meeting_point_ref=ScheduledStopPointRefStructure(
                                                value='',
                                                version='any',
                                                ref='RUT:ScheduledStopPoint:ID-HANABORG_ST'
                                            )
                                        )
                                    ),
                                    Connection(
                                        id='RUT:Connection:ID-LORENSKOG-tilLorenskog-ID-BUSS-401-A',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Overgang buss 401 mot Oslo kl 1022',
                                            ]
                                        ),
                                        from_value=ConnectionEndStructure(
                                            transport_mode=AllModesEnumeration.BUS,
                                            scheduled_stop_point_ref_or_vehicle_meeting_point_ref=ScheduledStopPointRefStructure(
                                                value='',
                                                version='any',
                                                ref='RUT:ScheduledStopPoint:ID-LORENSKOG'
                                            )
                                        ),
                                        to=ConnectionEndStructure(
                                            transport_mode=AllModesEnumeration.BUS,
                                            scheduled_stop_point_ref_or_vehicle_meeting_point_ref=ScheduledStopPointRefStructure(
                                                value='',
                                                version='any',
                                                ref='RUT:ScheduledStopPoint:ID-LORENSKOG'
                                            )
                                        )
                                    ),
                                    Connection(
                                        id='RUT:Connection:ID-LORENSKOG-tilLorenskog-ID-BUSS-401-B',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Overgang buss 401 mot Lillestrøm kl 1024',
                                            ]
                                        ),
                                        from_value=ConnectionEndStructure(
                                            transport_mode=AllModesEnumeration.BUS,
                                            scheduled_stop_point_ref_or_vehicle_meeting_point_ref=ScheduledStopPointRefStructure(
                                                value='',
                                                version='any',
                                                ref='RUT:ScheduledStopPoint:ID-LORENSKOG'
                                            )
                                        ),
                                        to=ConnectionEndStructure(
                                            transport_mode=AllModesEnumeration.BUS,
                                            scheduled_stop_point_ref_or_vehicle_meeting_point_ref=ScheduledStopPointRefStructure(
                                                value='',
                                                version='any',
                                                ref='RUT:ScheduledStopPoint:ID-LORENSKOG'
                                            )
                                        )
                                    ),
                                    Connection(
                                        id='RUT:Connection:ID-LORENSKOG-fraLorenskog-ID-BUSS-401-C',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Overgang buss 401 fra Oslo kl 1224',
                                            ]
                                        ),
                                        from_value=ConnectionEndStructure(
                                            transport_mode=AllModesEnumeration.BUS,
                                            scheduled_stop_point_ref_or_vehicle_meeting_point_ref=ScheduledStopPointRefStructure(
                                                value='',
                                                version='any',
                                                ref='RUT:ScheduledStopPoint:ID-LORENSKOG'
                                            )
                                        ),
                                        to=ConnectionEndStructure(
                                            transport_mode=AllModesEnumeration.BUS,
                                            scheduled_stop_point_ref_or_vehicle_meeting_point_ref=ScheduledStopPointRefStructure(
                                                value='',
                                                version='any',
                                                ref='RUT:ScheduledStopPoint:ID-LORENSKOG'
                                            )
                                        )
                                    ),
                                    Connection(
                                        id='RUT:Connection:ID-LORENSKOG-fraLorenskog-ID-BUSS-401-D',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Overgang buss 401 fra Lillestrøm kl 1222',
                                            ]
                                        ),
                                        from_value=ConnectionEndStructure(
                                            transport_mode=AllModesEnumeration.BUS,
                                            scheduled_stop_point_ref_or_vehicle_meeting_point_ref=ScheduledStopPointRefStructure(
                                                value='',
                                                version='any',
                                                ref='RUT:ScheduledStopPoint:ID-LORENSKOG'
                                            )
                                        ),
                                        to=ConnectionEndStructure(
                                            transport_mode=AllModesEnumeration.BUS,
                                            scheduled_stop_point_ref_or_vehicle_meeting_point_ref=ScheduledStopPointRefStructure(
                                                value='',
                                                version='any',
                                                ref='RUT:ScheduledStopPoint:ID-LORENSKOG'
                                            )
                                        )
                                    ),
                                ]
                            ),
                            stop_assignments=StopAssignmentsInFrameRelStructure(
                                stop_assignment_or_passenger_boarding_position_assignment_dummy=[
                                    FlexibleStopAssignment(
                                        id='RUT:PassengerStopAssignment:ID-HANABORG',
                                        version='any',
                                        order=1,
                                        fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point=ScheduledStopPointRef(
                                            value='',
                                            version='any',
                                            ref='RUT:ScheduledStopPoint:ID-HANABORG_ST-NORD'
                                        ),
                                        flexible_stop_place_ref=FlexibleStopPlaceRef(
                                            value='',
                                            version='any',
                                            ref='NHR:FlexibleStopPlace:ID-HANABORG-NORD'
                                        )
                                    ),
                                    PassengerStopAssignment(
                                        id='RUT:PassengerStopAssignment:ID-HANABORG',
                                        version='any',
                                        order=1,
                                        fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point=ScheduledStopPointRef(
                                            value='',
                                            version='any',
                                            ref='RUT:ScheduledStopPoint:ID-HANABORG_ST'
                                        ),
                                        taxi_rank_ref_or_stop_place_ref_or_stop_place=StopPlaceRef(
                                            value='',
                                            version='any',
                                            ref='NHR:StopPlace:ID-HANABORG_ST'
                                        ),
                                        taxi_stand_ref_or_quay_ref_or_quay=QuayRef(
                                            value='',
                                            version='any',
                                            ref='NHR:Quay:ID-HANABORG_ST-QUAY'
                                        )
                                    ),
                                    PassengerStopAssignment(
                                        id='RUT:PassengerStopAssignment:ID-LORENSKOG',
                                        version='any',
                                        order=1,
                                        fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point=ScheduledStopPointRef(
                                            value='',
                                            ref='RUT:ScheduledStopPoint:ID-LORENSKOG'
                                        ),
                                        taxi_rank_ref_or_stop_place_ref_or_stop_place=StopPlaceRef(
                                            value='',
                                            version='any',
                                            ref='NHR:StopPlace:ID-LORENSKOGSENTRUM'
                                        ),
                                        taxi_stand_ref_or_quay_ref_or_quay=QuayRef(
                                            value='',
                                            version='any',
                                            ref='NHR:Quay:ID-LORENSKOGSENTRUM-QUAY'
                                        )
                                    ),
                                    PassengerStopAssignment(
                                        id='RUT:PassengerStopAssignment:ID-TRIADEN',
                                        version='any',
                                        order=1,
                                        fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point=ScheduledStopPointRef(
                                            value='',
                                            version='any',
                                            ref='RUT:ScheduledStopPoint:ID-TRIADEN'
                                        ),
                                        taxi_rank_ref_or_stop_place_ref_or_stop_place=StopPlaceRef(
                                            value='',
                                            version='any',
                                            ref='NHR:StopPlace:ID-TRIADEN-ENTRANCE'
                                        ),
                                        taxi_stand_ref_or_quay_ref_or_quay=QuayRef(
                                            value='',
                                            version='any',
                                            ref='NHR:Quay:ID-TRIADEN-ENTRANCE-QUAY'
                                        )
                                    ),
                                ]
                            ),
                            journey_patterns=JourneyPatternsInFrameRelStructure(
                                journey_pattern_dummy=[
                                    JourneyPattern(
                                        id='RUT:JourneyPattern:863-TilLorenskog',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                '863 til Lørenskog',
                                            ]
                                        ),
                                        route_ref_or_route_view=RouteRef(
                                            value='',
                                            version='any',
                                            ref='RUT:Route:863-TilLorenskog'
                                        ),
                                        points_in_sequence=PointsInJourneyPatternRelStructure(
                                            point_in_journey_pattern_or_stop_point_in_journey_pattern_or_timing_point_in_journey_pattern=[
                                                StopPointInJourneyPattern(
                                                    id='RUT:StopPointInJourneyPattern:ID-HANABORG-NORD-tilLorenskog',
                                                    version='any',
                                                    order=1,
                                                    scheduled_stop_point_ref=ScheduledStopPointRef(
                                                        value='',
                                                        version='any',
                                                        ref='RUT:ScheduledStopPoint:ID-HANABORG_ST-NORD'
                                                    ),
                                                    for_alighting=False,
                                                    destination_display_ref_or_destination_display_view=DestinationDisplayRef(
                                                        value='',
                                                        ref='RUT:DestinationDisplay:Triaden'
                                                    )
                                                ),
                                                StopPointInJourneyPattern(
                                                    id='RUT:StopPointInJourneyPattern:ID-HANABORG_ST-tilLorenskog',
                                                    version='any',
                                                    order=2,
                                                    scheduled_stop_point_ref=ScheduledStopPointRef(
                                                        value='',
                                                        version='any',
                                                        ref='RUT:ScheduledStopPoint:ID-HANABORG_ST'
                                                    )
                                                ),
                                                StopPointInJourneyPattern(
                                                    id='RUT:StopPointInJourneyPattern:ID-LORENSKOG-tilLorenskog',
                                                    version='any',
                                                    order=3,
                                                    scheduled_stop_point_ref=ScheduledStopPointRef(
                                                        value='',
                                                        version='any',
                                                        ref='RUT:ScheduledStopPoint:ID-LORENSKOG'
                                                    )
                                                ),
                                                StopPointInJourneyPattern(
                                                    id='RUT:StopPointInJourneyPattern:ID-TRIADEN-tilLorenskog',
                                                    version='any',
                                                    order=4,
                                                    scheduled_stop_point_ref=ScheduledStopPointRef(
                                                        value='',
                                                        version='any',
                                                        ref='RUT:ScheduledStopPoint:ID-TRIADEN'
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    JourneyPattern(
                                        id='RUT:JourneyPattern:863-FraLorenskog',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                '863 fra Lørenskog',
                                            ]
                                        ),
                                        route_ref_or_route_view=RouteRef(
                                            value='',
                                            version='any',
                                            ref='RUT:Route:863-FraLorenskog'
                                        ),
                                        points_in_sequence=PointsInJourneyPatternRelStructure(
                                            point_in_journey_pattern_or_stop_point_in_journey_pattern_or_timing_point_in_journey_pattern=[
                                                StopPointInJourneyPattern(
                                                    id='RUT:StopPointInJourneyPattern:ID-TRIADEN-fraLorenskog',
                                                    version='any',
                                                    order=1,
                                                    scheduled_stop_point_ref=ScheduledStopPointRef(
                                                        value='',
                                                        version='any',
                                                        ref='RUT:ScheduledStopPoint:ID-TRIADEN'
                                                    ),
                                                    destination_display_ref_or_destination_display_view=DestinationDisplayRef(
                                                        value='',
                                                        ref='RUT:DestinationDisplay:HanaborgSt'
                                                    )
                                                ),
                                                StopPointInJourneyPattern(
                                                    id='RUT:StopPointInJourneyPattern:ID-LORENSKOG-fraLorenskog',
                                                    version='any',
                                                    order=2,
                                                    scheduled_stop_point_ref=ScheduledStopPointRef(
                                                        value='',
                                                        version='any',
                                                        ref='RUT:ScheduledStopPoint:ID-LORENSKOG'
                                                    )
                                                ),
                                                StopPointInJourneyPattern(
                                                    id='RUT:StopPointInJourneyPattern:ID-HANABORG_ST-fraLorenskog',
                                                    version='any',
                                                    order=3,
                                                    scheduled_stop_point_ref=ScheduledStopPointRef(
                                                        value='',
                                                        version='any',
                                                        ref='RUT:ScheduledStopPoint:ID-HANABORG_ST'
                                                    )
                                                ),
                                                StopPointInJourneyPattern(
                                                    id='RUT:StopPointInJourneyPattern:ID-HANABORG-NORD-fraLorenskog',
                                                    version='any',
                                                    order=4,
                                                    scheduled_stop_point_ref=ScheduledStopPointRef(
                                                        value='',
                                                        version='any',
                                                        ref='RUT:ScheduledStopPoint:ID-HANABORG_ST-NORD'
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
                                        id='RUT:Notice:863',
                                        version='any',
                                        text=MultilingualString(
                                            content=[
                                                '\n\t\t\t\t\t\t\t\tBestillingslinje 863 er for alle som har behov for transport på dagtid for å komme seg til tog på Hanaborg stasjon, buss i Lørenskog sentrum eller tilbudene i området.\n\t\t\t\t\t\t\t\t\n\t\t\t\t\t\t\t\tLinjen kjøres mandag-fredag hele året og vanlige Ruterbilletter og -takster gjelder.\n\t\t\t\t\t\t\t\t\n\t\t\t\t\t\t\t\tBestillingslinjen kjøres i områdene nord for toglinjen i Lørenskog; Øvre Grønlia, Hanaborglia, Fridjof Nansens vei og Steinbekkveien men har ikke fast trasé.\n\t\t\t\t\t\t\t\t\n\t\t\t\t\t\t\t\tLinjen korresponderer med:\n\t\t\t\t\t\t\t\t• Tog på Hanaborg stasjon mot Lillestrøm og Oslo\n\t\t\t\t\t\t\t\t• Linje 401 mot Lillestrøm og Oslo ved Lørenskog sentrum\n\t\t\t\t\t\t\t',
                                            ]
                                        )
                                    ),
                                    Notice(
                                        id='RUT:Notice:863-Henting',
                                        version='any',
                                        text=MultilingualString(
                                            content=[
                                                'Eksakt hentested og -tidspunkt avtales ved bestilling',
                                            ]
                                        )
                                    ),
                                    Notice(
                                        id='RUT:Notice:863-Levering',
                                        version='any',
                                        text=MultilingualString(
                                            content=[
                                                'Eksakt leveringssted avtales ved bestilling',
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            notice_assignments=NoticeAssignmentsInFrameRelStructure(
                                notice_assignment_dummy=[
                                    NoticeAssignment(
                                        id='RUT:NoticeAssignment:863',
                                        version='any',
                                        order=1,
                                        notice_ref_or_group_of_notices_ref_or_notice=NoticeRef(
                                            value='',
                                            ref='RUT:Notice:863'
                                        ),
                                        noticed_object_ref=VersionOfObjectRefStructure(
                                            value='',
                                            version='any',
                                            ref='RUT:StopPointInJourneyPattern:ID-TRIADEN-fraLorenskog'
                                        )
                                    ),
                                    NoticeAssignment(
                                        id='RUT:NoticeAssignment:863-TilLorenskog',
                                        version='any',
                                        order=1,
                                        notice_ref_or_group_of_notices_ref_or_notice=NoticeRef(
                                            value='',
                                            ref='RUT:Notice:863-Henting'
                                        ),
                                        noticed_object_ref=VersionOfObjectRefStructure(
                                            value='',
                                            ref='RUT:Route:863-TilLorenskog'
                                        )
                                    ),
                                    NoticeAssignment(
                                        id='RUT:NoticeAssignment:863-FraLorenskog',
                                        version='any',
                                        order=1,
                                        notice_ref_or_group_of_notices_ref_or_notice=NoticeRef(
                                            value='',
                                            ref='RUT:Notice:863-Levering'
                                        ),
                                        noticed_object_ref=VersionOfObjectRefStructure(
                                            value='',
                                            ref='RUT:Route:863-FraLorenskog'
                                        )
                                    ),
                                ]
                            )
                        ),
                        ServiceCalendarFrame(
                            id='RUT:ServiceCalendarFrame',
                            version='any',
                            day_types=DayTypesInFrameRelStructure(
                                day_type_dummy=[
                                    DayType(
                                        id='RUT:DayType:weekdays',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Weekdays',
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
                                                    ]
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            )
                        ),
                        TimetableFrame(
                            id='RUT:TimetableFrame:863-TilLorenskog',
                            validity_conditions_or_valid_between=[
                                ValidityConditionsRelStructure(
                                    choice=[
                                        AvailabilityCondition(
                                            id='availability',
                                            version='any',
                                            from_date=XmlDateTime(2016, 1, 1, 0, 0, 0),
                                            to_date=XmlDateTime(2016, 12, 31, 0, 0, 0),
                                            valid_day_bits='0001001110011100011'
                                        ),
                                        ValidBetween(
                                            from_date=XmlDateTime(2016, 1, 1, 0, 0, 0),
                                            to_date=XmlDateTime(2016, 12, 31, 0, 0, 0)
                                        ),
                                    ]
                                ),
                            ],
                            version='any',
                            name=MultilingualString(
                                content=[
                                    'Rute for 2016',
                                ]
                            ),
                            default_mode=AllPublicTransportModesEnumeration.BUS,
                            booking_times=ContainedAvailabilityConditionsRelStructure(
                                availability_condition=[
                                    AvailabilityCondition(
                                        id='RUT:AvailabilityCondition:bookingTimes',
                                        version='any',
                                        description=MultilingualString(
                                            content=[
                                                'Åpningstider for bookingkontor',
                                            ]
                                        ),
                                        is_available=True,
                                        day_types=DayTypesRelStructure(
                                            day_type_ref_or_day_type_dummy=[
                                                DayTypeRef(
                                                    value='',
                                                    version='any',
                                                    ref='RUT:DayType:weekdays'
                                                ),
                                            ]
                                        ),
                                        timebands=TimebandsRelStructure(
                                            timeband_ref_or_timeband=[
                                                TimebandVersionedChildStructure(
                                                    id='RUT:Timeband:0700-1700',
                                                    version='any',
                                                    start_time_or_start_event=XmlTime(7, 0, 0, 0),
                                                    choice=[
                                                        XmlTime(17, 0, 0, 0),
                                                    ]
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            vehicle_journeys=JourneysInFrameRelStructure(
                                choice=[
                                    ServiceJourney(
                                        id='RUT:ServiceJourney:0863-TilLorenskog',
                                        version='any',
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    version='any',
                                                    ref='RUT:DayType:weekdays'
                                                ),
                                            ]
                                        ),
                                        journey_pattern_ref=JourneyPatternRef(
                                            value='',
                                            ref='RUT:JourneyPattern:863-TilLorenskog'
                                        ),
                                        choice=FlexibleLineRef(
                                            value='',
                                            ref='RUT:FlexibleLine:863'
                                        ),
                                        passing_times=TimetabledPassingTimesRelStructure(
                                            timetabled_passing_time=[
                                                TimetabledPassingTime(
                                                    id='RUT:ServiceJourney:0863-TilLorenskog_1',
                                                    version='any',
                                                    point_in_journey_pattern_ref=StopPointInJourneyPatternRef(
                                                        value='',
                                                        version='any',
                                                        ref='RUT:StopPointInJourneyPattern:ID-HANABORG-NORD-tilLorenskog'
                                                    )
                                                ),
                                                TimetabledPassingTime(
                                                    id='RUT:ServiceJourney:0863-TilLorenskog_2',
                                                    version='any',
                                                    point_in_journey_pattern_ref=StopPointInJourneyPatternRef(
                                                        value='',
                                                        version='any',
                                                        ref='RUT:StopPointInJourneyPattern:ID-HANABORG_ST-tilLorenskog'
                                                    ),
                                                    arrival_time=XmlTime(10, 15, 0, 0)
                                                ),
                                                TimetabledPassingTime(
                                                    id='RUT:ServiceJourney:0863-TilLorenskog_3',
                                                    version='any',
                                                    point_in_journey_pattern_ref=StopPointInJourneyPatternRef(
                                                        value='',
                                                        version='any',
                                                        ref='RUT:StopPointInJourneyPattern:ID-LORENSKOG-tilLorenskog'
                                                    ),
                                                    arrival_time=XmlTime(10, 20, 0, 0)
                                                ),
                                                TimetabledPassingTime(
                                                    id='RUT:ServiceJourney:0863-TilLorenskog_4',
                                                    version='any',
                                                    point_in_journey_pattern_ref=StopPointInJourneyPatternRef(
                                                        value='',
                                                        version='any',
                                                        ref='RUT:StopPointInJourneyPattern:ID-TRIADEN-tilLorenskog'
                                                    ),
                                                    arrival_time=XmlTime(10, 25, 0, 0)
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='RUT:ServiceJourney:0863-FraLorenskog',
                                        version='any',
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    version='any',
                                                    ref='RUT:DayType:weekdays'
                                                ),
                                            ]
                                        ),
                                        journey_pattern_ref=JourneyPatternRef(
                                            value='',
                                            ref='RUT:JourneyPattern:863-FraLorenskog'
                                        ),
                                        choice=FlexibleLineRef(
                                            value='',
                                            ref='RUT:FlexibleLine:863'
                                        ),
                                        passing_times=TimetabledPassingTimesRelStructure(
                                            timetabled_passing_time=[
                                                TimetabledPassingTime(
                                                    id='RUT:ServiceJourney:0863-FraLorenskog_01',
                                                    version='any',
                                                    point_in_journey_pattern_ref=StopPointInJourneyPatternRef(
                                                        value='',
                                                        version='any',
                                                        ref='RUT:StopPointInJourneyPattern:ID-TRIADEN-fraLorenskog'
                                                    ),
                                                    departure_time=XmlTime(12, 25, 0, 0)
                                                ),
                                                TimetabledPassingTime(
                                                    id='RUT:ServiceJourney:0863-FraLorenskog_02',
                                                    version='any',
                                                    point_in_journey_pattern_ref=StopPointInJourneyPatternRef(
                                                        value='',
                                                        version='any',
                                                        ref='RUT:StopPointInJourneyPattern:ID-LORENSKOG-fraLorenskog'
                                                    ),
                                                    departure_time=XmlTime(12, 30, 0, 0)
                                                ),
                                                TimetabledPassingTime(
                                                    id='RUT:ServiceJourney:0863-FraLorenskog_03',
                                                    version='any',
                                                    point_in_journey_pattern_ref=StopPointInJourneyPatternRef(
                                                        value='',
                                                        version='any',
                                                        ref='RUT:StopPointInJourneyPattern:ID-HANABORG_ST-fraLorenskog'
                                                    ),
                                                    departure_time=XmlTime(12, 35, 0, 0)
                                                ),
                                                TimetabledPassingTime(
                                                    id='RUT:ServiceJourney:0863-FraLorenskog_04',
                                                    version='any',
                                                    point_in_journey_pattern_ref=StopPointInJourneyPatternRef(
                                                        value='',
                                                        version='any',
                                                        ref='RUT:StopPointInJourneyPattern:ID-HANABORG-NORD-fraLorenskog'
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            journey_interchanges=JourneyInterchangesInFrameRelStructure(
                                service_journey_pattern_interchange_or_service_journey_interchange=[
                                    ServiceJourneyInterchange(
                                        id='RUT:ServiceJourneyInterchange:ID-HANABORG_ST-863-to-L1-A',
                                        version='any',
                                        description=MultilingualString(
                                            content=[
                                                '2Ø Tog mot Lillestrøm 1019',
                                            ]
                                        ),
                                        connection_ref=ConnectionRefStructure(
                                            value='',
                                            version='any',
                                            ref='RUT:Connection:ID-HANABORG-tilLorenskog-ID-TOG-L1-A'
                                        ),
                                        planned=True,
                                        guaranteed=False,
                                        advertised=True,
                                        controlled=False,
                                        standard_wait_time=XmlDuration("PT16M"),
                                        from_point_ref=ScheduledStopPointRefStructure(
                                            value='',
                                            version='any',
                                            ref='RUT:ScheduledStopPoint:ID-HANABORG_ST'
                                        ),
                                        to_point_ref=ScheduledStopPointRefStructure(
                                            value='',
                                            version='any',
                                            ref='RUT:ScheduledStopPoint:ID-HANABORG_ST'
                                        ),
                                        choice=[
                                            ServiceJourneyInterchangeVersionStructure.FromJourneyRef(
                                                value='',
                                                version='any',
                                                ref='RUT:ServiceJourney:0863-TilLorenskog'
                                            ),
                                            ServiceJourneyInterchangeVersionStructure.ToJourneyRef(
                                                value='',
                                                ref='NSB:ServiceJourney:L1-Spikkestad-1-ExternalRef'
                                            ),
                                        ]
                                    ),
                                    ServiceJourneyInterchange(
                                        id='RUT:ServiceJourneyInterchange:ID-HANABORG_ST-863-to-L1-B',
                                        version='any',
                                        description=MultilingualString(
                                            content=[
                                                '2Ø Tog mot Lillestrøm 1031',
                                            ]
                                        ),
                                        connection_ref=ConnectionRefStructure(
                                            value='',
                                            version='any',
                                            ref='RUT:Connection:ID-HANABORG-tilLorenskog-ID-TOG-L1-B'
                                        ),
                                        planned=True,
                                        guaranteed=False,
                                        advertised=True,
                                        controlled=False,
                                        standard_wait_time=XmlDuration("PT16M"),
                                        from_point_ref=ScheduledStopPointRefStructure(
                                            value='',
                                            version='any',
                                            ref='RUT:ScheduledStopPoint:ID-HANABORG_ST'
                                        ),
                                        to_point_ref=ScheduledStopPointRefStructure(
                                            value='',
                                            version='any',
                                            ref='RUT:ScheduledStopPoint:ID-HANABORG_ST'
                                        ),
                                        choice=[
                                            ServiceJourneyInterchangeVersionStructure.FromJourneyRef(
                                                value='',
                                                version='any',
                                                ref='RUT:ServiceJourney:0863-TilLorenskog'
                                            ),
                                            ServiceJourneyInterchangeVersionStructure.ToJourneyRef(
                                                value='',
                                                ref='NSB:ServiceJourney:L1-Lillestrom-1-ExtenalRef'
                                            ),
                                        ]
                                    ),
                                    ServiceJourneyInterchange(
                                        id='RUT:ServiceJourneyInterchange:ID-HANABORG_ST-863-to-L1-C',
                                        version='any',
                                        description=MultilingualString(
                                            content=[
                                                '2Ø Tog fra Oslo 1219',
                                            ]
                                        ),
                                        connection_ref=ConnectionRefStructure(
                                            value='',
                                            version='any',
                                            ref='RUT:Connection:ID-HANABORG-fraLorenskog-ID-TOG-L1-C'
                                        ),
                                        planned=True,
                                        guaranteed=False,
                                        advertised=True,
                                        controlled=False,
                                        standard_wait_time=XmlDuration("PT16M"),
                                        from_point_ref=ScheduledStopPointRefStructure(
                                            value='',
                                            version='any',
                                            ref='RUT:ScheduledStopPoint:ID-HANABORG_ST'
                                        ),
                                        to_point_ref=ScheduledStopPointRefStructure(
                                            value='',
                                            version='any',
                                            ref='RUT:ScheduledStopPoint:ID-HANABORG_ST'
                                        ),
                                        choice=[
                                            ServiceJourneyInterchangeVersionStructure.FromJourneyRef(
                                                value='',
                                                version='any',
                                                ref='RUT:ServiceJourney:0863-FraLorenskog'
                                            ),
                                            ServiceJourneyInterchangeVersionStructure.ToJourneyRef(
                                                value='',
                                                ref='NSB:ServiceJourney:L1-Lillestrom-2-ExtenalRef'
                                            ),
                                        ]
                                    ),
                                    ServiceJourneyInterchange(
                                        id='RUT:ServiceJourneyInterchange:ID-HANABORG_ST-863-to-L1-D',
                                        version='any',
                                        description=MultilingualString(
                                            content=[
                                                '2Ø Tog fra Lillestrøm 1231',
                                            ]
                                        ),
                                        connection_ref=ConnectionRefStructure(
                                            value='',
                                            version='any',
                                            ref='RUT:Connection:ID-HANABORG-fraLorenskog-ID-TOG-L1-D'
                                        ),
                                        planned=True,
                                        guaranteed=False,
                                        advertised=True,
                                        controlled=False,
                                        standard_wait_time=XmlDuration("PT4M"),
                                        from_point_ref=ScheduledStopPointRefStructure(
                                            value='',
                                            version='any',
                                            ref='RUT:ScheduledStopPoint:ID-HANABORG_ST'
                                        ),
                                        to_point_ref=ScheduledStopPointRefStructure(
                                            value='',
                                            version='any',
                                            ref='RUT:ScheduledStopPoint:ID-HANABORG_ST'
                                        ),
                                        choice=[
                                            ServiceJourneyInterchangeVersionStructure.FromJourneyRef(
                                                value='',
                                                version='any',
                                                ref='RUT:ServiceJourney:0863-FraLorenskog'
                                            ),
                                            ServiceJourneyInterchangeVersionStructure.ToJourneyRef(
                                                value='',
                                                ref='NSB:ServiceJourney:L1-Spikkestad-2-ExtenalRef'
                                            ),
                                        ]
                                    ),
                                    ServiceJourneyInterchange(
                                        id='RUT:ServiceJourneyInterchange:ID-LORENSKOG-863-to-401-A',
                                        version='any',
                                        description=MultilingualString(
                                            content=[
                                                '2Ø Buss 401 mot Oslo 1022',
                                            ]
                                        ),
                                        connection_ref=ConnectionRefStructure(
                                            value='',
                                            version='any',
                                            ref='RUT:Connection:ID-LORENSKOG-tilLorenskog-ID-BUSS-401-A'
                                        ),
                                        planned=True,
                                        guaranteed=False,
                                        advertised=True,
                                        controlled=False,
                                        standard_wait_time=XmlDuration("PT2M"),
                                        from_point_ref=ScheduledStopPointRefStructure(
                                            value='',
                                            version='any',
                                            ref='RUT:ScheduledStopPoint:ID-LORENSKOG'
                                        ),
                                        to_point_ref=ScheduledStopPointRefStructure(
                                            value='',
                                            version='any',
                                            ref='RUT:ScheduledStopPoint:ID-LORENSKOG'
                                        ),
                                        choice=[
                                            ServiceJourneyInterchangeVersionStructure.FromJourneyRef(
                                                value='',
                                                version='any',
                                                ref='RUT:ServiceJourney:0863-TilLorenskog'
                                            ),
                                            ServiceJourneyInterchangeVersionStructure.ToJourneyRef(
                                                value='',
                                                ref='RUT:ServiceJourney:401-Oslo-1-ExtenalRef'
                                            ),
                                        ]
                                    ),
                                    ServiceJourneyInterchange(
                                        id='RUT:ServiceJourneyInterchange:ID-LORENSKOG-863-to-401-B',
                                        version='any',
                                        description=MultilingualString(
                                            content=[
                                                '2Ø Buss 401 mot Oslo 1022',
                                            ]
                                        ),
                                        connection_ref=ConnectionRefStructure(
                                            value='',
                                            version='any',
                                            ref='RUT:Connection:ID-LORENSKOG-tilLorenskog-ID-BUSS-401-B'
                                        ),
                                        planned=True,
                                        guaranteed=False,
                                        advertised=True,
                                        controlled=False,
                                        standard_wait_time=XmlDuration("PT4M"),
                                        from_point_ref=ScheduledStopPointRefStructure(
                                            value='',
                                            version='any',
                                            ref='RUT:ScheduledStopPoint:ID-LORENSKOG'
                                        ),
                                        to_point_ref=ScheduledStopPointRefStructure(
                                            value='',
                                            version='any',
                                            ref='RUT:ScheduledStopPoint:ID-LORENSKOG'
                                        ),
                                        choice=[
                                            ServiceJourneyInterchangeVersionStructure.FromJourneyRef(
                                                value='',
                                                version='any',
                                                ref='RUT:ServiceJourney:0863-TilLorenskog'
                                            ),
                                            ServiceJourneyInterchangeVersionStructure.ToJourneyRef(
                                                value='',
                                                ref='RUT:ServiceJourney:401-Lillestrom-1-ExtenalRef'
                                            ),
                                        ]
                                    ),
                                    ServiceJourneyInterchange(
                                        id='RUT:ServiceJourneyInterchange:ID-LORENSKOG-863-to-401-C',
                                        version='any',
                                        description=MultilingualString(
                                            content=[
                                                '2Ø Buss 401 fra Oslo 1224',
                                            ]
                                        ),
                                        connection_ref=ConnectionRefStructure(
                                            value='',
                                            version='any',
                                            ref='RUT:Connection:ID-LORENSKOG-fraLorenskog-ID-BUSS-401-C'
                                        ),
                                        planned=True,
                                        guaranteed=False,
                                        advertised=True,
                                        controlled=False,
                                        standard_wait_time=XmlDuration("PT6M"),
                                        from_point_ref=ScheduledStopPointRefStructure(
                                            value='',
                                            version='any',
                                            ref='RUT:ScheduledStopPoint:ID-LORENSKOG'
                                        ),
                                        to_point_ref=ScheduledStopPointRefStructure(
                                            value='',
                                            version='any',
                                            ref='RUT:ScheduledStopPoint:ID-LORENSKOG'
                                        ),
                                        choice=[
                                            ServiceJourneyInterchangeVersionStructure.FromJourneyRef(
                                                value='',
                                                version='any',
                                                ref='RUT:ServiceJourney:0863-TilLorenskog'
                                            ),
                                            ServiceJourneyInterchangeVersionStructure.ToJourneyRef(
                                                value='',
                                                ref='RUT:ServiceJourney:401-Lillestrom-1-ExtenalRef'
                                            ),
                                        ]
                                    ),
                                    ServiceJourneyInterchange(
                                        id='RUT:ServiceJourneyInterchange:ID-LORENSKOG-863-to-401-D',
                                        version='any',
                                        description=MultilingualString(
                                            content=[
                                                '2Ø Buss 401 fra Lillestrøm 1222',
                                            ]
                                        ),
                                        connection_ref=ConnectionRefStructure(
                                            value='',
                                            version='any',
                                            ref='RUT:Connection:ID-LORENSKOG-fraLorenskog-ID-BUSS-401-D'
                                        ),
                                        planned=True,
                                        guaranteed=False,
                                        advertised=True,
                                        controlled=False,
                                        standard_wait_time=XmlDuration("PT8M"),
                                        from_point_ref=ScheduledStopPointRefStructure(
                                            value='',
                                            version='any',
                                            ref='RUT:ScheduledStopPoint:ID-LORENSKOG'
                                        ),
                                        to_point_ref=ScheduledStopPointRefStructure(
                                            value='',
                                            version='any',
                                            ref='RUT:ScheduledStopPoint:ID-LORENSKOG'
                                        ),
                                        choice=[
                                            ServiceJourneyInterchangeVersionStructure.FromJourneyRef(
                                                value='',
                                                version='any',
                                                ref='RUT:ServiceJourney:0863-TilLorenskog'
                                            ),
                                            ServiceJourneyInterchangeVersionStructure.ToJourneyRef(
                                                value='',
                                                ref='RUT:ServiceJourney:401-Oslo-2-ExtenalRef'
                                            ),
                                        ]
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
