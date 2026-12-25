from decimal import Decimal
from netex.models.all_public_transport_modes_enumeration import AllPublicTransportModesEnumeration
from netex.models.arrival_structure import ArrivalStructure
from netex.models.block import Block
from netex.models.blocks_in_frame_rel_structure import BlocksInFrameRelStructure
from netex.models.booking_access_enumeration import BookingAccessEnumeration
from netex.models.call import Call
from netex.models.calls_rel_structure import CallsRelStructure
from netex.models.codespace import Codespace
from netex.models.codespace_ref_structure import CodespaceRefStructure
from netex.models.codespaces_rel_structure import CodespacesRelStructure
from netex.models.data_objects_rel_structure import DataObjectsRelStructure
from netex.models.data_source import DataSource
from netex.models.data_sources_in_frame_rel_structure import DataSourcesInFrameRelStructure
from netex.models.day_type_assignment import DayTypeAssignment
from netex.models.day_type_assignments_rel_structure import DayTypeAssignmentsRelStructure
from netex.models.day_type_ref import DayTypeRef
from netex.models.day_type_refs_rel_structure import DayTypeRefsRelStructure
from netex.models.dead_run import DeadRun
from netex.models.dead_run_call_part_structure import DeadRunCallPartStructure
from netex.models.dead_run_call_versioned_child_structure import DeadRunCallVersionedChildStructure
from netex.models.dead_run_calls_rel_structure import DeadRunCallsRelStructure
from netex.models.dead_run_endpoint_structure import DeadRunEndpointStructure
from netex.models.dead_run_ref import DeadRunRef
from netex.models.dead_run_type_enumeration import DeadRunTypeEnumeration
from netex.models.departure_structure import DepartureStructure
from netex.models.destination_display_ref import DestinationDisplayRef
from netex.models.destination_display_view import DestinationDisplayView
from netex.models.direction_ref import DirectionRef
from netex.models.direction_type import DirectionType
from netex.models.direction_view import DirectionView
from netex.models.dynamic_advertisement_enumeration import DynamicAdvertisementEnumeration
from netex.models.empty_type_2 import EmptyType2
from netex.models.entity_in_version_structure import AvailabilityCondition
from netex.models.entity_in_version_structure import DayType
from netex.models.entity_in_version_structure import DayTypesRelStructure
from netex.models.entity_in_version_structure import ValidBetween
from netex.models.entity_in_version_structure import ValidityConditionsRelStructure
from netex.models.flexible_service_properties import FlexibleServiceProperties
from netex.models.flexible_service_properties_version_structure import FlexibleServicePropertiesVersionStructure
from netex.models.general_version_frame_structure import CompositeFrame
from netex.models.general_version_frame_structure import FramesRelStructure
from netex.models.interchange_rule import InterchangeRule
from netex.models.interchange_rule_parameter_structure import InterchangeRuleParameterStructure
from netex.models.interchange_rules_rel_structure import InterchangeRulesRelStructure
from netex.models.journey_accounting import JourneyAccounting
from netex.models.journey_accounting_enumeration import JourneyAccountingEnumeration
from netex.models.journey_accountings_rel_structure import JourneyAccountingsRelStructure
from netex.models.journey_designator import JourneyDesignator
from netex.models.journey_endpoint_structure import JourneyEndpointStructure
from netex.models.journey_pattern_view import JourneyPatternView
from netex.models.journey_refs_rel_structure import JourneyRefsRelStructure
from netex.models.journeys_in_frame_rel_structure import JourneysInFrameRelStructure
from netex.models.key_list import KeyList
from netex.models.key_value_structure import KeyValueStructure
from netex.models.line_in_direction_ref import LineInDirectionRef
from netex.models.line_ref import LineRef
from netex.models.line_view import LineView
from netex.models.multilingual_string import MultilingualString
from netex.models.network_frame_topic_structure import NetworkFrameTopicStructure
from netex.models.notice_assignment_view import NoticeAssignmentView
from netex.models.notice_assignments_rel_structure import NoticeAssignmentsRelStructure
from netex.models.notice_ref import NoticeRef
from netex.models.operator_ref import OperatorRef
from netex.models.participant_ref import ParticipantRef
from netex.models.passenger_capacity import PassengerCapacity
from netex.models.passenger_carrying_requirements_view import PassengerCarryingRequirementsView
from netex.models.place_ref import PlaceRef
from netex.models.point_in_journey_pattern_ref_structure import PointInJourneyPatternRefStructure
from netex.models.point_ref import PointRef
from netex.models.point_ref_structure import PointRefStructure
from netex.models.public_code_structure import PublicCodeStructure
from netex.models.publication_delivery import PublicationDelivery
from netex.models.publication_request_structure import PublicationRequestStructure
from netex.models.publicity_channel_enumeration import PublicityChannelEnumeration
from netex.models.resource_frame import ResourceFrame
from netex.models.responsibility_set_ref_structure import ResponsibilitySetRefStructure
from netex.models.route_view import RouteView
from netex.models.scheduled_stop_point_ref import ScheduledStopPointRef
from netex.models.scheduled_stop_point_ref_structure import ScheduledStopPointRefStructure
from netex.models.service_calendar import ServiceCalendar
from netex.models.service_calendar_frame import ServiceCalendarFrame
from netex.models.service_calendar_frame_ref import ServiceCalendarFrameRef
from netex.models.service_designator import ServiceDesignator
from netex.models.service_journey import ServiceJourney
from netex.models.service_journey_ref import ServiceJourneyRef
from netex.models.service_journey_ref_structure import ServiceJourneyRefStructure
from netex.models.stop_area_ref_structure import StopAreaRefStructure
from netex.models.supply_contract_ref import SupplyContractRef
from netex.models.timetable_frame import TimetableFrame
from netex.models.timetable_frame_ref import TimetableFrameRef
from netex.models.timing_point_ref_structure import TimingPointRefStructure
from netex.models.timing_point_status_enumeration import TimingPointStatusEnumeration
from netex.models.train_size import TrainSize
from netex.models.train_size_enumeration import TrainSizeEnumeration
from netex.models.vehicle_schedule_frame import VehicleScheduleFrame
from netex.models.version_frame_defaults_structure import VersionFrameDefaultsStructure
from xsdata.models.datatype import XmlDate
from xsdata.models.datatype import XmlDateTime
from xsdata.models.datatype import XmlDuration
from xsdata.models.datatype import XmlTime


obj = PublicationDelivery(
    publication_timestamp=XmlDateTime(2001, 12, 17, 9, 30, 47, 0, 0),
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
                            ref='noptis:9010001000000000:Timetable201'
                        ),
                    ]
                ),
            ]
        )
    ),
    publication_refresh_interval=XmlDuration("P7D"),
    description=MultilingualString(
        content=[
            'Simple NOPTIS timetable example ',
        ]
    ),
    data_objects=DataObjectsRelStructure(
        choice=[
            CompositeFrame(
                id='noptis:CF01',
                validity_conditions_or_valid_between=[
                    ValidityConditionsRelStructure(
                        choice=[
                            ValidBetween(
                                from_date=XmlDateTime(2011, 1, 23, 0, 0, 0, 0, 0),
                                to_date=XmlDateTime(2011, 3, 25, 0, 0, 0, 0, 0)
                            ),
                        ]
                    ),
                ],
                version='any',
                codespaces=CodespacesRelStructure(
                    codespace_ref_or_codespace=[
                        Codespace(
                            id='noptis',
                            xmlns='noptis',
                            xmlns_url=' http://www.noptis.org/noptis',
                            description=MultilingualString(
                                content=[
                                    'Noptis codespace',
                                ]
                            )
                        ),
                    ]
                ),
                frame_defaults=VersionFrameDefaultsStructure(
                    default_codespace_ref=CodespaceRefStructure(
                        value='',
                        ref='noptis'
                    )
                ),
                frames=FramesRelStructure(
                    common_frame=[
                        ResourceFrame(
                            id='noptis:9010001000000000:ResourceFrame1',
                            version='any',
                            data_sources=DataSourcesInFrameRelStructure(
                                data_source=[
                                    DataSource(
                                        id='BL_HASTUS',
                                        version='any'
                                    ),
                                ]
                            )
                        ),
                        ServiceCalendarFrame(
                            id='noptis:9010001000000000:ServiceCalendar1',
                            validity_conditions_or_valid_between=[
                                ValidityConditionsRelStructure(
                                    choice=[
                                        ValidBetween(
                                            from_date=XmlDateTime(2011, 1, 23, 0, 0, 0, 0, 0),
                                            to_date=XmlDateTime(2011, 3, 25, 0, 0, 0, 0, 0)
                                        ),
                                    ]
                                ),
                            ],
                            data_source_ref_attribute='BL_HASTUS',
                            changed=XmlDateTime(2010, 12, 23, 23, 5, 12),
                            version='any',
                            frame_defaults=VersionFrameDefaultsStructure(
                                default_responsibility_set_ref=ResponsibilitySetRefStructure(
                                    value='',
                                    ref='noptis:9010001000000000:BL'
                                )
                            ),
                            service_calendar=ServiceCalendar(
                                id='noptis:CF01',
                                version='any',
                                day_types=DayTypesRelStructure(
                                    day_type_ref_or_day_type_dummy=[
                                        DayType(
                                            id='D_V2207C060500_6',
                                            version='any'
                                        ),
                                        DayType(
                                            id='D_V2205T150000_1',
                                            version='any'
                                        ),
                                        DayType(
                                            id='D_V2207C060500_8',
                                            version='any'
                                        ),
                                        DayType(
                                            id='D_V2205T150000_2',
                                            version='any'
                                        ),
                                    ]
                                ),
                                day_type_assignments=DayTypeAssignmentsRelStructure(
                                    day_type_assignment=[
                                        DayTypeAssignment(
                                            id='D_V2205T150000_1-1',
                                            version='any',
                                            choice=XmlDate(2011, 1, 23),
                                            day_type_ref=DayTypeRef(
                                                value='',
                                                version='any',
                                                ref='D_V2205T150000_1'
                                            )
                                        ),
                                        DayTypeAssignment(
                                            id='D_V2207C060500_6-1',
                                            version='any',
                                            choice=XmlDate(2011, 1, 24),
                                            day_type_ref=DayTypeRef(
                                                value='',
                                                version='any',
                                                ref='D_V2207C060500_6'
                                            )
                                        ),
                                        DayTypeAssignment(
                                            id='D_V2207C060500_6-2',
                                            version='any',
                                            choice=XmlDate(2011, 1, 25),
                                            day_type_ref=DayTypeRef(
                                                value='',
                                                version='any',
                                                ref='D_V2207C060500_6'
                                            )
                                        ),
                                    ]
                                )
                            )
                        ),
                        TimetableFrame(
                            id='noptis:9010001000000000:Timetable201',
                            validity_conditions_or_valid_between=[
                                ValidityConditionsRelStructure(
                                    choice=[
                                        ValidBetween(
                                            from_date=XmlDateTime(2011, 1, 23, 0, 0, 0, 0, 0),
                                            to_date=XmlDateTime(2011, 3, 25, 0, 0, 0, 0, 0)
                                        ),
                                    ]
                                ),
                            ],
                            data_source_ref_attribute='BL_HASTUS',
                            changed=XmlDateTime(2010, 12, 23, 23, 5, 12),
                            version='any',
                            frame_defaults=VersionFrameDefaultsStructure(
                                default_responsibility_set_ref=ResponsibilitySetRefStructure(
                                    value='',
                                    ref='noptis:9010001000000000:BL'
                                )
                            ),
                            service_calendar_frame_ref=ServiceCalendarFrameRef(
                                value='',
                                ref='noptis:9010001000000000:ServiceCalendar1'
                            ),
                            vehicle_journeys=JourneysInFrameRelStructure(
                                choice=[
                                    DeadRun(
                                        id='noptis:9016002003400001',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='any2',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 1, 25, 0, 0, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 1, 26, 0, 0, 0, 0, 0),
                                                        is_available=False
                                                    ),
                                                    AvailabilityCondition(
                                                        id='any3',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 1, 27, 0, 0, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 1, 28, 0, 0, 0, 0, 0),
                                                        is_available=False
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        responsibility_set_ref_attribute='noptis:9010001000000000:BX',
                                        transport_mode=AllPublicTransportModesEnumeration.BUS,
                                        journey_accountings=JourneyAccountingsRelStructure(
                                            journey_accounting_ref_or_journey_accounting=[
                                                JourneyAccounting(
                                                    id='noptis:9016002003400001',
                                                    version='any',
                                                    supply_contract_ref=SupplyContractRef(
                                                        value='',
                                                        ref='noptis:SL:264',
                                                        version_ref='EXTERNAL'
                                                    ),
                                                    accounting_code='BB',
                                                    accounting_type=JourneyAccountingEnumeration.CONTRACT,
                                                    distance=Decimal(4496),
                                                    duration=XmlDuration("PT19M")
                                                ),
                                            ]
                                        ),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    version='any',
                                                    ref='D_V2207C060500_6'
                                                ),
                                                DayTypeRef(
                                                    value='',
                                                    version='any',
                                                    ref='D_V2205T150000_2'
                                                ),
                                            ]
                                        ),
                                        operator_ref=OperatorRef(
                                            value='',
                                            ref='noptis:9010001000000000:BX'
                                        ),
                                        origin=DeadRunEndpointStructure(
                                            choice=PointRef(
                                                value='',
                                                ref='noptis:9025002001520450'
                                            )
                                        ),
                                        destination=DeadRunEndpointStructure(
                                            choice=PointRef(
                                                value='',
                                                ref='noptis:9025002001520456'
                                            )
                                        ),
                                        dead_run_type=DeadRunTypeEnumeration.OTHER,
                                        calls=DeadRunCallsRelStructure(
                                            dead_run_call=[
                                                DeadRunCallVersionedChildStructure(
                                                    point_in_journey_pattern_ref=PointInJourneyPatternRefStructure(
                                                        value='',
                                                        ref='noptis:9025002001520458'
                                                    ),
                                                    departure=DeadRunCallPartStructure(
                                                        time=XmlTime(23, 2, 0, 0)
                                                    )
                                                ),
                                                DeadRunCallVersionedChildStructure(
                                                    point_in_journey_pattern_ref=PointInJourneyPatternRefStructure(
                                                        value='',
                                                        ref='noptis:9025002001520457'
                                                    ),
                                                    arrival=DeadRunCallPartStructure(
                                                        time=XmlTime(0, 55, 0, 0),
                                                        day_offset=1
                                                    ),
                                                    departure=DeadRunCallPartStructure(
                                                        time=XmlTime(1, 2, 0, 0),
                                                        day_offset=1,
                                                        wait_time=XmlDuration("PT30S")
                                                    )
                                                ),
                                                DeadRunCallVersionedChildStructure(
                                                    choice=ScheduledStopPointRef(
                                                        value='',
                                                        ref='noptis:9025002001520456'
                                                    ),
                                                    arrival=DeadRunCallPartStructure(
                                                        time=XmlTime(1, 12, 0, 0),
                                                        day_offset=1
                                                    )
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='noptis:9015002020100001',
                                        version='any',
                                        transport_mode=AllPublicTransportModesEnumeration.BUS,
                                        journey_accountings=JourneyAccountingsRelStructure(
                                            journey_accounting_ref_or_journey_accounting=[
                                                JourneyAccounting(
                                                    id='noptis:9015002020100001',
                                                    version='any',
                                                    supply_contract_ref=SupplyContractRef(
                                                        value='',
                                                        ref='noptis:SL:264',
                                                        version_ref='EXTERNAL'
                                                    ),
                                                    accounting_code='BB',
                                                    accounting_type=JourneyAccountingEnumeration.CONTRACT,
                                                    distance=Decimal(44496),
                                                    duration=XmlDuration("PT89M")
                                                ),
                                            ]
                                        ),
                                        notice_assignments=NoticeAssignmentsRelStructure(
                                            sales_notice_assignment_or_notice_assignment_or_notice_assignment_view=[
                                                NoticeAssignmentView(
                                                    notice_ref=NoticeRef(
                                                        value='',
                                                        ref='xxx'
                                                    ),
                                                    publicity_channel=PublicityChannelEnumeration.DYNAMIC_MEDIA,
                                                    advertised=True,
                                                    text=MultilingualString(
                                                        content=[
                                                            'Special conditions apply for payment.',
                                                        ]
                                                    )
                                                ),
                                                NoticeAssignmentView(
                                                    notice_ref=NoticeRef(
                                                        value='',
                                                        ref='xxx'
                                                    ),
                                                    advertised=True,
                                                    text=MultilingualString(
                                                        content=[
                                                            'Another note.',
                                                        ]
                                                    )
                                                ),
                                            ]
                                        ),
                                        departure_time=XmlTime(23, 33, 0, 0),
                                        journey_duration=XmlDuration("PT61M"),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    version='any',
                                                    ref='D_V2207C060500_6'
                                                ),
                                                DayTypeRef(
                                                    value='',
                                                    version='any',
                                                    ref='D_V2205T150000_2'
                                                ),
                                            ]
                                        ),
                                        operator_ref_or_operator_view=OperatorRef(
                                            value='',
                                            ref='noptis:9010001000000000:BX'
                                        ),
                                        choice=LineView(
                                            line_ref=LineRef(
                                                value='',
                                                ref='noptis:9012002020100000'
                                            ),
                                            public_code=PublicCodeStructure(
                                                value='Röd'
                                            ),
                                            name=MultilingualString(
                                                content=[
                                                    'Red express',
                                                ]
                                            ),
                                            transport_mode=AllPublicTransportModesEnumeration.BUS
                                        ),
                                        direction_type=DirectionType(

                                        ),
                                        journey_pattern_view=JourneyPatternView(
                                            route_ref_or_route_view=RouteView(
                                                direction_view=DirectionView(
                                                    direction_ref=DirectionRef(
                                                        value='',
                                                        ref='noptis:ODD'
                                                    ),
                                                    name=MultilingualString(
                                                        content=[
                                                            'Name of ODD direction',
                                                        ]
                                                    )
                                                )
                                            ),
                                            destination_display_ref_or_destination_display_view=DestinationDisplayView(
                                                key_list=KeyList(
                                                    key_value=[
                                                        KeyValueStructure(
                                                            key='HeadSign_MORILEC_V43',
                                                            value='3347'
                                                        ),
                                                        KeyValueStructure(
                                                            key='HeadSign_INOR',
                                                            value='R_THvG'
                                                        ),
                                                    ]
                                                ),
                                                destination_display_ref=DestinationDisplayRef(
                                                    value='',
                                                    ref='noptis:201'
                                                ),
                                                name=MultilingualString(
                                                    content=[
                                                        'Tahult via Göteborg',
                                                    ]
                                                ),
                                                short_name=MultilingualString(
                                                    content=[
                                                        'Tahult',
                                                    ]
                                                ),
                                                front_text=MultilingualString(
                                                    content=[
                                                        'Tahult via Göteborg',
                                                    ]
                                                ),
                                                public_code=PublicCodeStructure(
                                                    value='Röd'
                                                )
                                            )
                                        ),
                                        origin=JourneyEndpointStructure(
                                            name=MultilingualString(
                                                content=[
                                                    'Kolhättan',
                                                ]
                                            )
                                        ),
                                        print=True,
                                        dynamic=DynamicAdvertisementEnumeration.ONLY_IF_SIGNED_ON,
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='noptis:9015002020100001-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='noptis:9025002001520702'
                                                    ),
                                                    timing_point_status=TimingPointStatusEnumeration.TIMING_POINT,
                                                    departure=DepartureStructure(
                                                        time=XmlTime(23, 33, 0, 0),
                                                        for_boarding=True,
                                                        is_flexible=False,
                                                        notice_assignments=NoticeAssignmentsRelStructure(
                                                            sales_notice_assignment_or_notice_assignment_or_notice_assignment_view=[
                                                                NoticeAssignmentView(
                                                                    notice_ref=NoticeRef(
                                                                        value='',
                                                                        ref='xxx'
                                                                    ),
                                                                    advertised=True,
                                                                    text=MultilingualString(
                                                                        content=[
                                                                            'A Departure note.',
                                                                        ]
                                                                    )
                                                                ),
                                                            ]
                                                        )
                                                    ),
                                                    notice_assignments=NoticeAssignmentsRelStructure(
                                                        sales_notice_assignment_or_notice_assignment_or_notice_assignment_view=[
                                                            NoticeAssignmentView(
                                                                notice_ref=NoticeRef(
                                                                    value='',
                                                                    ref='xxx'
                                                                ),
                                                                advertised=True,
                                                                text=MultilingualString(
                                                                    content=[
                                                                        'A Call note.',
                                                                    ]
                                                                )
                                                            ),
                                                        ]
                                                    ),
                                                    request_stop=False,
                                                    train_size=TrainSize(
                                                        train_size_type=TrainSizeEnumeration.LONG
                                                    )
                                                ),
                                                Call(
                                                    id='noptis:9015002020100001-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='noptis:9025002001520456'
                                                    ),
                                                    timing_point_status=TimingPointStatusEnumeration.TIMING_POINT,
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(23, 55, 0, 0),
                                                        for_alighting=True
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(0, 2, 0, 0),
                                                        day_offset=1,
                                                        for_boarding=True,
                                                        interchange_rules=InterchangeRulesRelStructure(
                                                            interchange_rule_ref_or_interchange_rule=[
                                                                InterchangeRule(
                                                                    id='noptis:9021002015010000-01',
                                                                    version='any',
                                                                    stay_seated=True,
                                                                    guaranteed=False,
                                                                    advertised=False,
                                                                    maximum_wait_time=XmlDuration("PT6M"),
                                                                    minimum_transfer_time=XmlDuration("PT1M"),
                                                                    feeder_filter=InterchangeRuleParameterStructure(
                                                                        stop_area_ref=StopAreaRefStructure(
                                                                            value='',
                                                                            ref='noptis:9021002015010000'
                                                                        ),
                                                                        all_lines_or_lines_in_direction_refs_or_line_in_direction_ref=[
                                                                            LineInDirectionRef(
                                                                                line_ref=LineRef(
                                                                                    value='',
                                                                                    ref='noptis:9012002033300000'
                                                                                ),
                                                                                direction_ref=DirectionRef(
                                                                                    value='',
                                                                                    ref='noptis:ODD'
                                                                                )
                                                                            ),
                                                                        ],
                                                                        maximum_interchange_window=XmlDuration("PT6M")
                                                                    )
                                                                ),
                                                            ]
                                                        )
                                                    ),
                                                    destination_display_ref_or_destination_display_view=DestinationDisplayView(
                                                        key_list=KeyList(
                                                            key_value=[
                                                                KeyValueStructure(
                                                                    key='HeadSign_MORILEC_V43',
                                                                    value='1122'
                                                                ),
                                                                KeyValueStructure(
                                                                    key='HeadSign_INOR',
                                                                    value='R_TH'
                                                                ),
                                                            ]
                                                        ),
                                                        destination_display_ref=DestinationDisplayRef(
                                                            value='',
                                                            ref='noptis:201'
                                                        ),
                                                        name=MultilingualString(
                                                            content=[
                                                                'Tahult Central',
                                                            ]
                                                        ),
                                                        short_name=MultilingualString(
                                                            content=[
                                                                'Tahult',
                                                            ]
                                                        ),
                                                        front_text=MultilingualString(
                                                            content=[
                                                                'Tahult',
                                                            ]
                                                        ),
                                                        public_code=PublicCodeStructure(
                                                            value='Röd'
                                                        )
                                                    ),
                                                    train_size=TrainSize(
                                                        train_size_type=TrainSizeEnumeration.SHORT
                                                    )
                                                ),
                                                Call(
                                                    id='noptis:9015002020100001-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='noptis:whatever'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(1, 55, 0, 0),
                                                        day_offset=1,
                                                        for_alighting=True
                                                    ),
                                                    request_stop=True
                                                ),
                                            ]
                                        ),
                                        passenger_carrying_requirement_ref_or_passenger_carrying_requirements_view=PassengerCarryingRequirementsView(
                                            passenger_capacity=PassengerCapacity(
                                                id='PC1',
                                                version='any',
                                                total_capacity=90,
                                                seating_capacity=50,
                                                pushchair_capacity=1,
                                                wheelchair_place_capacity=2
                                            ),
                                            low_floor=True,
                                            has_lift_or_ramp=True
                                        ),
                                        flexible_service_properties_ref_or_flexible_service_properties=FlexibleServiceProperties(
                                            id='noptis:FlexibleServiceProperties:sp078',
                                            version='001',
                                            choice_1=[
                                                BookingAccessEnumeration.PUBLIC,
                                                XmlTime(10, 0, 0, 0),
                                                FlexibleServicePropertiesVersionStructure.MinimumBookingPeriod(
                                                    value=XmlDuration("PT1H")
                                                ),
                                                MultilingualString(
                                                    content=[
                                                        '\n\t\t\t\t\t\t\t\t\t\t Public note content \n\t\t\t\t\t\t\t\t',
                                                    ]
                                                ),
                                            ]
                                        )
                                    ),
                                    ServiceJourney(
                                        id='noptis:9015002020100003',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='any22',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 1, 25, 0, 0, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 1, 26, 0, 0, 0, 0, 0),
                                                        is_available=False
                                                    ),
                                                    AvailabilityCondition(
                                                        id='any32',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 1, 27, 0, 0, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 1, 28, 0, 0, 0, 0, 0),
                                                        is_available=False
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        transport_mode=AllPublicTransportModesEnumeration.BUS,
                                        journey_accountings=JourneyAccountingsRelStructure(
                                            journey_accounting_ref_or_journey_accounting=[
                                                JourneyAccounting(
                                                    id='noptis:9015002020100003',
                                                    version='any',
                                                    supply_contract_ref=SupplyContractRef(
                                                        value='',
                                                        ref='noptis:SL:264',
                                                        version_ref='EXTERNAL'
                                                    ),
                                                    accounting_code='BB',
                                                    accounting_type=JourneyAccountingEnumeration.CONTRACT,
                                                    distance=Decimal(44496),
                                                    duration=XmlDuration("PT89M")
                                                ),
                                            ]
                                        ),
                                        departure_time=XmlTime(23, 43, 0, 0),
                                        journey_duration=XmlDuration("PT61M"),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    ref='noptis:9086002000100005'
                                                ),
                                            ]
                                        ),
                                        operator_ref_or_operator_view=OperatorRef(
                                            value='',
                                            ref='noptis:9010001000000000:BX'
                                        ),
                                        choice=LineView(
                                            line_ref=LineRef(
                                                value='',
                                                ref='noptis:9012002020100000'
                                            ),
                                            name=MultilingualString(
                                                content=[
                                                    'Red express',
                                                ]
                                            ),
                                            transport_mode=AllPublicTransportModesEnumeration.BUS
                                        ),
                                        direction_type=DirectionType(

                                        ),
                                        journey_pattern_view=JourneyPatternView(
                                            route_ref_or_route_view=RouteView(
                                                direction_view=DirectionView(
                                                    direction_ref=DirectionRef(
                                                        value='',
                                                        ref='noptis:ODD'
                                                    ),
                                                    name=MultilingualString(
                                                        content=[
                                                            'Name of ODD direction',
                                                        ]
                                                    )
                                                )
                                            ),
                                            destination_display_ref_or_destination_display_view=DestinationDisplayView(
                                                key_list=KeyList(
                                                    key_value=[
                                                        KeyValueStructure(
                                                            key='HeadSign_MORILEC_V43',
                                                            value='3347'
                                                        ),
                                                        KeyValueStructure(
                                                            key='HeadSign_INOR',
                                                            value='R_THvG'
                                                        ),
                                                    ]
                                                ),
                                                destination_display_ref=DestinationDisplayRef(
                                                    value='',
                                                    ref='noptis:201'
                                                ),
                                                name=MultilingualString(
                                                    content=[
                                                        'Tahult via Göteborg',
                                                    ]
                                                ),
                                                short_name=MultilingualString(
                                                    content=[
                                                        'Tahult',
                                                    ]
                                                ),
                                                front_text=MultilingualString(
                                                    content=[
                                                        'Tahult via Göteborg',
                                                    ]
                                                ),
                                                public_code=PublicCodeStructure(
                                                    value='Röd'
                                                )
                                            )
                                        ),
                                        origin=JourneyEndpointStructure(
                                            place_ref=PlaceRef(
                                                value='',
                                                ref='noptis:9091002000002712'
                                            )
                                        ),
                                        calls=CallsRelStructure(
                                            call=[
                                                Call(
                                                    id='noptis:9015002020100003-1',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='noptis:9025002001520702'
                                                    ),
                                                    timing_point_status=TimingPointStatusEnumeration.TIMING_POINT,
                                                    departure=DepartureStructure(
                                                        time=XmlTime(23, 43, 0, 0),
                                                        for_boarding=True,
                                                        is_flexible=False,
                                                        notice_assignments=NoticeAssignmentsRelStructure(
                                                            sales_notice_assignment_or_notice_assignment_or_notice_assignment_view=[
                                                                NoticeAssignmentView(
                                                                    notice_ref=NoticeRef(
                                                                        value='',
                                                                        ref='xxx'
                                                                    ),
                                                                    advertised=True,
                                                                    text=MultilingualString(
                                                                        content=[
                                                                            'A Call note.',
                                                                        ]
                                                                    )
                                                                ),
                                                            ]
                                                        )
                                                    ),
                                                    request_stop=False
                                                ),
                                                Call(
                                                    id='noptis:9015002020100003-2',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='noptis:9025002001520456'
                                                    ),
                                                    timing_point_status=TimingPointStatusEnumeration.TIMING_POINT,
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(0, 5, 0, 0),
                                                        day_offset=1,
                                                        for_alighting=True
                                                    ),
                                                    departure=DepartureStructure(
                                                        time=XmlTime(0, 12, 0, 0),
                                                        day_offset=1,
                                                        for_boarding=True,
                                                        interchange_rules=InterchangeRulesRelStructure(
                                                            interchange_rule_ref_or_interchange_rule=[
                                                                InterchangeRule(
                                                                    id='noptis:9021002015010000-02',
                                                                    version='any',
                                                                    stay_seated=True,
                                                                    guaranteed=True,
                                                                    maximum_wait_time=XmlDuration("PT60M"),
                                                                    feeder_filter=InterchangeRuleParameterStructure(
                                                                        stop_area_ref=StopAreaRefStructure(
                                                                            value='',
                                                                            ref='noptis:9021002015010000'
                                                                        ),
                                                                        all_lines_or_lines_in_direction_refs_or_line_in_direction_ref=[
                                                                            EmptyType2.VALUE,
                                                                        ],
                                                                        service_journey_ref_or_journey_designator_or_service_designator=ServiceJourneyRefStructure(
                                                                            value='',
                                                                            ref='noptis:9015002000100023'
                                                                        ),
                                                                        maximum_interchange_window=XmlDuration("PT6M")
                                                                    )
                                                                ),
                                                                InterchangeRule(
                                                                    id='noptis:9021002015010000-03',
                                                                    version='any',
                                                                    maximum_wait_time=XmlDuration("PT5M"),
                                                                    minimum_transfer_time=XmlDuration("PT2M"),
                                                                    feeder_filter=InterchangeRuleParameterStructure(
                                                                        stop_area_ref=StopAreaRefStructure(
                                                                            value='',
                                                                            ref='noptis:9021002015010000'
                                                                        ),
                                                                        all_lines_or_lines_in_direction_refs_or_line_in_direction_ref=[
                                                                            LineInDirectionRef(
                                                                                line_ref=LineRef(
                                                                                    value='',
                                                                                    ref='noptis:9011001002300000'
                                                                                ),
                                                                                direction_ref=DirectionRef(
                                                                                    value='',
                                                                                    ref='ODD'
                                                                                )
                                                                            ),
                                                                        ],
                                                                        service_journey_ref_or_journey_designator_or_service_designator=ServiceDesignator(
                                                                            from_point_ref=ScheduledStopPointRefStructure(
                                                                                value='',
                                                                                ref='noptis:9025002003330453'
                                                                            ),
                                                                            to_point_ref=ScheduledStopPointRefStructure(
                                                                                value='',
                                                                                ref='noptis:9025002009920458'
                                                                            ),
                                                                            departure_time=XmlTime(23, 30, 0, 0)
                                                                        ),
                                                                        maximum_interchange_window=XmlDuration("PT6M")
                                                                    )
                                                                ),
                                                            ]
                                                        )
                                                    )
                                                ),
                                                Call(
                                                    id='noptis:9015002020100003-3',
                                                    version='any',
                                                    fare_scheduled_stop_point_ref_or_scheduled_stop_point_ref_or_scheduled_stop_point_view=ScheduledStopPointRef(
                                                        value='',
                                                        ref='noptis:whatever'
                                                    ),
                                                    arrival=ArrivalStructure(
                                                        time=XmlTime(1, 55, 0, 0),
                                                        day_offset=1,
                                                        for_alighting=True
                                                    ),
                                                    request_stop=True
                                                ),
                                            ]
                                        )
                                    ),
                                ]
                            )
                        ),
                        VehicleScheduleFrame(
                            id='noptis:9010001000000000:BL25',
                            validity_conditions_or_valid_between=[
                                ValidityConditionsRelStructure(
                                    choice=[
                                        ValidBetween(
                                            from_date=XmlDateTime(2011, 1, 23, 0, 0, 0, 0, 0),
                                            to_date=XmlDateTime(2011, 3, 25, 0, 0, 0, 0, 0)
                                        ),
                                    ]
                                ),
                            ],
                            data_source_ref_attribute='BL_HASTUS',
                            changed=XmlDateTime(2010, 12, 23, 23, 5, 12),
                            version='any',
                            frame_defaults=VersionFrameDefaultsStructure(
                                default_responsibility_set_ref=ResponsibilitySetRefStructure(
                                    value='',
                                    ref='noptis:9010001000000000:BL'
                                )
                            ),
                            service_calendar_frame_ref=ServiceCalendarFrameRef(
                                value='',
                                ref='noptis:9010001000000000:ServiceCalendar1'
                            ),
                            blocks=BlocksInFrameRelStructure(
                                block_or_compound_block_or_train_block=[
                                    Block(
                                        id='noptis:904100100510012',
                                        validity_conditions_or_valid_between=[
                                            ValidityConditionsRelStructure(
                                                choice=[
                                                    AvailabilityCondition(
                                                        id='any221',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 1, 25, 0, 0, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 1, 26, 0, 0, 0, 0, 0),
                                                        is_available=False
                                                    ),
                                                    AvailabilityCondition(
                                                        id='any321',
                                                        version='any',
                                                        from_date=XmlDateTime(2011, 1, 27, 0, 0, 0, 0, 0),
                                                        to_date=XmlDateTime(2011, 1, 28, 0, 0, 0, 0, 0),
                                                        is_available=False
                                                    ),
                                                ]
                                            ),
                                        ],
                                        version='any',
                                        description=MultilingualString(
                                            content=[
                                                '>Run for Block 1  3 journeys  ',
                                            ]
                                        ),
                                        start_time=XmlTime(8, 0, 0, 0),
                                        end_time=XmlTime(17, 0, 0, 0),
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    version='any',
                                                    ref='D_V2207C060500_6'
                                                ),
                                                DayTypeRef(
                                                    value='',
                                                    version='any',
                                                    ref='D_V2205T150000_2'
                                                ),
                                            ]
                                        ),
                                        start_point_ref=PointRefStructure(
                                            value='',
                                            ref='noptis:9025002003330453'
                                        ),
                                        end_point_ref=PointRefStructure(
                                            value='',
                                            ref='noptis:9025002003330453'
                                        ),
                                        journeys=JourneyRefsRelStructure(
                                            choice=[
                                                DeadRunRef(
                                                    value='',
                                                    ref='noptis:9016002005103001'
                                                ),
                                                ServiceJourneyRef(
                                                    value='',
                                                    ref='noptis:9015001003400011'
                                                ),
                                                ServiceJourneyRef(
                                                    value='',
                                                    ref='noptis:9015001003400014'
                                                ),
                                                JourneyDesignator(
                                                    from_point_ref=TimingPointRefStructure(
                                                        value='',
                                                        ref='noptis:9025002003330453'
                                                    ),
                                                    to_point_ref=TimingPointRefStructure(
                                                        value='',
                                                        ref='noptis:9025002009920458'
                                                    ),
                                                    departure_time=XmlTime(0, 40, 0, 0),
                                                    arrival_time=XmlTime(0, 30, 0, 0),
                                                    arrival_day_offset=1,
                                                    line_ref=LineRef(
                                                        value='',
                                                        ref='noptis:9011001002300000'
                                                    ),
                                                    direction_ref=DirectionRef(
                                                        value='',
                                                        ref='ODD'
                                                    )
                                                ),
                                                DeadRunRef(
                                                    value='',
                                                    ref='noptis:9016002005103002'
                                                ),
                                            ]
                                        )
                                    ),
                                    Block(
                                        id='noptis:904100100510013',
                                        version='any',
                                        day_types=DayTypeRefsRelStructure(
                                            day_type_ref=[
                                                DayTypeRef(
                                                    value='',
                                                    version='any',
                                                    ref='D_V2207C060500_6'
                                                ),
                                                DayTypeRef(
                                                    value='',
                                                    version='any',
                                                    ref='D_V2205T150000_2'
                                                ),
                                            ]
                                        ),
                                        journeys=JourneyRefsRelStructure(
                                            choice=[
                                                DeadRunRef(
                                                    value='',
                                                    ref='noptis:9016002005103005'
                                                ),
                                                ServiceJourneyRef(
                                                    value='',
                                                    ref='noptis:9015001003400023'
                                                ),
                                                DeadRunRef(
                                                    value='',
                                                    ref='noptis:9016002005103008'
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
