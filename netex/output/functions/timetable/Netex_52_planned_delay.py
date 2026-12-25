from decimal import Decimal
from netex.models.all_public_transport_modes_enumeration import AllPublicTransportModesEnumeration
from netex.models.arrival_structure import ArrivalStructure
from netex.models.availability_condition_ref import AvailabilityConditionRef
from netex.models.call import Call
from netex.models.calls_rel_structure import CallsRelStructure
from netex.models.codespace import Codespace
from netex.models.codespace_ref_structure import CodespaceRefStructure
from netex.models.codespaces_rel_structure import CodespacesRelStructure
from netex.models.data_objects_rel_structure import DataObjectsRelStructure
from netex.models.departure_structure import DepartureStructure
from netex.models.entity_in_version_structure import AvailabilityCondition
from netex.models.entity_in_version_structure import ValidityConditionsRelStructure
from netex.models.general_version_frame_structure import CompositeFrame
from netex.models.general_version_frame_structure import FramesRelStructure
from netex.models.journeys_in_frame_rel_structure import JourneysInFrameRelStructure
from netex.models.line import Line
from netex.models.line_ref import LineRef
from netex.models.lines_in_frame_rel_structure import LinesInFrameRelStructure
from netex.models.locale import Locale
from netex.models.location_structure_2 import LocationStructure2
from netex.models.multilingual_string import MultilingualString
from netex.models.notice import Notice
from netex.models.notice_assignment import NoticeAssignment
from netex.models.notice_assignments_rel_structure import NoticeAssignmentsRelStructure
from netex.models.notice_ref import NoticeRef
from netex.models.notices_in_frame_rel_structure import NoticesInFrameRelStructure
from netex.models.operator import Operator
from netex.models.operator_ref import OperatorRef
from netex.models.organisation_type_enumeration import OrganisationTypeEnumeration
from netex.models.organisations_in_frame_rel_structure import OrganisationsInFrameRelStructure
from netex.models.participant_ref import ParticipantRef
from netex.models.public_code_structure import PublicCodeStructure
from netex.models.publication_delivery import PublicationDelivery
from netex.models.resource_frame import ResourceFrame
from netex.models.scheduled_stop_point import ScheduledStopPoint
from netex.models.scheduled_stop_point_ref import ScheduledStopPointRef
from netex.models.scheduled_stop_points_in_frame_rel_structure import ScheduledStopPointsInFrameRelStructure
from netex.models.service_alteration_enumeration import ServiceAlterationEnumeration
from netex.models.service_calendar import ServiceCalendar
from netex.models.service_calendar_frame import ServiceCalendarFrame
from netex.models.service_frame import ServiceFrame
from netex.models.service_journey import ServiceJourney
from netex.models.stop_type_enumeration import StopTypeEnumeration
from netex.models.timetable_frame import TimetableFrame
from netex.models.timing_point_status_enumeration import TimingPointStatusEnumeration
from netex.models.version_frame_defaults_structure import VersionFrameDefaultsStructure
from xsdata.models.datatype import XmlDate
from xsdata.models.datatype import XmlDateTime
from xsdata.models.datatype import XmlDuration
from xsdata.models.datatype import XmlTime


obj = PublicationDelivery(
    publication_timestamp=XmlDateTime(2010, 12, 17, 9, 30, 47),
    participant_ref=ParticipantRef(
        value='SYS001'
    ),
    publication_refresh_interval=XmlDuration("P1M"),
    description=MultilingualString(
        content=[
            ' An example that contains a service journey, that is delayed during some days.',
        ]
    ),
    data_objects=DataObjectsRelStructure(
        choice=[
            CompositeFrame(
                id='ch:cf',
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
                            id='ch:serviceframe',
                            version='1.0',
                            name=MultilingualString(
                                content=[
                                    'Stops for Winter timetable for route 24 ',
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
                                            ref='ch:1:Operator:1'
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
                            notices=NoticesInFrameRelStructure(
                                notice=[
                                    Notice(
                                        id='delay_notice',
                                        version='any',
                                        text=MultilingualString(
                                            content=[
                                                'During July the bus is delayed by 5 minutes due to construction work.',
                                            ]
                                        )
                                    ),
                                ]
                            )
                        ),
                        TimetableFrame(
                            id='ch:tf',
                            validity_conditions_or_valid_between=[
                                ValidityConditionsRelStructure(
                                    choice=[
                                        AvailabilityCondition(
                                            id='all_year_no_longer_available',
                                            version='any',
                                            description=MultilingualString(
                                                content=[
                                                    'regular run',
                                                ]
                                            ),
                                            from_date=XmlDateTime(2025, 1, 1, 0, 0, 0),
                                            to_date=XmlDateTime(2025, 12, 31, 23, 59, 59),
                                            is_available=False
                                        ),
                                        AvailabilityCondition(
                                            id='only_july',
                                            version='any',
                                            description=MultilingualString(
                                                content=[
                                                    'regular run',
                                                ]
                                            ),
                                            from_date=XmlDateTime(2025, 7, 1, 0, 0, 0),
                                            to_date=XmlDateTime(2025, 7, 31, 23, 59, 59)
                                        ),
                                        AvailabilityCondition(
                                            id='after_july',
                                            version='any',
                                            description=MultilingualString(
                                                content=[
                                                    'regular run',
                                                ]
                                            ),
                                            from_date=XmlDateTime(2025, 8, 1, 0, 0, 0),
                                            to_date=XmlDateTime(2025, 12, 31, 23, 59, 59)
                                        ),
                                        AvailabilityCondition(
                                            id='before_july',
                                            version='any',
                                            description=MultilingualString(
                                                content=[
                                                    'regular run',
                                                ]
                                            ),
                                            from_date=XmlDateTime(2025, 1, 1, 0, 0, 0),
                                            to_date=XmlDateTime(2025, 6, 30, 23, 59, 59)
                                        ),
                                    ]
                                ),
                            ],
                            version='1.0',
                            vehicle_journeys=JourneysInFrameRelStructure(
                                choice=[
                                    ServiceJourney(
                                        id='444',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityConditionRef(
                                                        value='',
                                                        version='any',
                                                        ref='all_year_no_longer_available'
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        description=MultilingualString(
                                            content=[
                                                'The original journey replaced by 444-1 and 444-2',
                                            ]
                                        ),
                                        service_alteration=ServiceAlterationEnumeration.REPLACED,
                                        departure_time=XmlTime(14, 20, 0, 0),
                                        choice=LineRef(
                                            value='',
                                            version='any',
                                            ref='mybus:LN_24'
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
                                                        for_alighting=False
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(14, 20, 0, 0)
                                                    ),
                                                    order=1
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
                                                        time=XmlTime(15, 10, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        for_boarding=False
                                                    ),
                                                    order=2
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='444-1',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityConditionRef(
                                                        value='',
                                                        version='any',
                                                        ref='before_july'
                                                    ),
                                                    AvailabilityConditionRef(
                                                        value='',
                                                        version='any',
                                                        ref='after_july'
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        derived_from_version_ref_attribute='any',
                                        derived_from_object_ref='444',
                                        description=MultilingualString(
                                            content=[
                                                'The replacement that is still the same',
                                            ]
                                        ),
                                        service_alteration=ServiceAlterationEnumeration.PLANNED,
                                        departure_time=XmlTime(14, 20, 0, 0),
                                        choice=LineRef(
                                            value='',
                                            version='any',
                                            ref='mybus:LN_24'
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='hde:sj_24o_01_001-1',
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
                                                        time=XmlTime(14, 20, 0, 0)
                                                    ),
                                                    order=1
                                                ),
                                                Call(
                                                    id='hde:sj_24o_01_003-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:SSP_077'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(15, 10, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        for_boarding=False
                                                    ),
                                                    order=2
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='444-2',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityConditionRef(
                                                        value='',
                                                        version='any',
                                                        ref='only_july'
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        derived_from_version_ref_attribute='any',
                                        derived_from_object_ref='444',
                                        description=MultilingualString(
                                            content=[
                                                'The delayed part in July',
                                            ]
                                        ),
                                        notice_assignments=NoticeAssignmentsRelStructure(
                                            sales_notice_assignment_or_notice_assignment_or_notice_assignment_view=[
                                                NoticeAssignment(
                                                    id='na:1',
                                                    version='any',
                                                    order=1,
                                                    notice_ref_or_group_of_notices_ref_or_notice=NoticeRef(
                                                        value='',
                                                        version='any',
                                                        ref='delay_notice'
                                                    )
                                                ),
                                            ]
                                        ),
                                        service_alteration=ServiceAlterationEnumeration.PLANNED,
                                        departure_time=XmlTime(14, 25, 0, 0),
                                        choice=LineRef(
                                            value='',
                                            version='any',
                                            ref='mybus:LN_24'
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='hde:sj_24o_01_001-2',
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
                                                        time=XmlTime(14, 25, 0, 0)
                                                    ),
                                                    order=1
                                                ),
                                                Call(
                                                    id='hde:sj_24o_01_003-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        version='any',
                                                        ref='mybus:SSP_077'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(15, 15, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        for_boarding=False
                                                    ),
                                                    order=2
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            )
                        ),
                        ServiceCalendarFrame(
                            id='ch:scf',
                            version='1.0',
                            service_calendar=ServiceCalendar(
                                id='hde:Calendar@2010',
                                version='any',
                                from_date=XmlDate(2025, 1, 1),
                                to_date=XmlDate(2025, 12, 31)
                            )
                        ),
                        ResourceFrame(
                            id='ch:rf',
                            version='1.0',
                            organisations=OrganisationsInFrameRelStructure(
                                organisation_dummy_or_transport_organisation_dummy=[
                                    Operator(
                                        id='ch:1:Operator:1',
                                        version='1.0',
                                        name=MultilingualString(
                                            content=[
                                                'The operator',
                                            ]
                                        ),
                                        locale=Locale(
                                            default_language='fr'
                                        ),
                                        organisation_type=[
                                            OrganisationTypeEnumeration.OPERATOR,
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
)
