from netex.models.all_public_transport_modes_enumeration import AllPublicTransportModesEnumeration
from netex.models.arrival_structure import ArrivalStructure
from netex.models.call import Call
from netex.models.calls_rel_structure import CallsRelStructure
from netex.models.codespace import Codespace
from netex.models.codespace_ref_structure import CodespaceRefStructure
from netex.models.codespaces_rel_structure import CodespacesRelStructure
from netex.models.data_objects_rel_structure import DataObjectsRelStructure
from netex.models.day_of_week_enumeration import DayOfWeekEnumeration
from netex.models.day_type_ref import DayTypeRef
from netex.models.day_type_refs_rel_structure import DayTypeRefsRelStructure
from netex.models.day_types_in_frame_rel_structure import DayTypesInFrameRelStructure
from netex.models.departure_structure import DepartureStructure
from netex.models.empty_type_2 import EmptyType2
from netex.models.entity_in_version_structure import AvailabilityCondition
from netex.models.entity_in_version_structure import DayType
from netex.models.entity_in_version_structure import DayTypesRelStructure
from netex.models.entity_in_version_structure import ValidityConditionsRelStructure
from netex.models.general_version_frame_structure import CompositeFrame
from netex.models.general_version_frame_structure import FramesRelStructure
from netex.models.holiday_type_enumeration import HolidayTypeEnumeration
from netex.models.journeys_in_frame_rel_structure import JourneysInFrameRelStructure
from netex.models.line_view import LineView
from netex.models.multilingual_string import MultilingualString
from netex.models.network_frame_topic_structure import NetworkFrameTopicStructure
from netex.models.notice_assignment_view import NoticeAssignmentView
from netex.models.notice_assignments_rel_structure import NoticeAssignmentsRelStructure
from netex.models.notice_ref import NoticeRef
from netex.models.operating_periods_in_frame_rel_structure import OperatingPeriodsInFrameRelStructure
from netex.models.operator_ref import OperatorRef
from netex.models.operator_view import OperatorView
from netex.models.participant_ref import ParticipantRef
from netex.models.properties_of_day_rel_structure import PropertiesOfDayRelStructure
from netex.models.property_of_day import PropertyOfDay
from netex.models.publication_delivery import PublicationDelivery
from netex.models.publication_request_structure import PublicationRequestStructure
from netex.models.scheduled_stop_point_ref import ScheduledStopPointRef
from netex.models.service_calendar_frame import ServiceCalendarFrame
from netex.models.service_facility_set import ServiceFacilitySet
from netex.models.service_facility_sets_rel_structure import ServiceFacilitySetsRelStructure
from netex.models.service_journey import ServiceJourney
from netex.models.timetable_frame import TimetableFrame
from netex.models.timetable_frame_ref import TimetableFrameRef
from netex.models.type_of_equipment import TypeOfEquipment
from netex.models.type_of_equipment_ref import TypeOfEquipmentRef
from netex.models.types_of_equipment_rel_structure import TypesOfEquipmentRelStructure
from netex.models.uic_operating_period import UicOperatingPeriod
from netex.models.version_frame_defaults_structure import VersionFrameDefaultsStructure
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
                    choice=EmptyType2.VALUE,
                    choice_1=[
                        TimetableFrameRef(
                            value='',
                            ref='uic:hack001'
                        ),
                    ]
                ),
            ]
        )
    ),
    publication_refresh_interval=XmlDuration("P1M"),
    description=MultilingualString(
        content=[
            'Draft Example of a UIC timetable in Netex  . Journeys  are dated',
        ]
    ),
    data_objects=DataObjectsRelStructure(
        choice=[
            CompositeFrame(
                id='uic:Cf_01',
                validity_conditions_or_valid_between=[
                    ValidityConditionsRelStructure(
                        choice=[
                            AvailabilityCondition(
                                id='uic:SC_01',
                                version='any',
                                from_date=XmlDateTime(2006, 11, 4, 12, 0, 0),
                                to_date=XmlDateTime(2006, 11, 4, 12, 0, 0)
                            ),
                        ]
                    ),
                ],
                version='1',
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
                        Codespace(
                            id='uicresp',
                            xmlns='uicresp',
                            xmlns_url='http://www.uic.org/responsibilities/',
                            description=MultilingualString(
                                content=[
                                    'UIC data',
                                ]
                            )
                        ),
                        Codespace(
                            id='uicorg',
                            xmlns='uicorg',
                            xmlns_url='http://www.uic.org/organisations/',
                            description=MultilingualString(
                                content=[
                                    'UIC organisation codes  ',
                                ]
                            )
                        ),
                        Codespace(
                            id='uicloc',
                            xmlns='uicloc',
                            xmlns_url='http://www.uic.orglocations/',
                            description=MultilingualString(
                                content=[
                                    'UIC location codes  ',
                                ]
                            )
                        ),
                    ]
                ),
                frame_defaults=VersionFrameDefaultsStructure(
                    default_codespace_ref=CodespaceRefStructure(
                        value='',
                        ref='uic'
                    )
                ),
                frames=FramesRelStructure(
                    common_frame=[
                        ServiceCalendarFrame(
                            id='uic:SC_01',
                            version='any',
                            day_types=DayTypesInFrameRelStructure(
                                day_type_dummy=[
                                    DayType(
                                        id='uic:DT_01',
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
                                        id='uic:DT_02',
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
                                ]
                            ),
                            operating_periods=OperatingPeriodsInFrameRelStructure(
                                operating_period_or_uic_operating_period=[
                                    UicOperatingPeriod(
                                        id='X01',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2006, 11, 4, 12, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2006, 7, 30, 12, 0, 0),
                                        valid_day_bits='11111001111101'
                                    ),
                                    UicOperatingPeriod(
                                        id='X02',
                                        version='any',
                                        from_operating_day_ref_or_from_date=XmlDateTime(2006, 11, 4, 12, 0, 0),
                                        to_operating_day_ref_or_to_date=XmlDateTime(2006, 11, 4, 12, 0, 0),
                                        valid_day_bits='1'
                                    ),
                                ]
                            )
                        ),
                        TimetableFrame(
                            id='uic:TIM_001',
                            validity_conditions_or_valid_between=[
                                ValidityConditionsRelStructure(
                                    choice=[
                                        AvailabilityCondition(
                                            id='uicvj:393',
                                            version='any',
                                            from_date=XmlDateTime(2006, 11, 4, 12, 0, 0),
                                            to_date=XmlDateTime(2006, 11, 4, 12, 0, 0),
                                            day_types=DayTypesRelStructure(
                                                day_type_ref_or_day_type_dummy=[
                                                    DayTypeRef(
                                                        value='',
                                                        ref='uic:DT_01'
                                                    ),
                                                ]
                                            )
                                        ),
                                    ]
                                ),
                            ],
                            version='any',
                            name=MultilingualString(
                                content=[
                                    'Uic Example of a very simple train timetable',
                                ]
                            ),
                            vehicle_modes=[
                                AllPublicTransportModesEnumeration.RAIL,
                            ],
                            vehicle_journeys=JourneysInFrameRelStructure(
                                choice=[
                                    ServiceJourney(
                                        id='uicvj:393',
                                        version='any',
                                        departure_time=XmlTime(11, 45, 0, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='X02'
                                                ),
                                            ]
                                        ),
                                        operator_ref_or_operator_view=OperatorView(
                                            operator_ref=OperatorRef(
                                                value='',
                                                ref='uicop:1174'
                                            ),
                                            name=MultilingualString(
                                                content=[
                                                    'Swedish Railways',
                                                ]
                                            )
                                        ),
                                        choice=LineView(
                                            transport_mode=AllPublicTransportModesEnumeration.RAIL
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='uicvj:393-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:7400731'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(11, 45, 0, 0, 0),
                                                        for_alighting=False
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(11, 45, 0, 0, 0),
                                                        for_boarding=True
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:393-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:7404994'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(12, 50, 0, 0, 0),
                                                        for_alighting=True
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(12, 50, 0, 0, 0),
                                                        for_boarding=True
                                                    ),
                                                    notice_assignments=NoticeAssignmentsRelStructure(
                                                        sales_notice_assignment_or_notice_assignment_or_notice_assignment_view=[
                                                            NoticeAssignmentView(
                                                                notice_ref=NoticeRef(
                                                                    value='\n\t\t\t\t\t\t\t\t\t\t\t',
                                                                    ref='ft001'
                                                                ),
                                                                text=MultilingualString(
                                                                    content=[
                                                                        'text for stop ',
                                                                    ]
                                                                )
                                                            ),
                                                        ]
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:393-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:7404212'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(13, 10, 0, 0, 0),
                                                        for_alighting=True
                                                    ),
                                                    departure=DepartureStructure(
                                                        for_boarding=False
                                                    )
                                                ),
                                            ]
                                        ),
                                        facilities=ServiceFacilitySetsRelStructure(
                                            restricted_service_facility_set_ref_or_service_facility_set_ref_or_service_facility_set=[
                                                ServiceFacilitySet(
                                                    id='uicvj:393',
                                                    version='any',
                                                    other_facilities=TypesOfEquipmentRelStructure(
                                                        type_of_equipment_ref_or_type_of_equipment=[
                                                            TypeOfEquipment(
                                                                id='uicvj:5',
                                                                version='any'
                                                            ),
                                                        ]
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='uicvj:395',
                                        version='any',
                                        departure_time=XmlTime(15, 26, 0, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='X01'
                                                ),
                                            ]
                                        ),
                                        operator_ref_or_operator_view=OperatorView(
                                            operator_ref=OperatorRef(
                                                value='',
                                                ref='uicop:1174'
                                            )
                                        ),
                                        choice=LineView(
                                            transport_mode=AllPublicTransportModesEnumeration.RAIL
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='uicvj:395-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:7400731'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(15, 26, 0, 0, 0),
                                                        for_alighting=False
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(15, 27, 0, 0, 0)
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:395-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:7404994'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(16, 5, 0, 0, 0)
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(16, 10, 0, 0, 0)
                                                    )
                                                ),
                                                Call(
                                                    id='uicvj:395-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='uicloc:7404212'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(16, 18, 0, 0, 0)
                                                    )
                                                ),
                                            ]
                                        ),
                                        facilities=ServiceFacilitySetsRelStructure(
                                            restricted_service_facility_set_ref_or_service_facility_set_ref_or_service_facility_set=[
                                                ServiceFacilitySet(
                                                    id='uicvj:395',
                                                    version='any',
                                                    other_facilities=TypesOfEquipmentRelStructure(
                                                        type_of_equipment_ref_or_type_of_equipment=[
                                                            TypeOfEquipment(
                                                                id='uicvj:28',
                                                                version='any'
                                                            ),
                                                            TypeOfEquipment(
                                                                id='uicvj:50',
                                                                version='any'
                                                            ),
                                                            TypeOfEquipmentRef(
                                                                value='',
                                                                version='any',
                                                                ref='uicvj:5'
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
    )
)
