from netex.models.accommodation_access_enumeration import AccommodationAccessEnumeration
from netex.models.accommodation_access_list import AccommodationAccessList
from netex.models.accommodation_facility_enumeration import AccommodationFacilityEnumeration
from netex.models.accommodation_facility_list import AccommodationFacilityList
from netex.models.all_public_transport_modes_enumeration import AllPublicTransportModesEnumeration
from netex.models.arrival_structure import ArrivalStructure
from netex.models.call import Call
from netex.models.calls_rel_structure import CallsRelStructure
from netex.models.codespace import Codespace
from netex.models.codespace_ref_structure import CodespaceRefStructure
from netex.models.codespaces_rel_structure import CodespacesRelStructure
from netex.models.couchette_facility_enumeration import CouchetteFacilityEnumeration
from netex.models.couchette_facility_list import CouchetteFacilityList
from netex.models.data_objects_rel_structure import DataObjectsRelStructure
from netex.models.data_role_type_enumeration import DataRoleTypeEnumeration
from netex.models.day_type_ref import DayTypeRef
from netex.models.day_type_refs_rel_structure import DayTypeRefsRelStructure
from netex.models.departure_structure import DepartureStructure
from netex.models.entity_in_version_structure import AvailabilityCondition
from netex.models.entity_in_version_structure import ValidityConditionsRelStructure
from netex.models.fare_class_enumeration import FareClassEnumeration
from netex.models.fare_classes import FareClasses
from netex.models.general_version_frame_structure import CompositeFrame
from netex.models.general_version_frame_structure import FramesRelStructure
from netex.models.journey_meeting import JourneyMeeting
from netex.models.journey_meeting_ref import JourneyMeetingRef
from netex.models.journey_meeting_version_structure import JourneyMeetingVersionStructure
from netex.models.journey_meeting_view import JourneyMeetingView
from netex.models.journey_meeting_views_rel_structure import JourneyMeetingViewsRelStructure
from netex.models.journey_meetings_in_frame_rel_structure import JourneyMeetingsInFrameRelStructure
from netex.models.journey_part import JourneyPart
from netex.models.journey_part_ref_structure import JourneyPartRefStructure
from netex.models.journey_parts_rel_structure import JourneyPartsRelStructure
from netex.models.journeys_in_frame_rel_structure import JourneysInFrameRelStructure
from netex.models.line_view import LineView
from netex.models.luggage_carriage_enumeration import LuggageCarriageEnumeration
from netex.models.luggage_carriage_facility_list import LuggageCarriageFacilityList
from netex.models.multilingual_string import MultilingualString
from netex.models.notice import Notice
from netex.models.notice_assignment_view import NoticeAssignmentView
from netex.models.notice_assignments_rel_structure import NoticeAssignmentsRelStructure
from netex.models.notice_ref import NoticeRef
from netex.models.notices_in_frame_rel_structure import NoticesInFrameRelStructure
from netex.models.operating_periods_in_frame_rel_structure import OperatingPeriodsInFrameRelStructure
from netex.models.organisation_ref_structure import OrganisationRefStructure
from netex.models.participant_ref import ParticipantRef
from netex.models.public_code_structure import PublicCodeStructure
from netex.models.publication_delivery import PublicationDelivery
from netex.models.quay_assignment_view import QuayAssignmentView
from netex.models.reason_for_meeting_enumeration import ReasonForMeetingEnumeration
from netex.models.resource_frame import ResourceFrame
from netex.models.responsibility_role_assignment import ResponsibilityRoleAssignment
from netex.models.responsibility_role_assignments_rel_structure import ResponsibilityRoleAssignmentsRelStructure
from netex.models.responsibility_set import ResponsibilitySet
from netex.models.responsibility_sets_in_frame_rel_structure import ResponsibilitySetsInFrameRelStructure
from netex.models.scheduled_stop_point import ScheduledStopPoint
from netex.models.scheduled_stop_point_ref import ScheduledStopPointRef
from netex.models.scheduled_stop_point_ref_structure import ScheduledStopPointRefStructure
from netex.models.scheduled_stop_point_view import ScheduledStopPointView
from netex.models.scheduled_stop_points_in_frame_rel_structure import ScheduledStopPointsInFrameRelStructure
from netex.models.service_calendar_frame import ServiceCalendarFrame
from netex.models.service_facility_set import ServiceFacilitySet
from netex.models.service_facility_sets_rel_structure import ServiceFacilitySetsRelStructure
from netex.models.service_frame import ServiceFrame
from netex.models.service_journey import ServiceJourney
from netex.models.stakeholder_role_type_enumeration import StakeholderRoleTypeEnumeration
from netex.models.stop_type_enumeration import StopTypeEnumeration
from netex.models.timetable_frame import TimetableFrame
from netex.models.uic_operating_period import UicOperatingPeriod
from netex.models.version_frame_defaults_structure import VersionFrameDefaultsStructure
from xsdata.models.datatype import XmlDateTime
from xsdata.models.datatype import XmlTime


obj = PublicationDelivery(
    publication_timestamp=XmlDateTime(2009, 2, 24, 15, 43, 0),
    participant_ref=ParticipantRef(
        value='TAP'
    ),
    data_objects=DataObjectsRelStructure(
        choice=[
            CompositeFrame(
                id='tap:Cf_01',
                validity_conditions_or_valid_between=[
                    ValidityConditionsRelStructure(
                        choice=[
                            AvailabilityCondition(
                                id='tap:2008-12-14/2009-12-12_CompositeFrame',
                                version='any',
                                from_date=XmlDateTime(2008, 12, 14, 0, 0, 0),
                                to_date=XmlDateTime(2009, 12, 12, 0, 0, 0)
                            ),
                        ]
                    ),
                ],
                version='any',
                codespaces=CodespacesRelStructure(
                    codespace_ref_or_codespace=[
                        Codespace(
                            id='tap',
                            xmlns='tap',
                            xmlns_url='http://www.era.eu/codes',
                            description=MultilingualString(
                                content=[
                                    'European Rail Authority',
                                ]
                            )
                        ),
                        Codespace(
                            id='uic',
                            xmlns='uic',
                            xmlns_url='http://www.uic.org/',
                            description=MultilingualString(
                                content=[
                                    'UIC data',
                                ]
                            )
                        ),
                    ]
                ),
                frame_defaults=VersionFrameDefaultsStructure(
                    default_codespace_ref=CodespaceRefStructure(
                        value='',
                        ref='tap'
                    )
                ),
                frames=FramesRelStructure(
                    common_frame=[
                        ResourceFrame(
                            id='tap:RessourceFrame:Rf_01',
                            version='any',
                            responsibility_sets=ResponsibilitySetsInFrameRelStructure(
                                responsibility_set=[
                                    ResponsibilitySet(
                                        id='tap:distributes@0003',
                                        version='any',
                                        roles=ResponsibilityRoleAssignmentsRelStructure(
                                            responsibility_role_assignment=[
                                                ResponsibilityRoleAssignment(
                                                    id='tap:distributes@0003',
                                                    version='any',
                                                    data_role_type=[
                                                        DataRoleTypeEnumeration.DISTRIBUTES,
                                                    ]
                                                ),
                                            ]
                                        )
                                    ),
                                    ResponsibilitySet(
                                        id='tap:collects@0003',
                                        version='any',
                                        roles=ResponsibilityRoleAssignmentsRelStructure(
                                            responsibility_role_assignment=[
                                                ResponsibilityRoleAssignment(
                                                    id='tap:collects@0003',
                                                    version='any',
                                                    data_role_type=[
                                                        DataRoleTypeEnumeration.COLLECTS,
                                                    ]
                                                ),
                                            ]
                                        )
                                    ),
                                    ResponsibilitySet(
                                        id='tap:operates@0084',
                                        version='any',
                                        roles=ResponsibilityRoleAssignmentsRelStructure(
                                            responsibility_role_assignment=[
                                                ResponsibilityRoleAssignment(
                                                    id='tap:operates@0084',
                                                    version='any',
                                                    stakeholder_role_type=[
                                                        StakeholderRoleTypeEnumeration.OPERATION,
                                                    ]
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            )
                        ),
                        ServiceCalendarFrame(
                            id='tap:ServiceCalendarFrame',
                            version='any',
                            operating_periods=OperatingPeriodsInFrameRelStructure(
                                operating_period_or_uic_operating_period=[
                                    UicOperatingPeriod(
                                        id='X01',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2009, 3, 21, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2009, 3, 22, 0, 0, 0),
                                        valid_day_bits='11'
                                    ),
                                    UicOperatingPeriod(
                                        id='X02',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2008, 12, 15, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2009, 6, 13, 0, 0, 0),
                                        valid_day_bits='1111111111111111111111111111111111111111111111111111111111111111111111111110011111111111111111111111111111111111111111011111111111111111111111111111111100111111111111111111111111111'
                                    ),
                                    UicOperatingPeriod(
                                        id='X03',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2008, 12, 14, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2009, 12, 12, 0, 0, 0),
                                        valid_day_bits='1111111111111111111111111111111111111111111111111111111111111111111111111110001111111111111111110011111001111111111100001111111111100111000010111111111100111111111111000011111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111'
                                    ),
                                    UicOperatingPeriod(
                                        id='X04',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2008, 12, 14, 0, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2009, 12, 12, 0, 0, 0),
                                        valid_day_bits='1111111111111111111111111111111111111111111111111111111111111111111111111110001111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111'
                                    ),
                                ]
                            )
                        ),
                        ServiceFrame(
                            id='Sv01',
                            validity_conditions_or_valid_between=[
                                ValidityConditionsRelStructure(
                                    choice=[
                                        AvailabilityCondition(
                                            id='tap:2008-12-14/2009-12-12_ServiceFrame',
                                            version='any',
                                            from_date=XmlDateTime(2008, 12, 14, 0, 0, 0),
                                            to_date=XmlDateTime(2009, 12, 12, 0, 0, 0)
                                        ),
                                    ]
                                ),
                            ],
                            version='any',
                            responsibility_set_ref_attribute='tap:collects@0003',
                            scheduled_stop_points=ScheduledStopPointsInFrameRelStructure(
                                scheduled_stop_point=[
                                    ScheduledStopPoint(
                                        id='tap:008400058',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'AMSTERDAM CENTRAAL',
                                            ]
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='tap:008400621',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'UTRECHT CENTRAAL',
                                            ]
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='tap:008400071',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'ARNHEM',
                                            ]
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='tap:008010289',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EMMERICH(GR)',
                                            ]
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='tap:008010288',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'EMMERICH',
                                            ]
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='tap:008010263',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'OBERHAUSEN HBF',
                                            ]
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='tap:008010316',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'DUISBURG HBF',
                                            ]
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='tap:008008094',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'DUESSELDORF HBF',
                                            ]
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='tap:008015458',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'KOELN HBF',
                                            ]
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='tap:008008143',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'WUPPERTAL HBF',
                                            ]
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='tap:008010053',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'DORTMUND HBF',
                                            ]
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='tap:008010002',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'HAMM(WESTF)',
                                            ]
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='tap:008013597',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'BIELEFELD HBF',
                                            ]
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='tap:008013552',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'HANNOVER HBF',
                                            ]
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='tap:008065969',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'BERLIN HBF',
                                            ]
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='tap:008003004',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'BERLIN OSTBAHNHOF',
                                            ]
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='tap:008006050',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'DRESDEN HBF',
                                            ]
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='tap:008006006',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'BAD SCHANDAU',
                                            ]
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='tap:008009873',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'SCHOENA(GR)',
                                            ]
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='tap:005455659',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'DECIN HLAVNI NADRAZI',
                                            ]
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='tap:005453179',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'USTI NAD LABEM HLAVNI NADRAZI',
                                            ]
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='tap:005457256',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'PRAHA-HOLESOVICE',
                                            ]
                                        )
                                    ),
                                    ScheduledStopPoint(
                                        id='tap:005457076',
                                        version='any',
                                        name=MultilingualString(
                                            content=[
                                                'PRAHA HLAVNI NADRAZI',
                                            ]
                                        )
                                    ),
                                ]
                            )
                        ),
                        TimetableFrame(
                            id='tap:0003',
                            validity_conditions_or_valid_between=[
                                ValidityConditionsRelStructure(
                                    choice=[
                                        AvailabilityCondition(
                                            id='tap:2008-12-14/2009-12-12_SiteFrame',
                                            version='any',
                                            from_date=XmlDateTime(2008, 12, 14, 0, 0, 0),
                                            to_date=XmlDateTime(2009, 12, 12, 0, 0, 0)
                                        ),
                                    ]
                                ),
                            ],
                            version='any',
                            vehicle_journeys=JourneysInFrameRelStructure(
                                choice=[
                                    ServiceJourney(
                                        id='tap:0084457_2009-03-21/2009-03-22',
                                        version='any',
                                        short_name=MultilingualString(
                                            content=[
                                                'Phoenix',
                                            ]
                                        ),
                                        notice_assignments=NoticeAssignmentsRelStructure(
                                            sales_notice_assignment_or_notice_assignment_or_notice_assignment_view=[
                                                NoticeAssignmentView(
                                                    notice_ref=NoticeRef(
                                                        value='tap:FootNode_0084457_2009-03-21/2009-03-22_1',
                                                        version='any',
                                                        ref='tap:FootNode_0084457_2009-03-21/2009-03-22_1'
                                                    )
                                                ),
                                                NoticeAssignmentView(
                                                    notice_ref=NoticeRef(
                                                        value='tap:FootNode_0084457_2009-03-21/2009-03-22_2',
                                                        version='any',
                                                        ref='tap:FootNode_0084457_2009-03-21/2009-03-22_2'
                                                    )
                                                ),
                                            ]
                                        ),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='X01'
                                                ),
                                            ]
                                        ),
                                        choice=LineView(
                                            public_code=PublicCodeStructure(
                                                value='457'
                                            ),
                                            transport_mode=AllPublicTransportModesEnumeration.RAIL
                                        ),
                                        parts=JourneyPartsRelStructure(
                                            journey_part_ref_or_journey_part=[
                                                JourneyPart(
                                                    id='tap:0084457_2009-03-21/2009-03-22_008003004',
                                                    version='any',
                                                    description=MultilingualString(
                                                        content=[
                                                            'BERLIN OSTBAHNHOF - tap:005457076',
                                                        ]
                                                    ),
                                                    main_part_ref=JourneyPartRefStructure(
                                                        value='',
                                                        ref='tap:0084457_2009-03-21/2009-03-22_008003004'
                                                    ),
                                                    from_stop_point_ref=ScheduledStopPointRefStructure(
                                                        value='',
                                                        ref='tap:008003004'
                                                    ),
                                                    to_stop_point_ref=ScheduledStopPointRefStructure(
                                                        value='',
                                                        ref='tap:005457076'
                                                    ),
                                                    start_time=XmlTime(5, 0, 0, 0),
                                                    end_time=XmlTime(9, 56, 0, 0)
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='tap:0084457_2009-03-21/2009-03-22-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointView(
                                                        scheduled_stop_point_ref=ScheduledStopPointRef(
                                                            value='',
                                                            ref='tap:008400058'
                                                        ),
                                                        name=MultilingualString(
                                                            content=[
                                                                'AMSTERDAM CENTRAAL',
                                                            ]
                                                        )
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        choice=QuayAssignmentView(
                                                            quay_name=MultilingualString(
                                                                content=[
                                                                    '10',
                                                                ]
                                                            )
                                                        )
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(19, 1, 0, 0)
                                                    )
                                                ),
                                                Call(
                                                    id='tap:0084457_2009-03-21/2009-03-22-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointView(
                                                        scheduled_stop_point_ref=ScheduledStopPointRef(
                                                            value='',
                                                            ref='tap:008400621'
                                                        ),
                                                        name=MultilingualString(
                                                            content=[
                                                                'UTRECHT CENTRAAL',
                                                            ]
                                                        )
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(19, 26, 0, 0),
                                                        for_alighting=False
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(19, 29, 0, 0),
                                                        for_boarding=True
                                                    )
                                                ),
                                                Call(
                                                    id='tap:0084457_2009-03-21/2009-03-22-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointView(
                                                        scheduled_stop_point_ref=ScheduledStopPointRef(
                                                            value='',
                                                            ref='tap:008400071'
                                                        ),
                                                        name=MultilingualString(
                                                            content=[
                                                                'ARNHEM',
                                                            ]
                                                        )
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(20, 5, 0, 0),
                                                        for_alighting=False
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(20, 8, 0, 0),
                                                        for_boarding=True
                                                    )
                                                ),
                                                Call(
                                                    id='tap:0084457_2009-03-21/2009-03-22-4',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointView(
                                                        scheduled_stop_point_ref=ScheduledStopPointRef(
                                                            value='',
                                                            ref='tap:008010289'
                                                        ),
                                                        name=MultilingualString(
                                                            content=[
                                                                'EMMERICH(GR)',
                                                            ]
                                                        )
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(20, 26, 0, 0),
                                                        for_alighting=False
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(20, 26, 0, 0),
                                                        for_boarding=False
                                                    )
                                                ),
                                                Call(
                                                    id='tap:0084457_2009-03-21/2009-03-22-5',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointView(
                                                        scheduled_stop_point_ref=ScheduledStopPointRef(
                                                            value='',
                                                            ref='tap:008010288'
                                                        ),
                                                        name=MultilingualString(
                                                            content=[
                                                                'EMMERICH',
                                                            ]
                                                        )
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(20, 36, 0, 0),
                                                        for_alighting=False
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(20, 50, 0, 0),
                                                        for_boarding=True
                                                    )
                                                ),
                                                Call(
                                                    id='tap:0084457_2009-03-21/2009-03-22-6',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointView(
                                                        scheduled_stop_point_ref=ScheduledStopPointRef(
                                                            value='',
                                                            ref='tap:008010263'
                                                        ),
                                                        name=MultilingualString(
                                                            content=[
                                                                'OBERHAUSEN HBF',
                                                            ]
                                                        )
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(21, 37, 0, 0),
                                                        for_alighting=False
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(21, 39, 0, 0),
                                                        for_boarding=True
                                                    )
                                                ),
                                                Call(
                                                    id='tap:0084457_2009-03-21/2009-03-22-7',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointView(
                                                        scheduled_stop_point_ref=ScheduledStopPointRef(
                                                            value='',
                                                            ref='tap:008010316'
                                                        ),
                                                        name=MultilingualString(
                                                            content=[
                                                                'DUISBURG HBF',
                                                            ]
                                                        ),
                                                        stop_type=StopTypeEnumeration.OTHER
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(21, 45, 0, 0),
                                                        for_alighting=False
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(21, 47, 0, 0),
                                                        for_boarding=True
                                                    )
                                                ),
                                                Call(
                                                    id='tap:0084457_2009-03-21/2009-03-22-8',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointView(
                                                        scheduled_stop_point_ref=ScheduledStopPointRef(
                                                            value='',
                                                            ref='tap:008008094'
                                                        ),
                                                        name=MultilingualString(
                                                            content=[
                                                                'DUESSELDORF HBF',
                                                            ]
                                                        )
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(22, 0, 0, 0),
                                                        for_alighting=False
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(22, 2, 0, 0),
                                                        for_boarding=True
                                                    )
                                                ),
                                                Call(
                                                    id='tap:0084457_2009-03-21/2009-03-22-9',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointView(
                                                        scheduled_stop_point_ref=ScheduledStopPointRef(
                                                            value='',
                                                            ref='tap:008015458'
                                                        ),
                                                        name=MultilingualString(
                                                            content=[
                                                                'KOELN HBF',
                                                            ]
                                                        )
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(22, 25, 0, 0),
                                                        for_alighting=False
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(22, 28, 0, 0),
                                                        for_boarding=True
                                                    )
                                                ),
                                                Call(
                                                    id='tap:0084457_2009-03-21/2009-03-22-10',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointView(
                                                        scheduled_stop_point_ref=ScheduledStopPointRef(
                                                            value='',
                                                            ref='tap:008008143'
                                                        ),
                                                        name=MultilingualString(
                                                            content=[
                                                                'WUPPERTAL HBF',
                                                            ]
                                                        )
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(23, 12, 0, 0),
                                                        for_alighting=False
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(23, 14, 0, 0),
                                                        for_boarding=True
                                                    )
                                                ),
                                                Call(
                                                    id='tap:0084457_2009-03-21/2009-03-22-11',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointView(
                                                        scheduled_stop_point_ref=ScheduledStopPointRef(
                                                            value='',
                                                            ref='tap:008010053'
                                                        ),
                                                        name=MultilingualString(
                                                            content=[
                                                                'DORTMUND HBF',
                                                            ]
                                                        )
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(23, 54, 0, 0),
                                                        for_alighting=False
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(23, 56, 0, 0),
                                                        for_boarding=True
                                                    )
                                                ),
                                                Call(
                                                    id='tap:0084457_2009-03-21/2009-03-22-12',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointView(
                                                        scheduled_stop_point_ref=ScheduledStopPointRef(
                                                            value='',
                                                            ref='tap:008010002'
                                                        ),
                                                        name=MultilingualString(
                                                            content=[
                                                                'HAMM(WESTF)',
                                                            ]
                                                        )
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(0, 12, 0, 0),
                                                        day_offset=1,
                                                        for_alighting=False
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(0, 14, 0, 0),
                                                        for_boarding=True
                                                    )
                                                ),
                                                Call(
                                                    id='tap:0084457_2009-03-21/2009-03-22-13',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointView(
                                                        scheduled_stop_point_ref=ScheduledStopPointRef(
                                                            value='',
                                                            ref='tap:008013597'
                                                        ),
                                                        name=MultilingualString(
                                                            content=[
                                                                'BIELEFELD HBF',
                                                            ]
                                                        )
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(0, 41, 0, 0),
                                                        for_alighting=False
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(0, 43, 0, 0),
                                                        for_boarding=True
                                                    )
                                                ),
                                                Call(
                                                    id='tap:0084457_2009-03-21/2009-03-22-14',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointView(
                                                        scheduled_stop_point_ref=ScheduledStopPointRef(
                                                            value='',
                                                            ref='tap:008013552'
                                                        ),
                                                        name=MultilingualString(
                                                            content=[
                                                                'HANNOVER HBF',
                                                            ]
                                                        )
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(1, 52, 0, 0),
                                                        for_alighting=False
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(2, 38, 0, 0),
                                                        for_boarding=False
                                                    )
                                                ),
                                                Call(
                                                    id='tap:0084457_2009-03-21/2009-03-22-15',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointView(
                                                        scheduled_stop_point_ref=ScheduledStopPointRef(
                                                            value='',
                                                            ref='tap:008065969'
                                                        ),
                                                        name=MultilingualString(
                                                            content=[
                                                                'BERLIN HBF',
                                                            ]
                                                        )
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(4, 21, 0, 0),
                                                        for_alighting=True
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(4, 23, 0, 0),
                                                        for_boarding=False
                                                    )
                                                ),
                                                Call(
                                                    id='tap:0084457_2009-03-21/2009-03-22-16',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointView(
                                                        scheduled_stop_point_ref=ScheduledStopPointRef(
                                                            value='',
                                                            ref='tap:008003004'
                                                        ),
                                                        name=MultilingualString(
                                                            content=[
                                                                'BERLIN OSTBAHNHOF',
                                                            ]
                                                        )
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(4, 30, 0, 0),
                                                        for_alighting=True
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(5, 0, 0, 0),
                                                        for_boarding=False,
                                                        journey_meetings=JourneyMeetingViewsRelStructure(
                                                            journey_meeting_ref_or_journey_meeting_view=[
                                                                JourneyMeetingView(
                                                                    journey_meeting_ref=JourneyMeetingRef(
                                                                        value='',
                                                                        ref='tap:60457_joining_457_2009-03-21/2009-03-22'
                                                                    ),
                                                                    description=MultilingualString(
                                                                        content=[
                                                                            'joining 60457 to 457 at BERLIN OSTBAHNHOF',
                                                                        ]
                                                                    ),
                                                                    reason=ReasonForMeetingEnumeration.JOINING
                                                                ),
                                                            ]
                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='tap:0084457_2009-03-21/2009-03-22-17',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointView(
                                                        scheduled_stop_point_ref=ScheduledStopPointRef(
                                                            value='',
                                                            ref='tap:008006050'
                                                        ),
                                                        name=MultilingualString(
                                                            content=[
                                                                'DRESDEN HBF',
                                                            ]
                                                        )
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(7, 8, 0, 0),
                                                        for_alighting=True
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(7, 10, 0, 0),
                                                        for_boarding=False
                                                    )
                                                ),
                                                Call(
                                                    id='tap:0084457_2009-03-21/2009-03-22-18',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointView(
                                                        scheduled_stop_point_ref=ScheduledStopPointRef(
                                                            value='',
                                                            ref='tap:008006006'
                                                        ),
                                                        name=MultilingualString(
                                                            content=[
                                                                'BAD SCHANDAU',
                                                            ]
                                                        )
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(7, 36, 0, 0),
                                                        for_alighting=True
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(7, 38, 0, 0),
                                                        for_boarding=False
                                                    )
                                                ),
                                                Call(
                                                    id='tap:0084457_2009-03-21/2009-03-22-19',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointView(
                                                        scheduled_stop_point_ref=ScheduledStopPointRef(
                                                            value='',
                                                            ref='tap:008009873'
                                                        ),
                                                        name=MultilingualString(
                                                            content=[
                                                                'SCHOENA(GR)',
                                                            ]
                                                        )
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(7, 45, 0, 0),
                                                        for_alighting=False
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(7, 45, 0, 0),
                                                        for_boarding=False
                                                    )
                                                ),
                                                Call(
                                                    id='tap:0084457_2009-03-21/2009-03-22-20',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointView(
                                                        scheduled_stop_point_ref=ScheduledStopPointRef(
                                                            value='',
                                                            ref='tap:005455659'
                                                        ),
                                                        name=MultilingualString(
                                                            content=[
                                                                'DECIN HLAVNI NADRAZI',
                                                            ]
                                                        )
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(7, 53, 0, 0),
                                                        for_alighting=False
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(7, 55, 0, 0),
                                                        for_boarding=False
                                                    )
                                                ),
                                                Call(
                                                    id='tap:0084457_2009-03-21/2009-03-22-21',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointView(
                                                        scheduled_stop_point_ref=ScheduledStopPointRef(
                                                            value='',
                                                            ref='tap:005453179'
                                                        ),
                                                        name=MultilingualString(
                                                            content=[
                                                                'USTI NAD LABEM HLAVNI NADRAZI',
                                                            ]
                                                        )
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(8, 12, 0, 0),
                                                        for_alighting=True
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(8, 14, 0, 0),
                                                        for_boarding=False
                                                    )
                                                ),
                                                Call(
                                                    id='tap:0084457_2009-03-21/2009-03-22-22',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointView(
                                                        scheduled_stop_point_ref=ScheduledStopPointRef(
                                                            value='',
                                                            ref='tap:005457256'
                                                        ),
                                                        name=MultilingualString(
                                                            content=[
                                                                'PRAHA-HOLESOVICE',
                                                            ]
                                                        )
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(9, 18, 0, 0),
                                                        for_alighting=True
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(9, 46, 0, 0),
                                                        for_boarding=False
                                                    )
                                                ),
                                                Call(
                                                    id='tap:0084457_2009-03-21/2009-03-22-23',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointView(
                                                        scheduled_stop_point_ref=ScheduledStopPointRef(
                                                            value='',
                                                            ref='tap:005457076'
                                                        ),
                                                        name=MultilingualString(
                                                            content=[
                                                                'PRAHA HLAVNI NADRAZI',
                                                            ]
                                                        )
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(9, 56, 0, 0),
                                                        journey_meetings=JourneyMeetingViewsRelStructure(
                                                            journey_meeting_ref_or_journey_meeting_view=[
                                                                JourneyMeetingView(
                                                                    journey_meeting_ref=JourneyMeetingRef(
                                                                        value='',
                                                                        ref='tap:60457_splitting_457_2009-03-21/2009-03-22'
                                                                    ),
                                                                    description=MultilingualString(
                                                                        content=[
                                                                            'splitting 60457 from 457 at PRAHA HLAVNI NADRAZI',
                                                                        ]
                                                                    ),
                                                                    reason=ReasonForMeetingEnumeration.SPLITTING
                                                                ),
                                                            ]
                                                        )
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                            ]
                                        ),
                                        facilities=ServiceFacilitySetsRelStructure(
                                            restricted_service_facility_set_ref_or_service_facility_set_ref_or_service_facility_set=[
                                                ServiceFacilitySet(
                                                    id='tap:0084457_2009-03-21/2009-03-22',
                                                    version='any',
                                                    provided_by_ref=OrganisationRefStructure(
                                                        value='',
                                                        ref='tap:operates@0084'
                                                    ),
                                                    accommodation_facility_list=AccommodationFacilityList(
                                                        value=[
                                                            AccommodationFacilityEnumeration.DOUBLE_SLEEPER,
                                                            AccommodationFacilityEnumeration.COUCHETTE,
                                                            AccommodationFacilityEnumeration.SINGLE_SLEEPER,
                                                        ]
                                                    ),
                                                    couchette_facility_list=CouchetteFacilityList(
                                                        value=[
                                                            CouchetteFacilityEnumeration.T2,
                                                            CouchetteFacilityEnumeration.T3,
                                                        ]
                                                    ),
                                                    luggage_carriage_facility_list=LuggageCarriageFacilityList(
                                                        value=[
                                                            LuggageCarriageEnumeration.CYCLES_ALLOWED_WITH_RESERVATION,
                                                        ]
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='tap:008060457_2008-12-15/2009-06-13',
                                        version='any',
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='X02'
                                                ),
                                            ]
                                        ),
                                        choice=LineView(
                                            public_code=PublicCodeStructure(
                                                value='60457'
                                            ),
                                            transport_mode=AllPublicTransportModesEnumeration.RAIL
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='tap:008060457_2008-12-15/2009-06-13-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointView(
                                                        scheduled_stop_point_ref=ScheduledStopPointRef(
                                                            value='',
                                                            ref='tap:008003004'
                                                        ),
                                                        name=MultilingualString(
                                                            content=[
                                                                'BERLIN OSTBAHNHOF',
                                                            ]
                                                        )
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(5, 0, 0, 0)
                                                    )
                                                ),
                                                Call(
                                                    id='tap:008060457_2008-12-15/2009-06-13-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointView(
                                                        scheduled_stop_point_ref=ScheduledStopPointRef(
                                                            value='',
                                                            ref='tap:008006050'
                                                        ),
                                                        name=MultilingualString(
                                                            content=[
                                                                'DRESDEN HBF',
                                                            ]
                                                        )
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(7, 8, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(7, 10, 0, 0)
                                                    )
                                                ),
                                                Call(
                                                    id='tap:008060457_2008-12-15/2009-06-13-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointView(
                                                        scheduled_stop_point_ref=ScheduledStopPointRef(
                                                            value='',
                                                            ref='tap:008006006'
                                                        ),
                                                        name=MultilingualString(
                                                            content=[
                                                                'BAD SCHANDAU',
                                                            ]
                                                        )
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(7, 36, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(7, 38, 0, 0)
                                                    )
                                                ),
                                                Call(
                                                    id='tap:008060457_2008-12-15/2009-06-13-4',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointView(
                                                        scheduled_stop_point_ref=ScheduledStopPointRef(
                                                            value='',
                                                            ref='tap:008009873'
                                                        ),
                                                        name=MultilingualString(
                                                            content=[
                                                                'SCHOENA(GR)',
                                                            ]
                                                        )
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(7, 45, 0, 0),
                                                        for_alighting=False
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(7, 45, 0, 0),
                                                        for_boarding=False
                                                    )
                                                ),
                                                Call(
                                                    id='tap:008060457_2008-12-15/2009-06-13-5',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointView(
                                                        scheduled_stop_point_ref=ScheduledStopPointRef(
                                                            value='',
                                                            ref='tap:005450719'
                                                        ),
                                                        name=MultilingualString(
                                                            content=[
                                                                'DECIN ST.HR.(SMER DECIN HL.N.)',
                                                            ]
                                                        )
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        for_alighting=False
                                                    ),
                                                    departure=DepartureStructure(
                                                        for_boarding=False
                                                    )
                                                ),
                                                Call(
                                                    id='tap:008060457_2008-12-15/2009-06-13-6',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointView(
                                                        scheduled_stop_point_ref=ScheduledStopPointRef(
                                                            value='',
                                                            ref='tap:005455659'
                                                        ),
                                                        name=MultilingualString(
                                                            content=[
                                                                'DECIN HLAVNI NADRAZI',
                                                            ]
                                                        )
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(7, 53, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(7, 55, 0, 0)
                                                    )
                                                ),
                                                Call(
                                                    id='tap:008060457_2008-12-15/2009-06-13-7',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointView(
                                                        scheduled_stop_point_ref=ScheduledStopPointRef(
                                                            value='',
                                                            ref='tap:005453179'
                                                        ),
                                                        name=MultilingualString(
                                                            content=[
                                                                'USTI NAD LABEM HLAVNI NADRAZI',
                                                            ]
                                                        )
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(8, 12, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(8, 14, 0, 0)
                                                    )
                                                ),
                                                Call(
                                                    id='tap:008060457_2008-12-15/2009-06-13-8',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointView(
                                                        scheduled_stop_point_ref=ScheduledStopPointRef(
                                                            value='',
                                                            ref='tap:005457256'
                                                        ),
                                                        name=MultilingualString(
                                                            content=[
                                                                'PRAHA-HOLESOVICE',
                                                            ]
                                                        )
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(9, 18, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(9, 18, 0, 0)
                                                    )
                                                ),
                                                Call(
                                                    id='tap:008060457_2008-12-15/2009-06-13-9',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointView(
                                                        scheduled_stop_point_ref=ScheduledStopPointRef(
                                                            value='',
                                                            ref='tap:005457076'
                                                        ),
                                                        name=MultilingualString(
                                                            content=[
                                                                'PRAHA HLAVNI NADRAZI',
                                                            ]
                                                        )
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(9, 56, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                            ]
                                        ),
                                        facilities=ServiceFacilitySetsRelStructure(
                                            restricted_service_facility_set_ref_or_service_facility_set_ref_or_service_facility_set=[
                                                ServiceFacilitySet(
                                                    id='tap:008060457_2008-12-15/2009-06-13',
                                                    version='any',
                                                    provided_by_ref=OrganisationRefStructure(
                                                        value='',
                                                        ref='tap:operates@0080'
                                                    ),
                                                    accommodation_facility_list=AccommodationFacilityList(
                                                        value=[
                                                            AccommodationFacilityEnumeration.SEATING,
                                                        ]
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='tap:0054456_2008-12-14/2009-12-12',
                                        version='any',
                                        short_name=MultilingualString(
                                            content=[
                                                'Phoenix',
                                            ]
                                        ),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='X03'
                                                ),
                                            ]
                                        ),
                                        choice=LineView(
                                            public_code=PublicCodeStructure(
                                                value='456'
                                            ),
                                            transport_mode=AllPublicTransportModesEnumeration.RAIL
                                        ),
                                        parts=JourneyPartsRelStructure(
                                            journey_part_ref_or_journey_part=[
                                                JourneyPart(
                                                    id='tap:0054456_2008-12-14/2009-12-12_005457076_008006050',
                                                    version='any',
                                                    description=MultilingualString(
                                                        content=[
                                                            'PRAHA HLAVNI NADRAZI - tap:008003004',
                                                        ]
                                                    ),
                                                    main_part_ref=JourneyPartRefStructure(
                                                        value='',
                                                        ref='tap:0054456_2008-12-14/2009-12-12_005457076'
                                                    ),
                                                    from_stop_point_ref=ScheduledStopPointRefStructure(
                                                        value='',
                                                        ref='tap:005457076'
                                                    ),
                                                    to_stop_point_ref=ScheduledStopPointRefStructure(
                                                        value='',
                                                        ref='tap:008006050'
                                                    ),
                                                    start_time=XmlTime(18, 29, 0, 0),
                                                    end_time=XmlTime(20, 47, 0, 0)
                                                ),
                                                JourneyPart(
                                                    id='tap:0054456_2008-12-14/2009-12-12_005457076_008003004',
                                                    version='any',
                                                    description=MultilingualString(
                                                        content=[
                                                            'PRAHA HLAVNI NADRAZI - tap:008003004',
                                                        ]
                                                    ),
                                                    main_part_ref=JourneyPartRefStructure(
                                                        value='',
                                                        ref='tap:0054456_2008-12-14/2009-12-12_005457076'
                                                    ),
                                                    from_stop_point_ref=ScheduledStopPointRefStructure(
                                                        value='',
                                                        ref='tap:005457076'
                                                    ),
                                                    to_stop_point_ref=ScheduledStopPointRefStructure(
                                                        value='',
                                                        ref='tap:008003004'
                                                    ),
                                                    start_time=XmlTime(18, 29, 0, 0),
                                                    end_time=XmlTime(23, 34, 0, 0)
                                                ),
                                            ]
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='tap:0054456_2008-12-14/2009-12-12-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointView(
                                                        scheduled_stop_point_ref=ScheduledStopPointRef(
                                                            value='',
                                                            ref='tap:005457076'
                                                        ),
                                                        name=MultilingualString(
                                                            content=[
                                                                'PRAHA HLAVNI NADRAZI',
                                                            ]
                                                        )
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(18, 29, 0, 0),
                                                        journey_meetings=JourneyMeetingViewsRelStructure(
                                                            journey_meeting_ref_or_journey_meeting_view=[
                                                                JourneyMeetingView(
                                                                    journey_meeting_ref=JourneyMeetingRef(
                                                                        value='',
                                                                        ref='tap:60456_joining_456_2008-12-14/2009-12-12'
                                                                    ),
                                                                    description=MultilingualString(
                                                                        content=[
                                                                            'joining 60456 to 456 at PRAHA HLAVNI NADRAZI',
                                                                        ]
                                                                    ),
                                                                    reason=ReasonForMeetingEnumeration.JOINING
                                                                ),
                                                                JourneyMeetingView(
                                                                    journey_meeting_ref=JourneyMeetingRef(
                                                                        value='',
                                                                        ref='tap:458_joining_456_2008-12-14/2009-12-12'
                                                                    ),
                                                                    description=MultilingualString(
                                                                        content=[
                                                                            'joining 458 to 456 at PRAHA HLAVNI NADRAZI',
                                                                        ]
                                                                    ),
                                                                    reason=ReasonForMeetingEnumeration.JOINING
                                                                ),
                                                            ]
                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='tap:0054456_2008-12-14/2009-12-12-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointView(
                                                        scheduled_stop_point_ref=ScheduledStopPointRef(
                                                            value='',
                                                            ref='tap:005457256'
                                                        ),
                                                        name=MultilingualString(
                                                            content=[
                                                                'PRAHA-HOLESOVICE',
                                                            ]
                                                        )
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(18, 38, 0, 0),
                                                        for_alighting=False
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(18, 40, 0, 0),
                                                        for_boarding=True
                                                    )
                                                ),
                                                Call(
                                                    id='tap:0054456_2008-12-14/2009-12-12-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointView(
                                                        scheduled_stop_point_ref=ScheduledStopPointRef(
                                                            value='',
                                                            ref='tap:005453179'
                                                        ),
                                                        name=MultilingualString(
                                                            content=[
                                                                'USTI NAD LABEM HLAVNI NADRAZI',
                                                            ]
                                                        )
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(19, 43, 0, 0),
                                                        for_alighting=False
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(19, 44, 0, 0),
                                                        for_boarding=True
                                                    )
                                                ),
                                                Call(
                                                    id='tap:0054456_2008-12-14/2009-12-12-4',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointView(
                                                        scheduled_stop_point_ref=ScheduledStopPointRef(
                                                            value='',
                                                            ref='tap:005455659'
                                                        ),
                                                        name=MultilingualString(
                                                            content=[
                                                                'DECIN HLAVNI NADRAZI',
                                                            ]
                                                        )
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(20, 0, 0, 0),
                                                        for_alighting=False
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(20, 2, 0, 0),
                                                        for_boarding=False
                                                    )
                                                ),
                                                Call(
                                                    id='tap:0054456_2008-12-14/2009-12-12-5',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointView(
                                                        scheduled_stop_point_ref=ScheduledStopPointRef(
                                                            value='',
                                                            ref='tap:008009873'
                                                        ),
                                                        name=MultilingualString(
                                                            content=[
                                                                'SCHOENA(GR)',
                                                            ]
                                                        ),
                                                        stop_type=StopTypeEnumeration.OTHER
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(20, 10, 0, 0),
                                                        for_alighting=False
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(20, 10, 0, 0),
                                                        for_boarding=False
                                                    )
                                                ),
                                                Call(
                                                    id='tap:0054456_2008-12-14/2009-12-12-6',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointView(
                                                        scheduled_stop_point_ref=ScheduledStopPointRef(
                                                            value='',
                                                            ref='tap:008006006'
                                                        ),
                                                        name=MultilingualString(
                                                            content=[
                                                                'BAD SCHANDAU',
                                                            ]
                                                        )
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(20, 17, 0, 0),
                                                        for_alighting=False
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(20, 19, 0, 0),
                                                        for_boarding=True
                                                    )
                                                ),
                                                Call(
                                                    id='tap:0054456_2008-12-14/2009-12-12-7',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointView(
                                                        scheduled_stop_point_ref=ScheduledStopPointRef(
                                                            value='',
                                                            ref='tap:008006050'
                                                        ),
                                                        name=MultilingualString(
                                                            content=[
                                                                'DRESDEN HBF',
                                                            ]
                                                        )
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(20, 47, 0, 0),
                                                        for_alighting=False,
                                                        journey_meetings=JourneyMeetingViewsRelStructure(
                                                            journey_meeting_ref_or_journey_meeting_view=[
                                                                JourneyMeetingView(
                                                                    journey_meeting_ref=JourneyMeetingRef(
                                                                        value='',
                                                                        ref='tap:458_splitting_456_2008-12-14/2009-12-12'
                                                                    ),
                                                                    description=MultilingualString(
                                                                        content=[
                                                                            'splitting 458 from 456 at DRESDEN HBF',
                                                                        ]
                                                                    ),
                                                                    reason=ReasonForMeetingEnumeration.SPLITTING
                                                                ),
                                                            ]
                                                        )
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(20, 51, 0, 0),
                                                        for_boarding=True
                                                    )
                                                ),
                                                Call(
                                                    id='tap:0054456_2008-12-14/2009-12-12-8',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointView(
                                                        scheduled_stop_point_ref=ScheduledStopPointRef(
                                                            value='',
                                                            ref='tap:008003424'
                                                        )
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(23, 14, 0, 0),
                                                        for_alighting=False
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(23, 16, 0, 0),
                                                        for_boarding=True
                                                    )
                                                ),
                                                Call(
                                                    id='tap:0054456_2008-12-14/2009-12-12-9',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointView(
                                                        scheduled_stop_point_ref=ScheduledStopPointRef(
                                                            value='',
                                                            ref='tap:008003004'
                                                        ),
                                                        name=MultilingualString(
                                                            content=[
                                                                'BERLIN OSTBAHNHOF',
                                                            ]
                                                        )
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(23, 34, 0, 0),
                                                        for_alighting=False,
                                                        journey_meetings=JourneyMeetingViewsRelStructure(
                                                            journey_meeting_ref_or_journey_meeting_view=[
                                                                JourneyMeetingView(
                                                                    journey_meeting_ref=JourneyMeetingRef(
                                                                        value='',
                                                                        ref='tap:60456_splitting_456_2008-12-14/2009-12-12'
                                                                    ),
                                                                    description=MultilingualString(
                                                                        content=[
                                                                            'splitting 60456 from 456 at BERLIN OSTBAHNHOF',
                                                                        ]
                                                                    ),
                                                                    reason=ReasonForMeetingEnumeration.SPLITTING
                                                                ),
                                                            ]
                                                        )
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(0, 22, 0, 0),
                                                        day_offset=1,
                                                        for_boarding=True
                                                    )
                                                ),
                                                Call(
                                                    id='tap:0054456_2008-12-14/2009-12-12-10',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointView(
                                                        scheduled_stop_point_ref=ScheduledStopPointRef(
                                                            value='',
                                                            ref='tap:008065969'
                                                        ),
                                                        name=MultilingualString(
                                                            content=[
                                                                'BERLIN HBF',
                                                            ]
                                                        )
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(0, 29, 0, 0),
                                                        for_alighting=False
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(0, 32, 0, 0),
                                                        for_boarding=True
                                                    )
                                                ),
                                                Call(
                                                    id='tap:0054456_2008-12-14/2009-12-12-11',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointView(
                                                        scheduled_stop_point_ref=ScheduledStopPointRef(
                                                            value='',
                                                            ref='tap:008013552'
                                                        ),
                                                        name=MultilingualString(
                                                            content=[
                                                                'HANNOVER HBF',
                                                            ]
                                                        )
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(2, 15, 0, 0),
                                                        for_alighting=False
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(3, 4, 0, 0),
                                                        for_boarding=False
                                                    )
                                                ),
                                                Call(
                                                    id='tap:0054456_2008-12-14/2009-12-12-12',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointView(
                                                        scheduled_stop_point_ref=ScheduledStopPointRef(
                                                            value='',
                                                            ref='tap:008013597'
                                                        ),
                                                        name=MultilingualString(
                                                            content=[
                                                                'BIELEFELD HBF',
                                                            ]
                                                        )
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(3, 56, 0, 0),
                                                        for_alighting=True
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(3, 58, 0, 0),
                                                        for_boarding=False
                                                    )
                                                ),
                                                Call(
                                                    id='tap:0054456_2008-12-14/2009-12-12-13',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointView(
                                                        scheduled_stop_point_ref=ScheduledStopPointRef(
                                                            value='',
                                                            ref='tap:008010002'
                                                        ),
                                                        name=MultilingualString(
                                                            content=[
                                                                'HAMM(WESTF)',
                                                            ]
                                                        )
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(4, 29, 0, 0),
                                                        for_alighting=True
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(4, 31, 0, 0),
                                                        for_boarding=False
                                                    )
                                                ),
                                                Call(
                                                    id='tap:0054456_2008-12-14/2009-12-12-14',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointView(
                                                        scheduled_stop_point_ref=ScheduledStopPointRef(
                                                            value='',
                                                            ref='tap:008010053'
                                                        ),
                                                        name=MultilingualString(
                                                            content=[
                                                                'DORTMUND HBF',
                                                            ]
                                                        )
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(4, 50, 0, 0),
                                                        for_alighting=True
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(5, 0, 0, 0),
                                                        for_boarding=False
                                                    )
                                                ),
                                                Call(
                                                    id='tap:0054456_2008-12-14/2009-12-12-15',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointView(
                                                        scheduled_stop_point_ref=ScheduledStopPointRef(
                                                            value='',
                                                            ref='tap:008008143'
                                                        ),
                                                        name=MultilingualString(
                                                            content=[
                                                                'WUPPERTAL HBF',
                                                            ]
                                                        )
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(5, 39, 0, 0),
                                                        for_alighting=True
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(5, 41, 0, 0),
                                                        for_boarding=False
                                                    )
                                                ),
                                                Call(
                                                    id='tap:0054456_2008-12-14/2009-12-12-16',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointView(
                                                        scheduled_stop_point_ref=ScheduledStopPointRef(
                                                            value='',
                                                            ref='tap:008015458'
                                                        ),
                                                        name=MultilingualString(
                                                            content=[
                                                                'KOELN HBF',
                                                            ]
                                                        )
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(6, 14, 0, 0),
                                                        for_alighting=True
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(6, 17, 0, 0),
                                                        for_boarding=False
                                                    )
                                                ),
                                                Call(
                                                    id='tap:0054456_2008-12-14/2009-12-12-17',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointView(
                                                        scheduled_stop_point_ref=ScheduledStopPointRef(
                                                            value='',
                                                            ref='tap:008008094'
                                                        ),
                                                        name=MultilingualString(
                                                            content=[
                                                                'DUESSELDORF HBF',
                                                            ]
                                                        )
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(6, 54, 0, 0),
                                                        for_alighting=True
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(6, 57, 0, 0),
                                                        for_boarding=False
                                                    )
                                                ),
                                                Call(
                                                    id='tap:0054456_2008-12-14/2009-12-12-18',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointView(
                                                        scheduled_stop_point_ref=ScheduledStopPointRef(
                                                            value='',
                                                            ref='tap:008010316'
                                                        ),
                                                        name=MultilingualString(
                                                            content=[
                                                                'DUISBURG HBF',
                                                            ]
                                                        )
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(7, 15, 0, 0),
                                                        for_alighting=True
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(7, 30, 0, 0),
                                                        for_boarding=False
                                                    )
                                                ),
                                                Call(
                                                    id='tap:0054456_2008-12-14/2009-12-12-19',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointView(
                                                        scheduled_stop_point_ref=ScheduledStopPointRef(
                                                            value='',
                                                            ref='tap:008010263'
                                                        ),
                                                        name=MultilingualString(
                                                            content=[
                                                                'OBERHAUSEN HBF',
                                                            ]
                                                        )
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(7, 37, 0, 0),
                                                        for_alighting=True
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(7, 41, 0, 0),
                                                        for_boarding=False
                                                    )
                                                ),
                                                Call(
                                                    id='tap:0054456_2008-12-14/2009-12-12-20',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointView(
                                                        scheduled_stop_point_ref=ScheduledStopPointRef(
                                                            value='',
                                                            ref='tap:008010288'
                                                        ),
                                                        name=MultilingualString(
                                                            content=[
                                                                'EMMERICH',
                                                            ]
                                                        )
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(8, 24, 0, 0),
                                                        for_alighting=True
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(8, 54, 0, 0),
                                                        for_boarding=False
                                                    )
                                                ),
                                                Call(
                                                    id='tap:0054456_2008-12-14/2009-12-12-21',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointView(
                                                        scheduled_stop_point_ref=ScheduledStopPointRef(
                                                            value='',
                                                            ref='tap:008010289'
                                                        ),
                                                        name=MultilingualString(
                                                            content=[
                                                                'EMMERICH(GR)',
                                                            ]
                                                        ),
                                                        stop_type=StopTypeEnumeration.OTHER
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(9, 4, 0, 0),
                                                        for_alighting=False
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(9, 4, 0, 0),
                                                        for_boarding=False
                                                    )
                                                ),
                                                Call(
                                                    id='tap:0054456_2008-12-14/2009-12-12-22',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointView(
                                                        scheduled_stop_point_ref=ScheduledStopPointRef(
                                                            value='',
                                                            ref='tap:008400071'
                                                        ),
                                                        name=MultilingualString(
                                                            content=[
                                                                'ARNHEM',
                                                            ]
                                                        )
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(9, 22, 0, 0),
                                                        for_alighting=True
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(9, 25, 0, 0),
                                                        for_boarding=False
                                                    )
                                                ),
                                                Call(
                                                    id='tap:0054456_2008-12-14/2009-12-12-23',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointView(
                                                        scheduled_stop_point_ref=ScheduledStopPointRef(
                                                            value='',
                                                            ref='tap:008400621'
                                                        ),
                                                        name=MultilingualString(
                                                            content=[
                                                                'UTRECHT CENTRAAL',
                                                            ]
                                                        )
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(9, 58, 0, 0),
                                                        for_alighting=True
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(10, 2, 0, 0),
                                                        for_boarding=False
                                                    )
                                                ),
                                                Call(
                                                    id='tap:0054456_2008-12-14/2009-12-12-24',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointView(
                                                        scheduled_stop_point_ref=ScheduledStopPointRef(
                                                            value='',
                                                            ref='tap:008400058'
                                                        ),
                                                        name=MultilingualString(
                                                            content=[
                                                                'AMSTERDAM CENTRAAL',
                                                            ]
                                                        )
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(10, 29, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                            ]
                                        ),
                                        facilities=ServiceFacilitySetsRelStructure(
                                            restricted_service_facility_set_ref_or_service_facility_set_ref_or_service_facility_set=[
                                                ServiceFacilitySet(
                                                    id='tap:0054456_2008-12-14/2009-12-12_1',
                                                    version='any',
                                                    provided_by_ref=OrganisationRefStructure(
                                                        value='',
                                                        ref='tap:operates@0080'
                                                    ),
                                                    accommodation_facility_list=AccommodationFacilityList(
                                                        value=[
                                                            AccommodationFacilityEnumeration.DOUBLE_SLEEPER,
                                                        ]
                                                    ),
                                                    couchette_facility_list=CouchetteFacilityList(
                                                        value=[
                                                            CouchetteFacilityEnumeration.T2,
                                                            CouchetteFacilityEnumeration.T3,
                                                        ]
                                                    )
                                                ),
                                                ServiceFacilitySet(
                                                    id='tap:005460456_2008-12-14/2009-12-12_2',
                                                    version='any',
                                                    accommodation_access_list=AccommodationAccessList(
                                                        value=[
                                                            AccommodationAccessEnumeration.RESERVATION,
                                                        ]
                                                    ),
                                                    accommodation_facility_list=AccommodationFacilityList(
                                                        value=[
                                                            AccommodationFacilityEnumeration.DOUBLE_SLEEPER,
                                                        ]
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='tap:005460456_2008-12-14/2009-12-12',
                                        version='any',
                                        short_name=MultilingualString(
                                            content=[
                                                'Kopernikus',
                                            ]
                                        ),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='X04'
                                                ),
                                            ]
                                        ),
                                        choice=LineView(
                                            public_code=PublicCodeStructure(
                                                value='60456'
                                            ),
                                            transport_mode=AllPublicTransportModesEnumeration.RAIL
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='tap:005460456_2008-12-14/2009-12-12-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointView(
                                                        scheduled_stop_point_ref=ScheduledStopPointRef(
                                                            value='',
                                                            ref='tap:005457076'
                                                        ),
                                                        name=MultilingualString(
                                                            content=[
                                                                'PRAHA HLAVNI NADRAZI',
                                                            ]
                                                        )
                                                    ),
                                                    arrival=ArrivalStructure(

                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(18, 29, 0, 0)
                                                    )
                                                ),
                                                Call(
                                                    id='tap:005460456_2008-12-14/2009-12-12-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointView(
                                                        scheduled_stop_point_ref=ScheduledStopPointRef(
                                                            value='',
                                                            ref='tap:005457256'
                                                        ),
                                                        name=MultilingualString(
                                                            content=[
                                                                'PRAHA-HOLESOVICE',
                                                            ]
                                                        )
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(18, 38, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(18, 40, 0, 0)
                                                    )
                                                ),
                                                Call(
                                                    id='tap:005460456_2008-12-14/2009-12-12-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointView(
                                                        scheduled_stop_point_ref=ScheduledStopPointRef(
                                                            value='',
                                                            ref='tap:005453179'
                                                        ),
                                                        name=MultilingualString(
                                                            content=[
                                                                'USTI NAD LABEM HLAVNI NADRAZI',
                                                            ]
                                                        )
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(19, 43, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(19, 44, 0, 0)
                                                    )
                                                ),
                                                Call(
                                                    id='tap:005460456_2008-12-14/2009-12-12-4',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointView(
                                                        scheduled_stop_point_ref=ScheduledStopPointRef(
                                                            value='',
                                                            ref='tap:005455659'
                                                        ),
                                                        name=MultilingualString(
                                                            content=[
                                                                'DECIN HLAVNI NADRAZI',
                                                            ]
                                                        )
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(20, 0, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(20, 2, 0, 0)
                                                    )
                                                ),
                                                Call(
                                                    id='tap:005460456_2008-12-14/2009-12-12-5',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointView(
                                                        scheduled_stop_point_ref=ScheduledStopPointRef(
                                                            value='',
                                                            ref='tap:008009873'
                                                        ),
                                                        name=MultilingualString(
                                                            content=[
                                                                'SCHOENA(GR)',
                                                            ]
                                                        )
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(20, 10, 0, 0),
                                                        for_alighting=True,
                                                        choice=QuayAssignmentView(
                                                            quay_name=MultilingualString(
                                                                content=[
                                                                    '17',
                                                                ]
                                                            )
                                                        )
                                                    ),
                                                    departure=DepartureStructure(
                                                        for_boarding=False
                                                    )
                                                ),
                                                Call(
                                                    id='tap:005460456_2008-12-14/2009-12-12-6',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointView(
                                                        scheduled_stop_point_ref=ScheduledStopPointRef(
                                                            value='',
                                                            ref='tap:008006006'
                                                        ),
                                                        name=MultilingualString(
                                                            content=[
                                                                'BAD SCHANDAU',
                                                            ]
                                                        )
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(20, 17, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(20, 19, 0, 0)
                                                    )
                                                ),
                                                Call(
                                                    id='tap:005460456_2008-12-14/2009-12-12-7',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointView(
                                                        scheduled_stop_point_ref=ScheduledStopPointRef(
                                                            value='',
                                                            ref='tap:008006050'
                                                        ),
                                                        name=MultilingualString(
                                                            content=[
                                                                'DRESDEN HBF',
                                                            ]
                                                        )
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(20, 47, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(20, 51, 0, 0)
                                                    )
                                                ),
                                                Call(
                                                    id='tap:005460456_2008-12-14/2009-12-12-8',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointView(
                                                        scheduled_stop_point_ref=ScheduledStopPointRef(
                                                            value='',
                                                            ref='tap:008003424'
                                                        )
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(23, 14, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(23, 16, 0, 0)
                                                    )
                                                ),
                                                Call(
                                                    id='tap:005460456_2008-12-14/2009-12-12-9',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointView(
                                                        scheduled_stop_point_ref=ScheduledStopPointRef(
                                                            value='',
                                                            ref='tap:008003004'
                                                        ),
                                                        name=MultilingualString(
                                                            content=[
                                                                'BERLIN OSTBAHNHOF',
                                                            ]
                                                        )
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(23, 34, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(

                                                    )
                                                ),
                                            ]
                                        ),
                                        facilities=ServiceFacilitySetsRelStructure(
                                            restricted_service_facility_set_ref_or_service_facility_set_ref_or_service_facility_set=[
                                                ServiceFacilitySet(
                                                    id='tap:005460456_2008-12-14/2009-12-12',
                                                    version='any',
                                                    provided_by_ref=OrganisationRefStructure(
                                                        value='',
                                                        ref='tap:operates@0080'
                                                    ),
                                                    fare_classes=FareClasses(
                                                        value=[
                                                            FareClassEnumeration.SECOND_CLASS,
                                                        ]
                                                    ),
                                                    accommodation_facility_list=AccommodationFacilityList(
                                                        value=[
                                                            AccommodationFacilityEnumeration.SEATING,
                                                        ]
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            notices=NoticesInFrameRelStructure(
                                notice=[
                                    Notice(
                                        id='tap:FootNode_0084457_2009-03-21/2009-03-22_1',
                                        version='any',
                                        text=MultilingualString(
                                            lang='de',
                                            content=[
                                                'reservierungspflichtig',
                                            ]
                                        )
                                    ),
                                    Notice(
                                        id='tap:FootNode_0084457_2009-03-21/2009-03-22_2',
                                        version='any',
                                        text=MultilingualString(
                                            lang='en',
                                            content=[
                                                'reservation compulsory',
                                            ]
                                        )
                                    ),
                                ]
                            ),
                            journey_meetings=JourneyMeetingsInFrameRelStructure(
                                journey_meeting=[
                                    JourneyMeeting(
                                        id='tap:60457_joining_457_2009-03-21/2009-03-22',
                                        version='any',
                                        at_stop_point_ref=ScheduledStopPointRefStructure(
                                            value='',
                                            ref='tap:StopPoint:008003004'
                                        ),
                                        choice=[
                                            JourneyMeetingVersionStructure.FromJourneyRef(
                                                value='',
                                                ref='tap:VehicleJourney:0084457_2009-03-21/2009-03-22'
                                            ),
                                            JourneyMeetingVersionStructure.ToJourneyRef(
                                                value='',
                                                ref='tap:VehicleJourney:008060457_2009-03-21/2009-03-22'
                                            ),
                                        ],
                                        description=MultilingualString(
                                            content=[
                                                'joining 60457 to 457 at BERLIN OSTBAHNHOF',
                                            ]
                                        ),
                                        reason=ReasonForMeetingEnumeration.JOINING
                                    ),
                                    JourneyMeeting(
                                        id='tap:60457_splitting_457_2009-03-21/2009-03-22',
                                        version='any',
                                        at_stop_point_ref=ScheduledStopPointRefStructure(
                                            value='',
                                            ref='tap:StopPoint:005457076'
                                        ),
                                        choice=[
                                            JourneyMeetingVersionStructure.FromJourneyRef(
                                                value='',
                                                ref='tap:VehicleJourney:0084457_2009-03-21/2009-03-22'
                                            ),
                                            JourneyMeetingVersionStructure.ToJourneyRef(
                                                value='',
                                                ref='tap:VehicleJourney:008060457_2009-03-21/2009-03-22'
                                            ),
                                        ],
                                        description=MultilingualString(
                                            content=[
                                                'splitting 60457 from 457 at PRAHA HLAVNI NADRAZI',
                                            ]
                                        ),
                                        reason=ReasonForMeetingEnumeration.SPLITTING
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
