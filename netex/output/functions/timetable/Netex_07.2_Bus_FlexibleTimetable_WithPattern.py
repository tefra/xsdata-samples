from decimal import Decimal
from netex.models.all_public_transport_modes_enumeration import AllPublicTransportModesEnumeration
from netex.models.arrival_structure import ArrivalStructure
from netex.models.authority_ref import AuthorityRef
from netex.models.block_ref import BlockRef
from netex.models.booking_access_enumeration import BookingAccessEnumeration
from netex.models.booking_method_enumeration import BookingMethodEnumeration
from netex.models.bus_submode import BusSubmode
from netex.models.bus_submode_enumeration import BusSubmodeEnumeration
from netex.models.call import Call
from netex.models.calls_rel_structure import CallsRelStructure
from netex.models.codespace import Codespace
from netex.models.codespace_ref_structure import CodespaceRefStructure
from netex.models.codespaces_rel_structure import CodespacesRelStructure
from netex.models.contained_availability_conditions_rel_structure import ContainedAvailabilityConditionsRelStructure
from netex.models.contract import Contract
from netex.models.contract_type_enumeration import ContractTypeEnumeration
from netex.models.contracts_in_frame_rel_structure import ContractsInFrameRelStructure
from netex.models.data_objects_rel_structure import DataObjectsRelStructure
from netex.models.day_of_week_enumeration import DayOfWeekEnumeration
from netex.models.day_type_ref import DayTypeRef
from netex.models.day_type_refs_rel_structure import DayTypeRefsRelStructure
from netex.models.day_types_in_frame_rel_structure import DayTypesInFrameRelStructure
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
from netex.models.entity_in_version_structure import TimebandVersionedChildStructure
from netex.models.entity_in_version_structure import TimebandsRelStructure
from netex.models.entity_in_version_structure import ValidityConditionsRelStructure
from netex.models.exterior import Exterior
from netex.models.flexible_area import FlexibleArea
from netex.models.flexible_areas_group_areas import FlexibleAreasGroupAreas
from netex.models.flexible_line import FlexibleLine
from netex.models.flexible_line_ref import FlexibleLineRef
from netex.models.flexible_line_type_enumeration import FlexibleLineTypeEnumeration
from netex.models.flexible_line_version_structure import FlexibleLineVersionStructure
from netex.models.flexible_link_properties import FlexibleLinkProperties
from netex.models.flexible_link_properties_rel_structure import FlexibleLinkPropertiesRelStructure
from netex.models.flexible_point_properties import FlexiblePointProperties
from netex.models.flexible_point_properties_rel_structure import FlexiblePointPropertiesRelStructure
from netex.models.flexible_service_properties import FlexibleServiceProperties
from netex.models.flexible_service_properties_version_structure import FlexibleServicePropertiesVersionStructure
from netex.models.flexible_stop_assignment import FlexibleStopAssignment
from netex.models.flexible_stop_place import FlexibleStopPlace
from netex.models.flexible_stop_place_ref import FlexibleStopPlaceRef
from netex.models.flexible_stop_places_in_frame_rel_structure import FlexibleStopPlacesInFrameRelStructure
from netex.models.general_version_frame_structure import CompositeFrame
from netex.models.general_version_frame_structure import FramesRelStructure
from netex.models.holiday_type_enumeration import HolidayTypeEnumeration
from netex.models.journey_accounting import JourneyAccounting
from netex.models.journey_accounting_enumeration import JourneyAccountingEnumeration
from netex.models.journey_accountings_rel_structure import JourneyAccountingsRelStructure
from netex.models.journey_pattern_refs_rel_structure import JourneyPatternRefsRelStructure
from netex.models.journey_pattern_run_time import JourneyPatternRunTime
from netex.models.journey_pattern_run_times_rel_structure import JourneyPatternRunTimesRelStructure
from netex.models.journey_pattern_view import JourneyPatternView
from netex.models.journey_patterns_in_frame_rel_structure import JourneyPatternsInFrameRelStructure
from netex.models.journeys_in_frame_rel_structure import JourneysInFrameRelStructure
from netex.models.line_ref import LineRef
from netex.models.line_view import LineView
from netex.models.linear_ring import LinearRing
from netex.models.lines_in_frame_rel_structure import LinesInFrameRelStructure
from netex.models.links_in_journey_pattern_rel_structure import LinksInJourneyPatternRelStructure
from netex.models.location_structure_2 import LocationStructure2
from netex.models.multilingual_string import MultilingualString
from netex.models.name_of_class import NameOfClass
from netex.models.name_of_class_timing_point_ref_structure_type import NameOfClassTimingPointRefStructureType
from netex.models.network_frame_topic_structure import NetworkFrameTopicStructure
from netex.models.notice import Notice
from netex.models.notices_in_frame_rel_structure import NoticesInFrameRelStructure
from netex.models.onward_timing_link_view import OnwardTimingLinkView
from netex.models.organisation_ref import OrganisationRef
from netex.models.organisation_refs_rel_structure import OrganisationRefsRelStructure
from netex.models.participant_ref import ParticipantRef
from netex.models.point_on_route import PointOnRoute
from netex.models.point_on_route_ref import PointOnRouteRef
from netex.models.points_in_journey_pattern_rel_structure import PointsInJourneyPatternRelStructure
from netex.models.points_on_route_rel_structure import PointsOnRouteRelStructure
from netex.models.polygon import Polygon
from netex.models.pos import Pos
from netex.models.properties_of_day_rel_structure import PropertiesOfDayRelStructure
from netex.models.property_of_day import PropertyOfDay
from netex.models.public_code_structure import PublicCodeStructure
from netex.models.publication_delivery import PublicationDelivery
from netex.models.publication_request_structure import PublicationRequestStructure
from netex.models.resource_frame import ResourceFrame
from netex.models.route import Route
from netex.models.route_link import RouteLink
from netex.models.route_link_ref import RouteLinkRef
from netex.models.route_links_in_frame_rel_structure import RouteLinksInFrameRelStructure
from netex.models.route_point import RoutePoint
from netex.models.route_point_ref import RoutePointRef
from netex.models.route_point_ref_structure import RoutePointRefStructure
from netex.models.route_points_in_frame_rel_structure import RoutePointsInFrameRelStructure
from netex.models.route_ref import RouteRef
from netex.models.route_ref_structure import RouteRefStructure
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
from netex.models.service_link_ref_structure import ServiceLinkRefStructure
from netex.models.service_links_in_frame_rel_structure import ServiceLinksInFrameRelStructure
from netex.models.service_links_in_journey_pattern_rel_structure import ServiceLinksInJourneyPatternRelStructure
from netex.models.service_pattern import ServicePattern
from netex.models.service_pattern_ref import ServicePatternRef
from netex.models.service_patterns_in_frame_rel_structure import ServicePatternsInFrameRelStructure
from netex.models.simple_point_version_structure import SimplePointVersionStructure
from netex.models.site_frame import SiteFrame
from netex.models.stop_assignments_in_frame_rel_structure import StopAssignmentsInFrameRelStructure
from netex.models.stop_point_in_journey_pattern import StopPointInJourneyPattern
from netex.models.stop_point_in_journey_pattern_ref import StopPointInJourneyPatternRef
from netex.models.stop_points_in_journey_pattern_rel_structure import StopPointsInJourneyPatternRelStructure
from netex.models.stop_type_enumeration import StopTypeEnumeration
from netex.models.supply_contract_ref import SupplyContractRef
from netex.models.timetable_frame import TimetableFrame
from netex.models.timetable_frame_ref import TimetableFrameRef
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
from netex.models.topic_temporal_scope_group_selection_validity_conditions import TopicTemporalScopeGroupSelectionValidityConditions
from netex.models.transport_submode import TransportSubmode
from netex.models.type_of_flexible_service import TypeOfFlexibleService
from netex.models.type_of_flexible_service_ref import TypeOfFlexibleServiceRef
from netex.models.types_of_value_in_frame_rel_structure import TypesOfValueInFrameRelStructure
from netex.models.types_of_value_rel_structure import TypesOfValueRelStructure
from netex.models.value_set import ValueSet
from netex.models.vehicle_journey_run_time import VehicleJourneyRunTime
from netex.models.vehicle_journey_run_times_rel_structure import VehicleJourneyRunTimesRelStructure
from netex.models.version_frame_defaults_structure import VersionFrameDefaultsStructure
from netex.models.via_versioned_child_structure import ViaVersionedChildStructure
from netex.models.vias_rel_structure import ViasRelStructure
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
            'Example  of simple flexible timetable  , zones and sequence   \n\t\n1. OVERVIEW\n============\n\n   The servIce has one zones  T.\n \tAll journeys go via stop A and B.\n \t\n\tThere are on demand services between specified start and end time.\n\t\t\n\t\t   9 to 5 Monday to Friday.\n\t   Booking starts 8 to 12: 1 to 4:30\n \t\t\t\t\t\t\t\t\t\t\n  There are two journesy scheduled for And B at specific times.\n\n==================================\n2. DETAILS\n\n FLEXIBLE LINE  mybus:FL_24\n\t\thas booking  and references one flexible stop places\n\nFLEXIBLE STOP PLACES defines  geometry of the FLEIXBLE zones  \n\t\ta)   FLEXIBLE STOP PLAcE: mybus:fsp_Tau\t\t\t\t\t \n\t\t\t\t with a two FLEXIBLE STOP AREAs     \t\n\t\t\t\t\t :mybus:fa_Tau_01\n\t\t\t \t :mybus:fa_Tau_02\n\nThere are just two    SERVICE JOURNEYs in the timetable  for LINE 24\n\n     (i)  SERVICE JOURNEY hde:sj_24o@01         \n             Departs 14:00             \n             has FLEXIBLE SERVICE PROPERTIES\n\n     (ii)  SERVICE JOURNEY hde:sj_24o@02     \n             Departs 15:00            \n          has FLEXIBLE SERVICE PROPERTIES\n\nSCHEDULED STOP POINTs\n\t    A)   mybus:ssp_001  Alpha\t\t\tFixed\t\t\t \n\t\tB)  mybus:ssp_002   Bravo\t\t\tFixed \t\t\t\t \n\t\tC)  mybus:ssp_077\t Charley=Tau    Zone\n\nSERVICE LINKS\n\t\t\tSERVICE LINK :\tA\t\t - B     \tmybus:SSP_001+SSP_002  \n\t\t\tSERVICE LINK :\tB\t\t - C\t\tmybus:SSP_002+SSP_077\n\n\nThere is a single SERVICE  PATTERN  has  three STOP POINTs IN JOURNEY PATTERN referencing the  three SCHEDULED STOP POINTs  \n which are connected by two      SERVICE LINKs   .\n \n SERVICE PATTERN:  ServicePattern:svp_24o  follows  SERVICE JOURNEY PATTERN:  ServiceJourneyPattern:sjp_24o\n\t1 A STOP POINT IN JOURNEY PATTERN\t hde:spip_24o@01\n\t\tSCHEDULED STOP POINT:  A  mybus:SSP_001  \n\t\tSERVICE LINK :\tA\t\t - B     \tmybus:SSP_001+SSP_002 \n\t2 B  STOP POINT IN JOURNEY PATTERN \t hde:spip_24o@02\n\t\tSCHEDULED STOP POINT: B     mybus:SSP_002\n\t\tSERVICE LINK :\tB\t\t - C\t\tmybus:SSP_002+SSP_077\n\t3 C  STOP POINT IN JOURNEY PATTERN \t hde:spip_24o@03\n\t\tSCHEDULED STOP POINT:   C   mybus:SSP_077\n \n \n   \nA COMPOSITE FRAME is used to group the component FRAMEs\n \n   - It has a VALIDITY CONDITION  that specifies it is valid from Sept to Matrch.\n\n\t\tA SERVICE  FRAME is used to contain the STOP POINT  elements   LINE, etc.\n\t\tA TIMETABLE FRAME is used to contain  the SERVICE JOURNEY   elements \n \n\t\t\t a SERVICE CALENDAR FRAMEb\tA SERVICE CALENDAR FRAME is used to contain the DAY TYPEs etc.\n\nThe Calendar is shown coded as\n      Compact : OPERATING DAYs are assumed for each calendar date within the period of the calendar.\n\t\n\t',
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
                        ResourceFrame(
                            id='mybus:svf_24',
                            version='1',
                            name=MultilingualString(
                                content=[
                                    'ValueSet for TypeOfFlexibleService',
                                ]
                            ),
                            contracts=ContractsInFrameRelStructure(
                                contract=[
                                    Contract(
                                        id='mytim:con_0123',
                                        version='any',
                                        contract_type=ContractTypeEnumeration.FORMAL,
                                        contractees=OrganisationRefsRelStructure(
                                            organisation_ref_dummy_or_other_organisation_ref_or_transport_organisation_ref=[
                                                AuthorityRef(
                                                    value='',
                                                    ref='acs:Transport_Region_Omega',
                                                    version_ref='any'
                                                ),
                                            ]
                                        ),
                                        contractors=OrganisationRefsRelStructure(
                                            organisation_ref_dummy_or_other_organisation_ref_or_transport_organisation_ref=[
                                                OrganisationRef(
                                                    value='',
                                                    ref='acs:ACS',
                                                    version_ref='any'
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            types_of_value=TypesOfValueInFrameRelStructure(
                                choice=[
                                    ValueSet(
                                        name_of_class_attribute=NameOfClass.TYPE_OF_FLEXIBLE_SERVICE,
                                        id='myvalueset',
                                        version='any',
                                        values=TypesOfValueRelStructure(
                                            type_of_value_or_type_of_entity=[
                                                TypeOfFlexibleService(
                                                    id='myfs',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'My Flexible Service',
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
                            id='mybus:svf_24',
                            version='1',
                            name=MultilingualString(
                                content=[
                                    'Stops for Winter timetable for Flexible Route 12 ',
                                ]
                            ),
                            flexible_stop_places=FlexibleStopPlacesInFrameRelStructure(
                                flexible_stop_place=[
                                    FlexibleStopPlace(
                                        id='mybus:fsp_Tau',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Flexible Zone Tau',
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            content=[
                                                'Tau',
                                            ]
                                        ),
                                        description=MultilingualString(
                                            content=[
                                                'Area around Beta ville',
                                            ]
                                        ),
                                        centroid=SimplePointVersionStructure(
                                            location=LocationStructure2(
                                                longitude=Decimal('53.0000'),
                                                latitude=Decimal('0.1000')
                                            )
                                        ),
                                        areas=FlexibleAreasGroupAreas(
                                            choice=[
                                                FlexibleArea(
                                                    id='mybus:fa_Tau_01',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'ZONE Tau    Area 1 -   ',
                                                        ]
                                                    ),
                                                    short_name=MultilingualString(
                                                        content=[
                                                            'Sigma 1',
                                                        ]
                                                    ),
                                                    centroid=SimplePointVersionStructure(
                                                        location=LocationStructure2(
                                                            pos=Pos(
                                                                value=[
                                                                    12345.76,
                                                                ]
                                                            ),
                                                            precision=Decimal(12)
                                                        )
                                                    ),
                                                    polygon_or_multi_surface=Polygon(
                                                        id='b1234',
                                                        srs_name='wgs84',
                                                        exterior=Exterior(
                                                            linear_ring=LinearRing(
                                                                pos_or_point_property_or_pos_list=[
                                                                    Pos(
                                                                        value=[
                                                                            12355.78,
                                                                        ]
                                                                    ),
                                                                    Pos(
                                                                        value=[
                                                                            12355.76,
                                                                        ]
                                                                    ),
                                                                    Pos(
                                                                        value=[
                                                                            12356.88,
                                                                        ]
                                                                    ),
                                                                    Pos(
                                                                        value=[
                                                                            12356.18,
                                                                        ]
                                                                    ),
                                                                ]
                                                            )
                                                        )
                                                    ),
                                                    transport_mode=AllPublicTransportModesEnumeration.BUS,
                                                    boarding_use=True,
                                                    alighting_use=True
                                                ),
                                                FlexibleArea(
                                                    id='mybus:fa_Tau_02',
                                                    version='any',
                                                    name=MultilingualString(
                                                        content=[
                                                            'ZONE Tau    Area 2 -   ',
                                                        ]
                                                    ),
                                                    short_name=MultilingualString(
                                                        content=[
                                                            'Sigma 2',
                                                        ]
                                                    ),
                                                    centroid=SimplePointVersionStructure(
                                                        location=LocationStructure2(
                                                            pos=Pos(
                                                                value=[
                                                                    12345.76,
                                                                ]
                                                            ),
                                                            precision=Decimal(12)
                                                        )
                                                    ),
                                                    polygon_or_multi_surface=Polygon(
                                                        id='c1234',
                                                        srs_name='wgs84',
                                                        exterior=Exterior(
                                                            linear_ring=LinearRing(
                                                                pos_or_point_property_or_pos_list=[
                                                                    Pos(
                                                                        value=[
                                                                            12356.77,
                                                                        ]
                                                                    ),
                                                                    Pos(
                                                                        value=[
                                                                            12357.75,
                                                                        ]
                                                                    ),
                                                                    Pos(
                                                                        value=[
                                                                            12357.88,
                                                                        ]
                                                                    ),
                                                                    Pos(
                                                                        value=[
                                                                            12356.18,
                                                                        ]
                                                                    ),
                                                                    Pos(
                                                                        value=[
                                                                            12354.18,
                                                                        ]
                                                                    ),
                                                                ]
                                                            )
                                                        )
                                                    ),
                                                    transport_mode=AllPublicTransportModesEnumeration.BUS,
                                                    boarding_use=True,
                                                    alighting_use=True
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            )
                        ),
                        ServiceFrame(
                            id='mybus:svf_24',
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
                                                'To Alpha',
                                            ]
                                        )
                                    ),
                                    Direction(
                                        id='mybus:DR_Southbound',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'To Tau ',
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            route_points=RoutePointsInFrameRelStructure(
                                route_point=[
                                    RoutePoint(
                                        id='mybus:RP_001',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Alpha  ',
                                            ]
                                        )
                                    ),
                                    RoutePoint(
                                        id='mybus:RP_002',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Beta  ',
                                            ]
                                        )
                                    ),
                                    RoutePoint(
                                        id='mybus:RP_077',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Charley  ',
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            route_links=RouteLinksInFrameRelStructure(
                                route_link=[
                                    RouteLink(
                                        id='mybus:RP_001+RP_002',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Alpha to Bravo',
                                            ]
                                        ),
                                        from_point_ref=RoutePointRefStructure(
                                            value='',
                                            version='any',
                                            ref='mybus:RP_001'
                                        ),
                                        to_point_ref=RoutePointRefStructure(
                                            value='',
                                            version='any',
                                            ref='mybus:RP_002'
                                        )
                                    ),
                                    RouteLink(
                                        id='mybus:RP_002+RP_077',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Bravo to ',
                                            ]
                                        ),
                                        from_point_ref=RoutePointRefStructure(
                                            value='',
                                            version='any',
                                            ref='mybus:RP_002'
                                        ),
                                        to_point_ref=RoutePointRefStructure(
                                            value='',
                                            version='any',
                                            ref='mybus:RP_077'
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
                                                'Line 24 Alpha to Charley   ',
                                            ]
                                        ),
                                        direction_type=DirectionType(

                                        ),
                                        direction_ref=DirectionRef(
                                            value='',
                                            version='any',
                                            ref='mybus:DR_Westbound'
                                        ),
                                        points_in_sequence=PointsOnRouteRelStructure(
                                            point_on_route=[
                                                PointOnRoute(
                                                    id='mybus:RT_24o@01',
                                                    version='any',
                                                    order=1,
                                                    choice_1=RoutePointRef(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:RP_001'
                                                    )
                                                ),
                                                PointOnRoute(
                                                    id='mybus:RT_24o@02',
                                                    version='any',
                                                    order=2,
                                                    choice_1=RoutePointRef(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:RP_002'
                                                    )
                                                ),
                                                PointOnRoute(
                                                    id='mybus:RT_24o@03',
                                                    version='any',
                                                    order=3,
                                                    choice_1=RoutePointRef(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:RP_077'
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            flexible_point_properties=FlexiblePointPropertiesRelStructure(
                                flexible_point_properties=[
                                    FlexiblePointProperties(
                                        id='mybus:RP_077',
                                        version='any',
                                        choice=PointOnRouteRef(
                                            value='',
                                            version='any',
                                            ref='mybus:RT_24o@03',
                                            order=3
                                        ),
                                        point_standing_for_azone=True
                                    ),
                                ]
                            ),
                            flexible_link_properties=FlexibleLinkPropertiesRelStructure(
                                flexible_link_properties=[
                                    FlexibleLinkProperties(
                                        id='mybus:RP_002+RP_077',
                                        version='any',
                                        link_ref_or_infrastructure_link_ref_or_generic_path_link_ref=RouteLinkRef(
                                            value='',
                                            version='any',
                                            ref='mybus:RP_002+RP_077'
                                        ),
                                        may_be_skipped=True,
                                        on_main_route=False,
                                        unscheduled_path=True
                                    ),
                                ]
                            ),
                            lines=LinesInFrameRelStructure(
                                line_dummy=[
                                    FlexibleLine(
                                        id='mybus:FL_24',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Line 24 Alpha  to Tau FLEXIBLE SERVICE ',
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            content=[
                                                'Line 24',
                                            ]
                                        ),
                                        transport_mode=AllPublicTransportModesEnumeration.BUS,
                                        transport_submode=TransportSubmode(
                                            choice=BusSubmode(
                                                value=BusSubmodeEnumeration.DEMAND_AND_RESPONSE_BUS
                                            )
                                        ),
                                        public_code=PublicCodeStructure(
                                            value='24'
                                        ),
                                        flexible_line_type=FlexibleLineTypeEnumeration.MIXED_FLEXIBLE_AND_FIXED,
                                        choice=[
                                            BookingAccessEnumeration.PUBLIC,
                                            XmlTime(16, 30, 0, 0),
                                            FlexibleLineVersionStructure.MinimumBookingPeriod(
                                                value=XmlDuration("PT30M")
                                            ),
                                        ]
                                    ),
                                ]
                            ),
                            destination_displays=DestinationDisplaysInFrameRelStructure(
                                destination_display=[
                                    DestinationDisplay(
                                        id='mybus:DST_Alpha',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Alpha',
                                            ]
                                        ),
                                        short_name=MultilingualString(
                                            content=[
                                                'Alpha',
                                            ]
                                        ),
                                        public_code=PublicCodeStructure(
                                            value='Alpha'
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
                                                'Alpha  ',
                                            ]
                                        ),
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
                                                'Tau',
                                            ]
                                        ),
                                        location=LocationStructure2(
                                            longitude=Decimal('53.3000'),
                                            latitude=Decimal('0.3000')
                                        ),
                                        public_code=PublicCodeStructure(
                                            value='CHAS'
                                        ),
                                        vehicle_modes=[
                                            AllPublicTransportModesEnumeration.BUS,
                                        ]
                                    ),
                                ]
                            ),
                            service_links=ServiceLinksInFrameRelStructure(
                                service_link=[
                                    ServiceLink(
                                        id='mybus:SSP_001+SSP_002',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Alpha to Bravo',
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
                                        id='mybus:SSP_002+SSP_077',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Bravo to ',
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
                                                    id='hde:spijp_24o@01',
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
                                                        ref='mybus:SSP_001+SSP_002'
                                                    ),
                                                    for_alighting=False
                                                ),
                                                StopPointInJourneyPattern(
                                                    id='hde:spijp_24o@02',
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
                                                        ref='mybus:SSP_002+SSP_077'
                                                    )
                                                ),
                                                StopPointInJourneyPattern(
                                                    id='hde:spijp_24o@03',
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
                                                    id='hde:slijp_24o@01',
                                                    version='any',
                                                    order=1,
                                                    service_link_ref=ServiceLinkRef(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:SSP_001+SSP_002'
                                                    )
                                                ),
                                                ServiceLinkInJourneyPattern(
                                                    id='hde:slijp_24o@02',
                                                    version='any',
                                                    order=2,
                                                    service_link_ref=ServiceLinkRef(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:SSP_002+SSP_077'
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            stop_assignments=StopAssignmentsInFrameRelStructure(
                                stop_assignment_or_passenger_boarding_position_assignment_dummy=[
                                    FlexibleStopAssignment(
                                        id='hde:fsa_SSP_077+fsp_Sigma',
                                        version='any',
                                        description=MultilingualString(
                                            lang='en',
                                            content=[
                                                'Assigns Charley to Tau Zone ',
                                            ]
                                        ),
                                        order=1,
                                        fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point=ScheduledStopPointRef(
                                            value='',
                                            version='any',
                                            ref='mybus:SSP_077'
                                        ),
                                        flexible_stop_place_ref=FlexibleStopPlaceRef(
                                            value='',
                                            version='any',
                                            ref='mybus:fsp_Tau'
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
                                        id='mybus:SSP_001+SSP_077',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Overall timing Alpha  to  Charley reen',
                                            ]
                                        ),
                                        from_point_ref=TimingPointRefStructure(
                                            value='',
                                            name_of_ref_class=NameOfClassTimingPointRefStructureType.SCHEDULED_STOP_POINT,
                                            version='any',
                                            ref='mybus:SSP_001'
                                        ),
                                        to_point_ref=TimingPointRefStructure(
                                            value='',
                                            name_of_ref_class=NameOfClassTimingPointRefStructureType.SCHEDULED_STOP_POINT,
                                            version='any',
                                            ref='mybus:SSP_077'
                                        )
                                    ),
                                    TimingLink(
                                        id='mybus:SSP_001+SSP_001_t1',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'After Alpha   t1',
                                            ]
                                        ),
                                        from_point_ref=TimingPointRefStructure(
                                            value='',
                                            name_of_ref_class=NameOfClassTimingPointRefStructureType.SCHEDULED_STOP_POINT,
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
                                        id='mybus:SSP_001_t1+SSP_001_t2',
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
                                        id='mybus:SSP_001_t2+SSP_002',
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
                                        to_point_ref=TimingPointRefStructure(
                                            value='',
                                            name_of_ref_class=NameOfClassTimingPointRefStructureType.SCHEDULED_STOP_POINT,
                                            version='any',
                                            ref='mybus:SSP_002'
                                        )
                                    ),
                                    TimingLink(
                                        id='mybus:SSP_002+SSP_002_t3',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'Bravo to After Bravo t1',
                                            ]
                                        ),
                                        from_point_ref=TimingPointRefStructure(
                                            value='',
                                            name_of_ref_class=NameOfClassTimingPointRefStructureType.SCHEDULED_STOP_POINT,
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
                                        id='mybus:SSP_002_t3+SSP_077',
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
                                        to_point_ref=TimingPointRefStructure(
                                            value='',
                                            name_of_ref_class=NameOfClassTimingPointRefStructureType.SCHEDULED_STOP_POINT,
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
                                                    id='hde:tpijp_24o@01',
                                                    version='any',
                                                    order=1,
                                                    choice_1=TimingPointRef(
                                                        value='',
                                                        name_of_ref_class=NameOfClassTimingPointRefStructureType.SCHEDULED_STOP_POINT,
                                                        version='any',
                                                        ref='mybus:SSP_001'
                                                    ),
                                                    onward_timing_link_ref=TimingLinkRefStructure(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:SSP_001+SSP_001_t1'
                                                    )
                                                ),
                                                TimingPointInJourneyPattern(
                                                    id='hde:tpijp_24o@02',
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
                                                        ref='mybus:SSP_001_t1+SSP_001_t2'
                                                    )
                                                ),
                                                TimingPointInJourneyPattern(
                                                    id='hde:tpijp_24o@03',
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
                                                        ref='mybus:SSP_001_t2+SSP_002'
                                                    )
                                                ),
                                                TimingPointInJourneyPattern(
                                                    id='hde:tpijp_24o@04',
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
                                                        ref='mybus:SSP_002+SSP_002_t3'
                                                    )
                                                ),
                                                TimingPointInJourneyPattern(
                                                    id='hde:tpijp_24o@05',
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
                                                        ref='mybus:SSP_002_t3+SSP_077'
                                                    )
                                                ),
                                                TimingPointInJourneyPattern(
                                                    id='hde:tpijp_24o@06',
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
                                        run_times=JourneyPatternRunTimesRelStructure(
                                            journey_pattern_run_time_ref_or_journey_pattern_run_time=[
                                                JourneyPatternRunTime(
                                                    id='mybus:jprt_24o1_SSP_001+SSP_077',
                                                    version='any',
                                                    timing_link_ref=TimingLinkRef(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:SSP_001+SSP_077'
                                                    ),
                                                    run_time=XmlDuration("PT70M")
                                                ),
                                            ]
                                        ),
                                        points_in_sequence=PointsInJourneyPatternRelStructure(
                                            point_in_journey_pattern_or_stop_point_in_journey_pattern_or_timing_point_in_journey_pattern=[
                                                StopPointInJourneyPattern(
                                                    id='hde:pijp_24o@01',
                                                    version='any',
                                                    order=1,
                                                    scheduled_stop_point_ref=ScheduledStopPointRef(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:SSP_001'
                                                    )
                                                ),
                                                TimingPointInJourneyPattern(
                                                    id='hde:pijp_24o@02',
                                                    version='any',
                                                    order=2,
                                                    choice_1=TimingPointRef(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:SSP_001_t1'
                                                    )
                                                ),
                                                TimingPointInJourneyPattern(
                                                    id='hde:pijp_24o@03',
                                                    version='any',
                                                    order=3,
                                                    choice_1=TimingPointRef(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:SSP_001_t2'
                                                    )
                                                ),
                                                StopPointInJourneyPattern(
                                                    id='hde:pijp_24o@04',
                                                    version='any',
                                                    order=4,
                                                    scheduled_stop_point_ref=ScheduledStopPointRef(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:SSP_002'
                                                    )
                                                ),
                                                TimingPointInJourneyPattern(
                                                    id='hde:tpip_24o@05',
                                                    version='any',
                                                    order=5,
                                                    choice_1=TimingPointRef(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:SSP_002_t3'
                                                    )
                                                ),
                                                StopPointInJourneyPattern(
                                                    id='hde:tpip_24o@06',
                                                    version='any',
                                                    order=6,
                                                    scheduled_stop_point_ref=ScheduledStopPointRef(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:SSP_077'
                                                    )
                                                ),
                                            ]
                                        ),
                                        links_in_sequence=LinksInJourneyPatternRelStructure(
                                            service_link_in_journey_pattern_or_timing_link_in_journey_pattern=[
                                                ServiceLinkInJourneyPattern(
                                                    id='hde:lijp_24o@01',
                                                    version='any',
                                                    order=1,
                                                    service_link_ref=ServiceLinkRef(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:SSP_001+SSP_002'
                                                    )
                                                ),
                                                ServiceLinkInJourneyPattern(
                                                    id='hde:lijp_24o@02',
                                                    version='any',
                                                    order=2,
                                                    service_link_ref=ServiceLinkRef(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:SSP_002+SSP_077'
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            )
                        ),
                        TimetableFrame(
                            id='hde:TIM_02',
                            validity_conditions_or_valid_between=[
                                ValidityConditionsRelStructure(
                                    choice=[
                                        AvailabilityCondition(
                                            id='hde:AC_runs_02',
                                            version='any',
                                            description=MultilingualString(
                                                content=[
                                                    'Operating  times for service',
                                                ]
                                            ),
                                            is_available=True,
                                            day_types=DayTypesRelStructure(
                                                day_type_ref_or_day_type_dummy=[
                                                    DayTypeRef(
                                                        value='',
                                                        version='any',
                                                        ref='hde:DT_01-MF-NotHoliday'
                                                    ),
                                                ]
                                            ),
                                            timebands=TimebandsRelStructure(
                                                timeband_ref_or_timeband=[
                                                    TimebandVersionedChildStructure(
                                                        id='hde:AC_runs_01',
                                                        version='any',
                                                        start_time_or_start_event=XmlTime(19, 0, 0, 0),
                                                        choice=[
                                                            XmlTime(17, 0, 0, 0),
                                                        ]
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
                                    'TimetableNov to Jan 2011   ',
                                ]
                            ),
                            vehicle_modes=[
                                AllPublicTransportModesEnumeration.BUS,
                            ],
                            line_view=LineView(
                                line_ref=FlexibleLineRef(
                                    value='',
                                    version='any',
                                    ref='mybus:FL_24'
                                )
                            ),
                            booking_times=ContainedAvailabilityConditionsRelStructure(
                                availability_condition=[
                                    AvailabilityCondition(
                                        id='hde:AC_booking_01',
                                        version='any',
                                        description=MultilingualString(
                                            content=[
                                                'Booking times for service',
                                            ]
                                        ),
                                        is_available=True,
                                        day_types=DayTypesRelStructure(
                                            day_type_ref_or_day_type_dummy=[
                                                DayTypeRef(
                                                    value='',
                                                    version='any',
                                                    ref='hde:DT_01-MF-NotHoliday'
                                                ),
                                            ]
                                        ),
                                        timebands=TimebandsRelStructure(
                                            timeband_ref_or_timeband=[
                                                TimebandVersionedChildStructure(
                                                    id='hde:AC_booking_01',
                                                    version='any',
                                                    start_time_or_start_event=XmlTime(8, 30, 0, 0),
                                                    choice=[
                                                        XmlTime(12, 0, 0, 0),
                                                    ]
                                                ),
                                                TimebandVersionedChildStructure(
                                                    id='hde:AC_booking_02',
                                                    version='any',
                                                    start_time_or_start_event=XmlTime(13, 0, 0, 0),
                                                    choice=[
                                                        XmlTime(16, 30, 0, 0),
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
                                        id='hde:sj_24o@01',
                                        version='any',
                                        journey_accountings=JourneyAccountingsRelStructure(
                                            journey_accounting_ref_or_journey_accounting=[
                                                JourneyAccounting(
                                                    id='mytim:sj_24o@01_01',
                                                    version='any',
                                                    order=1,
                                                    organisation_ref_dummy_or_other_organisation_ref_or_transport_organisation_ref=AuthorityRef(
                                                        value='',
                                                        ref='txc:xshire',
                                                        version_ref='EXTERNAL'
                                                    ),
                                                    supply_contract_ref=SupplyContractRef(
                                                        value='',
                                                        version='any',
                                                        ref='mytim:con_0123'
                                                    ),
                                                    accounting_type=JourneyAccountingEnumeration.SUBSIDY,
                                                    partial=[
                                                        False,
                                                    ],
                                                    distance=Decimal(20)
                                                ),
                                                JourneyAccounting(
                                                    id='mytim:sj_24o@01_02',
                                                    version='any',
                                                    order=2,
                                                    organisation_ref_dummy_or_other_organisation_ref_or_transport_organisation_ref=AuthorityRef(
                                                        value='',
                                                        ref='txc:xshire',
                                                        version_ref='EXTERNAL'
                                                    ),
                                                    supply_contract_ref=SupplyContractRef(
                                                        value='',
                                                        version='any',
                                                        ref='mytim:con_0123'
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
                                        journey_pattern_ref=ServicePatternRef(
                                            value='',
                                            version='any',
                                            ref='hde:svp_24o'
                                        ),
                                        block_ref=BlockRef(
                                            value='',
                                            ref='mybus:BLK_24o5',
                                            version_ref='EXTERNAL'
                                        ),
                                        choice=LineRef(
                                            value='',
                                            version='any',
                                            ref='mybus:FL_24'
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
                                                    id='hde:vjrt_sj_24o@01',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Overall run time',
                                                        ]
                                                    ),
                                                    timing_link_ref=TimingLinkRef(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:SSP_001+SSP_077'
                                                    ),
                                                    run_time=XmlDuration("PT70M")
                                                ),
                                            ]
                                        ),
                                        passing_times=TimetabledPassingTimesRelStructure(
                                            timetabled_passing_time=[
                                                TimetabledPassingTime(
                                                    id='mybus:tpt_24o@01_SSP_001',
                                                    version='any',
                                                    point_in_journey_pattern_ref=StopPointInJourneyPatternRef(
                                                        value='',
                                                        version='any',
                                                        ref='hde:spijp_24o@01'
                                                    ),
                                                    departure_time=XmlTime(14, 0, 0, 0, 0)
                                                ),
                                                TimetabledPassingTime(
                                                    id='hde:tpt_24o@01_SSP_001_t1',
                                                    version='any',
                                                    point_in_journey_pattern_ref=TimingPointInJourneyPatternRef(
                                                        value='',
                                                        version='any',
                                                        ref='hde:tpijp_24o@02'
                                                    ),
                                                    departure_time=XmlTime(14, 10, 0, 0, 0)
                                                ),
                                                TimetabledPassingTime(
                                                    id='hde:tpt_24o@01_SSP_001_t2',
                                                    version='any',
                                                    point_in_journey_pattern_ref=TimingPointInJourneyPatternRef(
                                                        value='',
                                                        version='any',
                                                        ref='hde:tpijp_24o@03'
                                                    ),
                                                    departure_time=XmlTime(14, 20, 0, 0, 0)
                                                ),
                                                TimetabledPassingTime(
                                                    id='mybus:tpt_24o@01_SSP_002',
                                                    version='any',
                                                    point_in_journey_pattern_ref=StopPointInJourneyPatternRef(
                                                        value='',
                                                        version='any',
                                                        ref='hde:spijp_24o@02'
                                                    ),
                                                    departure_time=XmlTime(14, 30, 0, 0, 0)
                                                ),
                                                TimetabledPassingTime(
                                                    id='hde:tpt_24o@01_SSP_002_t3',
                                                    version='any',
                                                    point_in_journey_pattern_ref=TimingPointInJourneyPatternRef(
                                                        value='',
                                                        version='any',
                                                        ref='hde:tpijp_24o@05'
                                                    ),
                                                    departure_time=XmlTime(14, 50, 0, 0, 0)
                                                ),
                                                TimetabledPassingTime(
                                                    id='mybus:tpt_24o@01_SSP_077',
                                                    version='any',
                                                    point_in_journey_pattern_ref=StopPointInJourneyPatternRef(
                                                        value='',
                                                        version='any',
                                                        ref='hde:spijp_24o@03'
                                                    ),
                                                    arrival_time=XmlTime(15, 10, 0, 0, 0)
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='hde:sj_24o@01_001',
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
                                                            ref='mybus:SSP_001+SSP_001_t1'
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
                                                        ref='mybus:SSP_001+SSP_002'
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
                                                    id='hde:sj_24o@01_002',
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
                                                            ref='mybus:SSP_002+SSP_002_t3'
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
                                                        ref='mybus:SSP_002+SSP_077'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(14, 30, 0, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(14, 32, 0, 0, 0),
                                                        wait_time=XmlDuration("PT2M")
                                                    ),
                                                    note=MultilingualString(
                                                        content=[
                                                            'Arrival at Terminus',
                                                        ]
                                                    ),
                                                    order=2
                                                ),
                                                Call(
                                                    id='hde:sj_24o@01_003',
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
                                        flexible_service_properties_ref_or_flexible_service_properties=FlexibleServiceProperties(
                                            id='hde:FlexibleServiceProperties:sj_24o@01',
                                            version='1',
                                            type_of_flexible_service_ref=TypeOfFlexibleServiceRef(
                                                value='',
                                                version='any',
                                                ref='myfs'
                                            ),
                                            choice_1=[
                                                FlexibleServicePropertiesVersionStructure.BookingMethods(
                                                    value=[
                                                        BookingMethodEnumeration.ONLINE,
                                                        BookingMethodEnumeration.CALL_OFFICE,
                                                    ]
                                                ),
                                                BookingAccessEnumeration.PUBLIC,
                                                XmlTime(16, 0, 0, 0, 0),
                                                FlexibleServicePropertiesVersionStructure.MinimumBookingPeriod(
                                                    value=XmlDuration("PT2H")
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='hde:sj_24o@02',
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
                                        block_ref=BlockRef(
                                            value='',
                                            ref='mybus:BLK_24o8',
                                            version_ref='EXTERNAL'
                                        ),
                                        choice=LineRef(
                                            value='',
                                            version='any',
                                            ref='mybus:FL_24'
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
                                                    id='hde:vjrt_sj_24o@02',
                                                    name=MultilingualString(
                                                        content=[
                                                            'Overall run time',
                                                        ]
                                                    ),
                                                    timing_link_ref=TimingLinkRef(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:SSP_001+SSP_077'
                                                    ),
                                                    run_time=XmlDuration("PT70M")
                                                ),
                                            ]
                                        ),
                                        passing_times=TimetabledPassingTimesRelStructure(
                                            timetabled_passing_time=[
                                                TimetabledPassingTime(
                                                    id='mybus:tpt_24o@02_SSP_001',
                                                    version='any',
                                                    point_in_journey_pattern_ref=StopPointInJourneyPatternRef(
                                                        value='',
                                                        version='any',
                                                        ref='hde:spijp_24o@01'
                                                    ),
                                                    departure_time=XmlTime(15, 0, 0, 0, 0)
                                                ),
                                                TimetabledPassingTime(
                                                    id='hde:tpt_24o@02_SSP_001_t1',
                                                    version='any',
                                                    point_in_journey_pattern_ref=TimingPointInJourneyPatternRef(
                                                        value='',
                                                        version='any',
                                                        ref='hde:tpijp_24o@02'
                                                    ),
                                                    departure_time=XmlTime(15, 10, 0, 0, 0)
                                                ),
                                                TimetabledPassingTime(
                                                    id='hde:tpt_24o@02_SSP_001_t2',
                                                    version='any',
                                                    point_in_journey_pattern_ref=TimingPointInJourneyPatternRef(
                                                        value='',
                                                        version='any',
                                                        ref='hde:tpijp_24o@03'
                                                    ),
                                                    departure_time=XmlTime(15, 20, 0, 0, 0)
                                                ),
                                                TimetabledPassingTime(
                                                    id='mybus:tpt_24o@02_SSP_002',
                                                    version='any',
                                                    point_in_journey_pattern_ref=StopPointInJourneyPatternRef(
                                                        value='',
                                                        version='any',
                                                        ref='hde:spijp_24o@02'
                                                    ),
                                                    departure_time=XmlTime(15, 30, 0, 0, 0)
                                                ),
                                                TimetabledPassingTime(
                                                    id='hde:tpt_24o@02_SSP_002_t3',
                                                    version='any',
                                                    point_in_journey_pattern_ref=TimingPointInJourneyPatternRef(
                                                        value='',
                                                        version='any',
                                                        ref='hde:tpijp_24o@05'
                                                    ),
                                                    departure_time=XmlTime(15, 50, 0, 0, 0)
                                                ),
                                                TimetabledPassingTime(
                                                    id='mybus:tpt_24o@02_SSP_077',
                                                    version='any',
                                                    point_in_journey_pattern_ref=StopPointInJourneyPatternRef(
                                                        value='',
                                                        version='any',
                                                        ref='hde:spijp_24o@03'
                                                    ),
                                                    arrival_time=XmlTime(16, 10, 0, 0, 0)
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='hde:sj_24o@02_001',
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
                                                            ref='mybus:SSP_001+SSP_001_t1'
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
                                                        ref='mybus:SSP_001+SSP_002'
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
                                                                    ref='mybus:DST_Alpha'
                                                                )
                                                            ),
                                                        ]
                                                    ),
                                                    change_of_destination_display=True,
                                                    order=1
                                                ),
                                                Call(
                                                    id='hde:sj_24o@02_002',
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
                                                            ref='mybus:SSP_002+SSP_002_t3'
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
                                                        ref='mybus:SSP_002+SSP_077'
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
                                                    id='hde:sj_24o@02_003',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:SSP_077'
                                                    ),
                                                    departure=DepartureStructure(
                                                        for_boarding=False
                                                    ),
                                                    order=3
                                                ),
                                            ]
                                        ),
                                        flexible_service_properties_ref_or_flexible_service_properties=FlexibleServiceProperties(
                                            id='hde:FlexibleServiceProperties:sj_24o@02',
                                            version='1',
                                            type_of_flexible_service_ref=TypeOfFlexibleServiceRef(
                                                value='',
                                                version='any',
                                                ref='myfs'
                                            ),
                                            choice_1=[
                                                FlexibleServicePropertiesVersionStructure.BookingMethods(
                                                    value=[
                                                        BookingMethodEnumeration.ONLINE,
                                                        BookingMethodEnumeration.CALL_OFFICE,
                                                    ]
                                                ),
                                                BookingAccessEnumeration.PUBLIC,
                                                XmlTime(16, 0, 0, 0, 0),
                                                FlexibleServicePropertiesVersionStructure.MinimumBookingPeriod(
                                                    value=XmlDuration("PT2H")
                                                ),
                                                MultilingualString(
                                                    content=[
                                                        'Some text',
                                                    ]
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            notices=NoticesInFrameRelStructure(
                                notice=[
                                    Notice(
                                        id='hde:sj_24o@02_BN',
                                        version='1',
                                        text=MultilingualString(
                                            content=[
                                                '\n\t\t\t\t\t\t\t\t\tBookings must be made at elast two houyrs begfore',
                                            ]
                                        )
                                    ),
                                ]
                            )
                        ),
                        ServiceCalendarFrame(
                            id='hde:CAL_02',
                            version='1',
                            name=MultilingualString(
                                content=[
                                    'Service Calendar Nov to Jan 2011   ',
                                ]
                            ),
                            service_calendar=ServiceCalendar(
                                id='hde:CAL_02',
                                version='any',
                                from_date=XmlDate(2010, 11, 1),
                                to_date=XmlDate(2011, 1, 14)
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
                                ]
                            )
                        ),
                    ]
                )
            ),
        ]
    )
)
